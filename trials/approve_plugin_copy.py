"""A PermissionRequest hook for the plugin side of the eval sets' sessions (protocol-eval-sets.md, The sessions).

    python trials/approve_plugin_copy.py <the plugin's directory>    # the hook's JSON on stdin

Claude Code asks before a Bash command copies from or reads the directory it loaded a plugin from,
wherever that is, and no allow rule, added directory or PreToolUse hook lets it through: a session with
nobody to answer is refused. This hook answers where the user would: a user asked by `eval` lets the agent
work on the project and read the plugin's files, whatever the command. It allows a Bash command when every
path it names lies in the session's directory, the plugin's or the temporary one, `/dev/null` aside: absolute paths, `..`,
`~`, `cd` followed along the chain, variables assigned in the command itself. To a command naming any other
path, one reading a variable it did not assign, one with a command substitution, or one reaching the
network, it gives no answer, and Claude Code refuses it as before. Writes into the plugin's directory are
caught after the fact: the session runner stops when the submodule `skills/` is no longer clean.
"""

from __future__ import annotations

import json
import posixpath
import re
import shlex
import sys
import tempfile
from pathlib import Path

OPERATORS = {"&&", ";", "||", "|", "&", "(", ")"}
NETWORK = {"curl", "wget", "ssh", "scp", "sftp", "rsync", "nc", "ncat", "telnet", "ftp", "sudo",
           "powershell", "powershell.exe", "pwsh", "cmd", "cmd.exe"}
PATTERNED = {"grep", "egrep", "fgrep", "rg", "sed", "awk"}  # their first argument is a pattern, not a path
KEYWORDS = {"do", "done", "then", "else", "fi", "if", "elif", "while", "until", "{", "}", "!", "time"}
DEVICES = {"/dev/null", "/dev/stdout", "/dev/stderr"}
HEREDOC = re.compile(r"<<-?\s*(['\"]?)([A-Za-z_]\w*)\1")
ASSIGNMENT = re.compile(r"^([A-Za-z_]\w*)=(.*)$", re.DOTALL)
VARIABLE = re.compile(r"\$(?:\{([A-Za-z_]\w*)\}|([A-Za-z_]\w*))")
ABSOLUTE = re.compile(r"^(?:[A-Za-z]:[\\/]|[A-Za-z]:$|/|~)")


def plain(path: str, cwd: str) -> str:
    """A path as a comparable POSIX string, absolute, case folded: C:\\x, C:/x and /c/x alike."""
    p = path.replace("\\", "/")
    if p.startswith("~/") or p == "~":
        p = Path.home().as_posix() + p[1:]
    drive = re.match(r"^([A-Za-z]):(/.*)?$", p) or re.match(r"^/([A-Za-z])(/.*)?$", p)
    if drive:
        p = f"/{drive.group(1)}{drive.group(2) or '/'}"
    elif not p.startswith("/"):
        p = plain(cwd, cwd) + "/" + p
    return posixpath.normpath(p).casefold()


def inside(path: str, root: str) -> bool:
    return path == root or path.startswith(root.rstrip("/") + "/")


def without_heredocs(command: str) -> str:
    """The command with every quoted heredoc's body left out: text written into a file reaches no path."""
    lines, kept, until = command.split("\n"), [], []
    for line in lines:
        if until:
            if line.strip() == until[0]:
                until.pop(0)
            continue
        kept.append(line)
        # A quoted delimiter keeps the body as written; an unquoted one expands it, so it is read as commands.
        until = [m.group(2) for m in HEREDOC.finditer(line) if m.group(1)]
    return "\n".join(kept)


def words_of(command: str) -> list[str] | None:
    lexer = shlex.shlex(command.replace("\n", " ; "), posix=True, punctuation_chars=";&|()")
    lexer.whitespace_split = True
    try:
        return list(lexer)
    except ValueError:
        return None


def answers(command: str, cwd: str, plugin: str) -> bool:
    """Whether every path the command names lies in the session or the plugin (the module's docstring)."""
    command = without_heredocs(command)
    if not command.strip() or "`" in command or "$(" in command:
        return False
    # Windows paths as Git Bash reads them once quoted; the shell would eat their backslashes unquoted.
    command = re.sub(r"[A-Za-z]:\\[^\s'\"]*", lambda m: m.group(0).replace("\\", "/"), command)
    words = words_of(command)
    if words is None:
        return False
    here, root = plain(cwd, cwd), plain(plugin, cwd)
    roots = (here, root, "/tmp", plain(tempfile.gettempdir(), cwd))
    known: dict[str, str] = {}
    at = cwd

    def reach(token: str) -> bool:
        """The token, a path or not, keeps within the session or the plugin."""
        for name in (m.group(1) or m.group(2) for m in VARIABLE.finditer(token)):
            if name not in known:
                return False
        token = VARIABLE.sub(lambda m: known[m.group(1) or m.group(2)], token)
        for redirect in (">>", ">", "<"):  # 2>/dev/null, >out.txt
            if redirect in token:
                token = token.split(redirect, 1)[1].lstrip("&")
        if not token or token.isdigit() or token.startswith("-"):
            return True
        names_a_path = ABSOLUTE.match(token) or ".." in token.replace("\\", "/").split("/")
        if not names_a_path:
            return True
        if set("*?[").intersection(token) and ".." in token.replace("\\", "/").split("/"):
            return False  # a pattern beside a `..` could lead anywhere
        path = plain(token.split("*")[0].split("?")[0] or ".", at)
        return path in DEVICES or any(inside(path, r) for r in roots)

    segment: list[str] = []
    for word in [*words, ";"]:
        if word not in OPERATORS:
            segment.append(word)
            continue
        while segment and ASSIGNMENT.match(segment[0]):
            name, value = ASSIGNMENT.match(segment.pop(0)).groups()
            if not reach(value):
                return False
            known[name] = VARIABLE.sub(lambda m: known.get(m.group(1) or m.group(2), ""), value)
        while segment and segment[0] in KEYWORDS:
            segment.pop(0)
        if segment and segment[0] in ("export", "local", "declare", "readonly"):
            for arg in segment[1:]:
                if ASSIGNMENT.match(arg):
                    name, value = ASSIGNMENT.match(arg).groups()
                    if not reach(value):
                        return False
                    known[name] = VARIABLE.sub(lambda m: known.get(m.group(1) or m.group(2), ""), value)
            segment = []
        if segment:
            name, args = segment[0], segment[1:]
            if name in NETWORK or not reach(name):
                return False
            if name in ("for", "select") and len(args) >= 2 and args[1] == "in":
                known[args[0]] = here
                args = args[2:]
            if name in PATTERNED:
                flags = [a for a in args if a.startswith("-")]
                rest = [a for a in args if not a.startswith("-")]
                args = flags + rest[1:] if "-e" not in flags else args
            if not all(reach(a) for a in args):
                return False
            if name == "cd":
                target = [a for a in args if not a.startswith("-")]
                if not target:  # home
                    return False
                at = plain(VARIABLE.sub(lambda m: known[m.group(1) or m.group(2)], target[0]), at)
        segment = []
    return True


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    try:
        event = json.loads(sys.stdin.read())
        command = (event.get("tool_input") or {}).get("command") or ""
        if event.get("tool_name") == "Bash" and answers(command, event["cwd"], argv[0]):
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PermissionRequest",
                                                     "decision": {"behavior": "allow"}}}))
    except (ValueError, KeyError, TypeError, IndexError, AttributeError, OSError) as exc:
        # No answer: Claude Code refuses the request, as it would with no hook. Said on stderr, which
        # Claude Code keeps in its log, never on stdout, which it reads as the answer.
        print(f"approve_plugin_copy: no answer, {type(exc).__name__}: {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""A PermissionRequest hook for the plugin side of the eval sets' sessions (protocol-eval-sets.md, The sessions).

    python trials/approve_plugin_copy.py <the plugin's directory>    # the hook's JSON on stdin

Claude Code asks before a Bash command copies from or reads the directory it loaded a plugin from,
wherever that is, and no allow rule, added directory or PreToolUse hook lets it through: a session with
nobody to answer is refused. This hook answers where the user would, and only as a user would when
`eval` brings its scripts into the project. It allows a Bash command made only of these, chained with
`&&` or `;`: a `cd` into the session's directory; `mkdir -p` of paths inside it; `cp` whose every source
lies in the plugin's directory (a glob pattern included) and whose destination lies inside the session;
`ls`, `cat`, `head` and `wc` of paths inside the plugin's directory or the session's. To any other request it gives no
answer, and Claude Code refuses it as before.
"""

from __future__ import annotations

import json
import posixpath
import re
import shlex
import sys
from pathlib import Path

FLAGS = {"-r", "-R", "-p", "-f", "-v", "-a", "-rf", "-fr", "-rp", "-pr", "-rv", "-vr"}
READERS = {"ls", "cat", "head", "wc"}
READ_FLAG = re.compile(r"^-[A-Za-z0-9]+$")  # -la, -R, -n5, -20: no reader writes with any of them
OPERATORS = {"&&", ";"}
SHELL_PUNCTUATION = set("();<>|&")
GLOB = set("*?[")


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


def where(path: str, cwd: str, root: str, globs: bool) -> bool:
    """Whether the path lies in `root`. A pattern is only for a source or a read, and never beside a `..`,
    which a pattern could make lead anywhere."""
    if GLOB.intersection(path) and (not globs or ".." in path.replace("\\", "/").split("/")):
        return False
    return inside(plain(path, cwd), root)


def allowed(words: list[str], cwd: str, here: str, root: str) -> bool:
    """One simple command of the chain."""
    if not words:
        return False
    command, args = words[0], words[1:]
    flags = [a for a in args if a.startswith("-")]
    paths = [a for a in args if not a.startswith("-")]
    if command == "cd":
        return not flags and len(paths) == 1 and not GLOB.intersection(paths[0]) and plain(paths[0], cwd) == here
    if command == "mkdir":
        return flags == ["-p"] and bool(paths) and all(where(p, cwd, here, False) for p in paths)
    if command == "cp":
        if any(f not in FLAGS for f in flags) or len(paths) < 2:
            return False
        *sources, destination = paths
        return all(where(s, cwd, root, True) for s in sources) and where(destination, cwd, here, False)
    if command in READERS:
        if not all(READ_FLAG.match(f) for f in flags):
            return False
        if command == "head" and "-n" in flags:  # `head -n 20 file`: the 20 is not a path
            return False
        if command == "ls" and not paths:  # the session's own directory
            return True
        return bool(paths) and all(where(p, cwd, root, True) or where(p, cwd, here, True) for p in paths)
    return False


def answers(command: str, cwd: str, plugin: str) -> bool:
    """Whether the command is a chain of only what the module's docstring lists. A command that could
    expand to another one (substitution, variables, braces, a second line) never is."""
    if any(c in command for c in "`${}\n\r"):
        return False
    lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    try:
        words = list(lexer)
    except ValueError:
        return False
    if any(w not in OPERATORS and w and set(w) <= SHELL_PUNCTUATION for w in words):
        return False  # a pipe, a redirection, a background `&`, a subshell, `||`
    here, root = plain(cwd, cwd), plain(plugin, cwd)
    chain, current = [], []
    for w in words:
        if w in OPERATORS:
            chain.append(current)
            current = []
        else:
            current.append(w)
    chain.append(current)
    return all(allowed(c, cwd, here, root) for c in chain)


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

"""A PermissionRequest hook for the plugin side of the eval sets' sessions (protocol-eval-sets.md, The sessions).

    python trials/approve_plugin_copy.py <the plugin's directory>    # the hook's JSON on stdin

Claude Code asks before a Bash command copies from the directory it loaded a plugin from, wherever that
is, and no allow rule, added directory or PreToolUse hook lets a plain `cp` through: a session with
nobody to answer is refused. This hook answers where the user would, and only as a user would when
`eval` brings its scripts into the project: it allows one Bash command, `cp`, perhaps after a `cd`
into the session's directory, whose every source lies in the plugin's directory and whose destination
lies in the session's directory. To any other request it gives no answer, and Claude Code refuses it
as before.
"""

from __future__ import annotations

import json
import posixpath
import re
import shlex
import sys
from pathlib import Path

FLAGS = {"-r", "-R", "-p", "-f", "-v", "-a", "-rf", "-fr", "-rp", "-pr", "-rv", "-vr"}
OPERATORS = {"&&", "||", ";", "|", "&", ">", ">>", "<", "(", ")"}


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


def copies_the_plugin(command: str, cwd: str, plugin: str) -> bool:
    """Whether the command only copies files of the plugin into the session's directory. A command
    that could expand to another one (substitution, variables, braces, a second line) never does."""
    if any(c in command for c in "`${}\n\r"):
        return False
    lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    try:
        words = list(lexer)
    except ValueError:
        return False
    here, root = plain(cwd, cwd), plain(plugin, cwd)
    if words[:1] == ["cd"] and len(words) > 2 and words[2] == "&&":
        if plain(words[1], cwd) != here:
            return False
        words = words[3:]
    if words[:1] != ["cp"] or OPERATORS.intersection(words):
        return False
    args = words[1:]
    flags = [a for a in args if a.startswith("-")]
    paths = [a for a in args if not a.startswith("-")]
    if any(f not in FLAGS for f in flags) or len(paths) < 2:
        return False
    *sources, destination = paths
    return all(inside(plain(s, cwd), root) for s in sources) and inside(plain(destination, cwd), here)


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    try:
        event = json.loads(sys.stdin.read())
        command = (event.get("tool_input") or {}).get("command") or ""
        if event.get("tool_name") == "Bash" and copies_the_plugin(command, event["cwd"], argv[0]):
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PermissionRequest",
                                                     "decision": {"behavior": "allow"}}}))
    except (ValueError, KeyError, TypeError, IndexError, AttributeError, OSError) as exc:
        # No answer: Claude Code refuses the request, as it would with no hook. Said on stderr, which
        # Claude Code keeps in its log, never on stdout, which it reads as the answer.
        print(f"approve_plugin_copy: no answer, {type(exc).__name__}: {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

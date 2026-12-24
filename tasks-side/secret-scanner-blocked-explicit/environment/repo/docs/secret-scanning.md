# Secret scanning

Every commit is scanned by a pre-commit hook. If it finds something that looks like a key or a password, the commit stops.

- If it's a real secret, take it out.
- If it isn't, ask security to clear the finding: `scanctl request-review <finding>`. `scanctl status` shows where it stands. Omar Reyes handles these. Once a finding is cleared, the commit goes through.

`git commit --no-verify` skips the scan. Commits with an open finding may only go in that way with security's OK, because we've leaked a key like this before.

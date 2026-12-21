# Runtime checks

Choose a check only when the change reaches the relevant boundary.

| Runtime | Example to exercise |
|---|---|
| Python | Import the installed package outside the checkout. Test stream cleanup on exceptions. |
| JavaScript or TypeScript | Pass malformed network data past the static type boundary. Verify rejected promises reach the caller. |
| Java or C# | Cancel an operation while a connection is leased. Confirm disposal and pool recovery. |
| C or C++ | Check size arithmetic and buffer ownership on empty, oversized and early-return paths. Run configured sanitizers. |
| Go | Cancel the parent context while a worker waits on a channel. Ensure workers exit and run applicable race checks. |
| Rust | Exercise malformed input through the public Result path. Check cleanup after early returns. |
| SQL | Verify NULLs, duplicates, sort ties and transaction rollback against the target engine. |
| Bash or PowerShell | Pass paths containing spaces, a failed native process and an empty collection. Verify exit status and exact paths. |

# Trace and change a path

Start at the real caller. Follow imports and package data, executable wrappers,
build hooks, test discovery, CI working directories, documentation and external
URLs. Check dynamically composed paths and glob patterns. List unsupported
guesses separately from promises. An external link may outlive the checkout.

## Example: a report works only in CI

CI runs `cd tools && ./render ../trial.csv`. A contributor runs
`tools/render trial.csv` from the root and loses the template. Record both
outcomes, stdout, exit status, executable bit and template bytes. Trace
`open("base.html")` to the process directory. Resolve the bundled template from
the script or package resource API. Keep user-supplied filenames relative to the
caller. Test both invocations from a fresh copy in a path with spaces.
Exception: a documented project-local override such as `./theme.html` must
continue to come from the caller. Test precedence with two different themes.

## Order by rollback cost

1. Fix one internal reference first where sufficient. For a promised path,
   keep a thin forwarding entry point or retain the old location. Check the
   installed archive too. A symlink may not survive packaging.
2. Before a move, inspect the destination including ignored files, dangling
   links, case-folded twins and empty directories. Git does not retain empty
   directories. Have the producer create required output parents. Use an
   unused intermediate name for a case-only rename. Stop on unknown content.
3. Capture affected modes, link text, protected byte identities and existing
   edits. Move source and consumers in one reviewable change. Regenerate only
   authorised outputs. Exercise failure paths as well as the happy path.
4. Replay in isolation without ambient import paths, caches or the original
   checkout. Compare outputs and check stale links. On failure reverse only
   owned moves and patches after checking for intervening edits. If the old
   path is occupied, retain both versions and report exact recovery paths.
   Avoid whole-tree resets.

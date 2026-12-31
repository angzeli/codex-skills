# Define the reproducibility promise

Name the result, audience and version. Trace back from each figure, notebook
cell, manuscript input, bibliography and supplementary reference to the exact
code release, environment, parameters, seeds and source data. Keep notebook
execution state intact unless regeneration is authorised. Separate development
history from the materials a recipient needs to run a command.

## Example: replay Table 2 from a frozen instrument export

| Development artifact | Export decision and reason |
| --- | --- |
| `inputs/run-3.csv` | Include the licensed historical input. The instrument later changed its rounding, so today's download differs. Pin its edition, origin, units and checksum. |
| `cache/means.csv` | Generate with `python3 reduce.py inputs/run-3.csv`. The reducer creates the cache directory. Compare with recorded values. |
| `notes/operator.txt` | Keep the private shift log out. Check that the reducer reads no corrections from it. |
| `paper.tex`, `si.tex`, `refs.bib` | Include for a paper build. Both texts input the same generated table. A table-only code release can omit these consumers. |

Stage an empty directory from an explicit allowlist: frozen CSV, reducer,
environment lock, licence, provenance, run instructions and expected table.
Add build inputs only for promised builds. Check licence scope, attribution,
third-party redistribution permission and symlink targets before copying.
Escalate uncertain rights to the owner. Keep one editable recipe for shared
artifacts and identify any frozen copies by source version. Inspect staged
files including metadata and notebook outputs for disclosure.

From the isolated export with the development tree unavailable, install the
declared environment, replay the reducer, compare the table, then compile any
promised paper and SI and check citations. Record commands, versions and actual
outcomes. Only `python3 compare.py external/reference.csv` needs the separately
licensed optional comparator. Document its source, edition and access procedure
if shipping that extension.

**Exception.** If the private log supplies a required offset, excluding it
breaks replay. Identify the exact blocked command, missing field and affected
result. Seek an authorised input or agree a narrower claim and test it.
Never rewrite history, silently drop dependencies or present a blocked replay
as reproducible. Staging grants no publication rights.

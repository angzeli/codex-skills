# Choose a boundary by what changes together

**Flat utility.** A volunteer changes a conversion rule in `convert.py`, runs
`python3 convert.py sample.csv` and compares stdout with `expected.txt`.
The README already gives that command and names the fixture owner. Keep all four
files together. A new folder adds a working-directory decision without saving a
maintenance step. Reconsider when independent users need a supported import or
multiple commands start copying the conversion.

**Library and CLI.** When both a notebook and the CLI implement rounding, put the
rule in the library, keep argument parsing and exit codes at the CLI and test
both entry points from an installed package. Preserve the old import while it
is supported. A second distribution makes sense only with a separate lifecycle
or dependency constraint.

**Collection.** If clients install packages individually by directory URL,
the package owns every file it needs at runtime. Share contributor checks at
the collection root. For a shared formatter used only to build assets, run it
once at build time and ship generated, identified outputs. Do not create
editable forks or require a sibling checkout. If runtime consumers genuinely
need a common API and support dependency resolution, consider one versioned
library with explicit compatibility tests.

**Related publications.** Two papers draw from one calibrated table. Keep a
single authoritative table with its producer and units. Each paper owns its
text, figure recipe and submission checklist. Pin the exact table edition in
each recipe. Exception: an immutable submission bundle can include a snapshot
with provenance even when the development table continues to evolve. Direct
corrections to the producer and issue a new edition.

# Test the reader's route

Ask a newcomer to locate the editable source, run one supported command and
explain regeneration without guessing which copy is current. Note wrong turns
and missing prerequisites. Keep the landing page focused on purpose, selection,
a first invocation and limitations that affect the decision to use it.

For example, a table viewer once linked twelve study logs before showing how to
build a table. Put `python3 render.py samples/tiny.csv` next to its expected
output and show the routes readers need:

```text
render.py                  Table producer
samples/tiny.csv           Runnable input
studies/README.md          Evidence by version and known limits
CONTRIBUTING.md            How to add a renderer
```

The evidence index should point to each original report and distinguish the
tested runtime, benchmark revision, measured result, missing evidence and
replay instructions. Link to a single maintained explanation for installation
or contributions. Resolve relative links from each referring file, check
fragments and retain old anchors when moving explanations.

Exception: if only tiny inputs fit in memory, state that beside the quick start
even when the full measurements live elsewhere. A short map can be omitted
when the first command already exposes every relevant path.

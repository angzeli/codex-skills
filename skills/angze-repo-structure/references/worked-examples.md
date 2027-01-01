# Choose the repair that keeps the promise

- **Neater imports, broken clients.** Moving `orbit.py` under `src/core/` makes
  the tree symmetric but breaks `from orbit import period` in the installed
  wheel. If the only friction is locating the formula, link directly to the
  existing module. If extraction is warranted, export the same object from
  the old module and test the wheel outside the checkout.
- **Relocated notebook.** A gallery requires `examples/tide.ipynb`. Moving it
  alone breaks `open("raw.csv")` in a kernel started beside the notebook.
  Update the documented launch directory and relative input together. Compare
  cell IDs, metadata, outputs and execution counts, then check the data read
  in a disposable copy. Exception: for a signed notebook keep the bytes and
  change only the launcher if that satisfies the gallery.
- **Clean-looking release.** A demo passes because a home-directory cache
  supplies `scale.csv`. Test with an empty home and no outside mounts.
  If the scale is restricted and indispensable, record the failed command
  and missing version. Replacing it with an invented constant invalidates
  the result.
- **Grouped collection.** Putting `plugins/paint` into `plugins/art/paint`
  breaks installer URLs and one-level discovery. Add categories to the
  catalogue instead. Test that the documented direct path installs alone
  and that a deliberately incomplete sibling fails collection validation.
  Revisit the boundary only with evidence that clients can migrate.

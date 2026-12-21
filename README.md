# Israeli publication inventory

This release pairs the frozen journal with legislative commit `a2d6973da15815d0463f90da77a3e706636e7131`. Put the independent legislative checkout at `../lawbook-israel` and the register tools at `../lawbook-tools`.

Run `python3 -B tools/inventory.py` for the verified inventory or add `--queue` for missing links and edition-specific review status. Both commands check the entire journal against the history. The register is a dated snapshot. Its links do not establish commencement or legal effect.

This local reconstruction contains the inventory, replay inputs and reading tools. Review source redistribution rights before publication. Draft interpretations, the current fixture set and publication credentials are excluded.

## Reading every published rule

With the sibling engine, reader, register tools and legislative checkout available, run:

```sh
(cd ../hereby && lake build law)
python3 -B tools/publish.py ../dist/reading
node check-reader.mjs ../dist/reading
```

Use a fresh destination. Serve that directory as static files with JavaScript modules and raw gzip files. Use Node 22 for the tree check. With Playwright and Chromium installed, run `node browser.cjs SITE_ROOT` with a trailing slash. The catalogue is small enough to load once. Each law and edition has its own compressed payload, fetched on selection.

The publisher verifies the journal before parsing the rules from each event. The register mapping supplies title identity. Citations come from the local clause labels and the numbered transcription. The default order follows the first cited section. The other clauses of that definition remain together. Select a condition to see its arguments, a heading to inspect the code, or a citation to see the text. The latest edition means the last publication included in the journal. It makes no claim about legal effect on any given day.

The Hebrew wording adapter spaces identifiers, keeps the argument list visible and translates the logical operators. It cannot unpack a judgment compressed into a predicate name. It does not type check a whole assembly or decide a case. Calendar dependencies can remain external. The earlier illustrated release and its interactive fixtures are separate publications.

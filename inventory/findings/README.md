# Findings waiting for repair

Each file lists points where a second model, reading a law beside its rules, found that the rules say something else than the text.
Every author test of these laws passes. The reports come from language models of the same provider as the authors, the replacement
lines were never compiled, and no lawyer has checked them.

To repair a law, check each point against `text.he.txt`, apply it, add a situation that failed before, and run the usual checks.
Remove a point from the file when it is repaired or rejected, and note a rejected one in the law's `REVIEW.md` if others may raise it
again. Delete the file when it is empty.

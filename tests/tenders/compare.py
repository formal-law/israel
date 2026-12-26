"""Compare the two printings of §3(b) on identical records, before publication of a lawbook."""
import os
from pathlib import Path
from subprocess import DEVNULL, run
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
israel = here.parents[1]
hereby = israel.parent / "hereby"
law = Path(os.environ.get("LAW", hereby / ".lake/build/bin/law")).resolve()
lexicon = hereby / "lexicons/he.txt"
title = "חוק-הרשויות-המקומיות-מכרזים-משותפים"
first = "1972-08-04-0666-0155"
corrected = "1972-11-02-0670-0006"
record = here / "tenders.law"
historical = here / f"tenders-{first}.law"
if historical.read_text().splitlines()[1:] != record.read_text().splitlines()[1:]:
    raise ValueError("The two editions need identical facts")

with TemporaryDirectory() as tmp:
    folder = Path(tmp)
    for edition, name in ((first, f"tenders-{first}"), (corrected, "tenders")):
        rules = israel / "publications" / edition / "files" / title / "rules.law"
        manifest = folder / "comparison.parts"
        manifest.write_text(f"book {rules} lexicon {lexicon}\nrecord {record} lexicon {lexicon}\n")
        run([law, "verify", manifest, here / f"{name}.contract"], check=True, stdout=DEVNULL)
        print(edition, "author checks passed. New non-sewerage direction on 2 November",
              "qualifies" if edition == first else "falls outside §3(b)")

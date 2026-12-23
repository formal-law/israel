"""Compare a specified non-sewerage project across the §3(b) correction."""
from pathlib import Path
import os
import subprocess
import tempfile

here = Path(__file__).resolve().parent
root = here.parents[2]
law = os.getenv("LAW", root.parent / "law/.lake/build/bin/law")
lexicon = root.parent / "law/lexicons/he.txt"
with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    for prefix, original in [('1972-08-04-0666-0155', True), ('1972-11-02-0670-0006', False)]:
        statute = root / 'israel/events' / prefix / 'files/חוק-הרשויות-המקומיות-מכרזים-משותפים/rules.law'
        # Only the first edition has an input for a specified subject.
        facts = (here/'tenders.law').read_text() + ('\nכן מסויים(כללי)\n' if original else '')
        (base/'facts.law').write_text(facts)
        (base/'case.parts').write_text(f'book {statute} lexicon {lexicon}\nrecord facts.law lexicon {lexicon}\n')
        neg = '' if original else 'not '
        (base/'case.contract').write_text(
            f'define correction()\n  under "{prefix}" if {neg}רשאי_להורות(@כללי) and {neg}ועדה(@כללי)\n')
        subprocess.run([law,'verify','case.parts','case.contract'], cwd=base, check=True)
        print(prefix, 'direction and committee', original)

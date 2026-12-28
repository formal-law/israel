# When every call uses the same names

A letter arrives before the addressee takes office. The question is
whether delivery to that person counts as delivery to the minister.
In the [resignation example](../../tests/il2001206/resignation.facts),
the argument is called “minister” in each call. The input records
the **recipient**. A separate test establishes which office that
person held when the letter arrived.

The names in a caller can give a useful first reading of an unnamed
input. The input can have wider or narrower scope. These studies of
the supplied texts, records and draft models are by language models.
No lawyer has checked them.

## How often do the names agree?

We used the [participant audit](roles.md) to collect inputs with two
person positions. We kept those called at least once, with two different
variables each time, no single-letter person arguments, and the same
two spellings in the same order at every call. This rule gives no
assurance that the words are meaningful. A two-letter abbreviation can
pass. For example, at `36b22dafa`, the two names at the calls to
`il2001098` line 50 are abbreviations.

At the initial `924cd5390` comparison, 593 inputs in 144 titles met
those criteria and already had both person fields named with more than
one letter. We compared the names in the declaration with the names in
its calls.

| Calls per input | Both matched | One matched | Neither matched |
| --- | ---: | ---: | ---: |
| One | 468 | 41 | 10 |
| Several | 69 | 2 | 3 |

Both labels can differ for good reasons. In the [gift model](../../tests/gift/),
both calls to the forgiveness test at line 37 use giver and recipient.
The input calls them creditor and debtor. Those are different roles in
the same situation. The agreement counts describe spellings already
used by authors who could see both sides. They are no measure of
prediction accuracy.

For current drafts, save the output of
`python3 -B tools/audit_roles.py --json` as `audit.json` outside the
checkout. For the comparisons below use [the same audit on earlier
rules](roles.md#reading-earlier-rules). The first snapshot predates the
tool. In the directory with the JSON file, collect each input as follows.

```python
import json

with open("audit.json") as source:
    books = json.load(source)["books"]
for book in books:
    for group in book["groups"]:
        calls = group["calls"]
        if group["kind"] != "input" or len(group["positions"]) != 2 or not calls:
            continue
        if any(c["one_letter"] or "value" in c["origins"] for c in calls):
            continue
        pairs = {tuple(c["arguments"]) for c in calls}
        if len(pairs) == 1 and len(set(next(iter(pairs)))) == 2:
            print(book["id"], group["line"], group["roles"], *pairs, len(calls))
```

## The unnamed inputs

At `36b22dafa`, after the [earlier naming work](callers.md), 88
inputs with a blank or one-letter name met the same criteria, up
from 21 in the original comparison. This is expected when an author
carries a new name through a definition. It creates evidence for
other inputs. Several people can still have different descriptions at
each step.

We took all single-edition, first-approximation titles with at least
three such inputs. Of 77 inputs, 74 had just one call. Authors read the
provisions, callers and available records. They retained 54 suggested
pairs and revised 23. The table lists the input lines in the [naming
commit](https://github.com/formal-law/israel/commit/bcc202d2c).

| Title | Lines | Kept | Revised |
| --- | --- | ---: | ---: |
| Adoption, il2000075 | 105–107, 113–117, 119, 260–262 | 12 | 0 |
| Terminal illness, il2000296 | 35–37, 40, 57, 60–62, 65–68, 101–102, 110–114, 119–121, 127, 129–130, 200–201, 261, 303, 321, 333, 340, 345–346 | 18 | 16 |
| Youth, il2000435 | 110–111, 365–368, 426, 468–471, 511–513 | 14 | 0 |
| Breeders, il2000642 | 387–388, 390 | 3 | 0 |
| Mental health, il2000747 | 18–19, 654 | 1 | 2 |
| Witnesses, il2000828 | 45, 48, 51, 54, 57, 60 | 6 | 0 |
| Antiquities Authority, il2001206 | 82, 84–85, 225, 228 | 0 | 5 |

* A [candidate for parenthood](../../tests/il2000075/locate.facts)
  can be the subject of an inquiry even if the answer comes back
  negative. We kept that qualification. In the [custody
  example](../../tests/il2000747/youth.facts), one question accepts
  a parent or guardian. The parentage input specifies parent and child.
  The custody finding takes the child **first**.
* [A person consulted](../../tests/il2000296/il2000296.facts) and
  a person seeking advice can both matter. The actor who consults
  may still need to prove responsibility. A separate physician can
  supply the advice. A person expressing a view at line 201 can
  be either a guardian or a temporary appointee.
* In [testimony](../../tests/il2000828/filing.facts) the second
  position can be an accused person or a civil defendant. The name
  preserves both routes.

The parsed rule comparison against `52442b9d1` and 66 draft jobs
passed. Only input names changed. A subsequent correction of an
evidentiary link must be reviewed separately. Hereby names describe
the interface. Calls still take their arguments in declaration order.

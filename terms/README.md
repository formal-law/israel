# Statements about a case

These are the one-case statements from the earlier Israeli lawbook's
Hebrew vocabulary, selected against the published editions here. A form
names **one predicate on one case**. Connectives between predicates,
alternatives, signs, the choice of local variables and the grounds of a
rule come from the book. An authored phrase can still contain a word
like או. Inspect it to see the single call.

Each `.forms` row has a name, a positive statement and optionally a direct
negative, separated by vertical bars. The file name is the book ID.
`common.forms` supplies shared readings only within the participating books.
For example הצעה has separate entries in the Contracts and Holy Places
books. Neither entry can change the meaning of the other.

A row in a `.context` file starts with the calling rule, the predicate
and optionally a first publication date. The whole pair of statements is
replaced at those calls. Inspect משכיר ידע בכריתה under
`#lease?rule=שלילת_פיצויים`. The statement uses המשאיל in this context.
The panel also displays the ordinary wording with המשכיר. Both are still
one input for the same case. Testing whether the people may differ
requires a more detailed formalization.

`tools/compile_terms.py` checks the edition data during publication and
writes the optional layer to `assertions.js`. It rejects ambiguous,
overlapping and unused entries. The reader selects by book, publication
identity and declared signature. Only a call with the actual case from
the heading can omit that role. An unrecognized edition or changed
signature cannot inherit the statement. A title can also use that
statement. Select it to inspect the formal heading.

The lost-property statements of the earlier vocabulary assumed a case
argument. Its published rules now name assets and participants. Sixteen
earlier lease terms also have no matching single-case declaration in any
included edition. Both sets were left out. Keep statements that require
other arguments in a vocabulary with explicit fields.

The build checks where a statement can be used. It cannot verify that the
words express the right claim or that a direct negative is its complement.
An unworded declaration can still use the ordinary projection.

# Extending the portable profile

1. Choose a boundary. Follow one CItem with local ID zero across at least two
   parents. Write down the historical answer and the allowed fields of a view.
2. Add a positive and negative example to `fixtures/cases.json`. Start each
   case from its named fixture. `domain` targets the declaration and `validate`
   targets the row list. Replace only the value at the supplied path. An empty
   path means no change. Numeric segments are array indices.
3. Run `python3 check.py`. Propagate the exact same fixture bytes to the three
   schema repositories. Execute each native validation suite and then
   [Conformance](https://github.com/fjellgrunn/conformance).
4. If a reader would accept data a prior reader rejected, spell out the
   compatibility boundary. Record which adapters reject it, with the reason.
   Never rewrite existing identities just to make the checks agree.

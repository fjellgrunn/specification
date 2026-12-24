# Portable Item profile 1

This draft uses MUST, SHOULD and MAY in the sense of RFC 2119 and RFC 8174.
The wire format is UTF-8 JSON. Implementations MUST reject unsupported versions
before writing. Source adapters MUST supply bounded values, reject duplicate
object members and avoid rounding numeric values while decoding. The reference
libraries operate on already parsed JSON. Wire equality ignores object member
order and whitespace, preserves array order, and distinguishes strings,
numbers, booleans and null. No Unicode normalization or case folding is implicit.

## Domain

The object has exactly `format: "fjell.domain/1"`, `name`, a positive integral
`version` and nonempty `items` indexed by kind. Version belongs to the
application. Names match `[A-Za-z][A-Za-z0-9_]{0,63}` in full and exclude
`constructor`, `prototype`, `toString`, `toLocaleString`, `valueOf`,
`isPrototypeOf`, `propertyIsEnumerable` and `hasOwnProperty`. All objects
described below are closed. Each kind declares five required members.

* `id` is `integer` or `string`. Use one type per kind even when serializing
  to media whose keys are always strings.
* `parents` names zero to five distinct ancestors, nearest first. The kind
  itself cannot appear. Every ancestor must declare exactly the remaining
  suffix as its own path. A containment cycle is invalid.
* `fields` maps names other than `key`, `events`, `refs` and `aggs` to
  `{type, nullable?, min?, max?}`. Type is `integer`, `string` or `boolean`.
  All fields are required. Only explicit `nullable: true` permits null.
  Integer bounds are inclusive safe integers with min ≤ max.
* `refs` maps relationship names to declared target kinds. Independent
  references may form cycles. Follow them only under an explicit read budget.
* `views` maps a name to an ordered, duplicate-free list of declared fields.

Portable integers have magnitude at most 9007199254740991, with negative
zero equal to zero. Compare parsed integers by value. Return `0` for `-0.0`
and `1` for `1.0`. This also applies to keys, parent locations, references,
versions, limits and data fields. Do not coerce numeric strings. A boolean is never an integer. Strings contain Unicode
scalars and no U+0000. String identifiers have 1–256 scalars. Binary values,
fractions and local timestamps need an explicit application encoding.

## Identity

A primary key is `{"kt":"team","pk":"harbor"}`. Contained keys require `loc`.
Each entry is exactly `{kt,lk}`. Every identifier must follow its own kind's
declared type. A PItem MUST omit `loc`. An empty array is invalid.

```json
{"kt":"registration","pk":0,"loc":[{"kt":"season","lk":"2026"},{"kt":"team","lk":"harbor"}]}
```

An identity token is compact UTF-8 JSON of the array `[kt,pk,[kt,lk],…]`.
Use unescaped scalars except quote, backslash and U+0000–001F. Escape the
latter as JSON.stringify does, with lower-case hex digits and short escapes
when available. No spaces. Canonicalize integral numbers to base ten.

```json
["registration",0,["season","2026"],["team","harbor"]]
```

A storage namespace MUST also distinguish the tenant, domain and applicable
policy scope. The token alone conveys no authority. Legacy keys such as
`"0"` and `0` must never be silently coalesced. A storage adapter that folds
case or converts types must use reversible encoding or reject the operation.

## Records and views

A complete Item MUST contain `key`, all scalar fields and `events`. Events
has `created`, `updated` and `deleted`, each with exactly `at`. An instant
is a real Gregorian UTC time `YYYY-MM-DDTHH:mm:ss.sssZ` with year 0001–9999,
hour 00–23 and second 00–59. Only the deletion instant can be null. The
profile specifies shape. Monotonicity, revisions and retention depend on the
application. If refs are declared, `refs` is mandatory and contains exactly
one `{key}` per declared label. Otherwise it is absent. References hold the
target's full typed key. The closed snapshot check requires unique identities
and every immediate owner and reference target to exist, including tombstones.
An authorized single Item check does not require loading related records.

A view is `{format:"fjell.view/1",key,view,fields}` with exactly the named
selection. A read view, graph result or cache fragment MUST NOT replace a
complete record. An edit supplies a nonempty map of explicitly authorized
scalar fields, leaves omitted fields untouched and validates the resulting
full record. A patch cannot change identity, membership, references or events.
The server remains responsible for revisions and lifecycle changes.

## Evolving the profile

Add a failing vector before changing any guarantee. A change that alters
identity, path order, accepted fields or losslessness needs an explicit
profile or application version and an opt-in reader. Keep a reader for old
snapshots until a verified rollback window has closed. A schema declaration
alone cannot certify that a business query gives the right answer.

# Fjell Portable Item specification

This repository defines how TypeScript, Python and Rust represent the same record, including its typed key, parent keys, fields, references and event timestamps. It contains the [profile](docs/profile.md), [JSON Schema](domain.schema.json), [storage operations](docs/operations.md) and test data.

The portable profile is optional. A Fjell 5 application may need a lossless mapping for embedded data, optional fields or additional event metadata. Reject data the profile cannot represent. The existing Fjell 5 wire format stays unchanged.

[Item model](https://getfjell.com/items.html) · [Conformance tests](https://github.com/fjellgrunn/conformance) · [Agent playbook](docs/playbooks.md) · [Source releases](https://github.com/fjellgrunn/specification/releases)

## Identify a record

A primary Item has an independent key. A contained Item also has a parent path. This is the key of [ledger entry 0](fixtures/ledger-items.json).

```json
{
  "kt": "entry",
  "pk": 0,
  "loc": [
    {
      "kt": "statement",
      "lk": "2026-11"
    },
    {
      "kt": "account",
      "lk": "acct-7"
    }
  ]
}
```

The immediate parent is the statement. Its parent is the account. A SQL lookup must match all three identifiers. Preserve the numeric ID `0` as a number. The independent merchant reference can change without changing the entry key.

## Query data from independent sources

The [adaptive read profile](docs/read-1.md) defines the required revision of each owner, how to combine disjoint results and what to return when an input is missing. A confirmed total and a complete list of IDs are separate guarantees.

<a id="try-the-two-journeys"></a>

## Check the fixtures

| Fixture | Record | Relationship | Expected result |
| --- | --- | --- | --- |
| [Ledger](fixtures/ledger.json) | [Entry 0](fixtures/ledger-items.json) | An entry belongs to a statement and account and references a merchant | Two USD entries total −3550 minor units and retain their original merchant |
| [Cup sample](fixtures/cup.json) | [Appearance 0](fixtures/cup-items.json) | An appearance references the registration recorded for match m42 | A subsequent transfer preserves the original attribution |

Run `python3 check.py` with Python 3.11+ to check the corpus, key samples and
positive snapshot closure offline. [cases.json](fixtures/cases.json) adds 58
acceptance vectors, including the unchanged snapshots. The Python checker
checks the corpus itself. Each runtime executes the actual positive and
negative validations in its own tests.

## Components

| Responsibility | TypeScript | Rust | Python |
| --- | --- | --- | --- |
| Domain checks and code generation¹ | [Schema](https://github.com/fjellgrunn/schema) | [Schema](https://github.com/fjellgrunn/rust-schema) | [Schema](https://github.com/fjellgrunn/python-schema) |
| Business invariants | [Contracts](https://github.com/fjellgrunn/contracts) | [Contracts](https://github.com/fjellgrunn/rust-contracts) | [Contracts](https://github.com/fjellgrunn/python-contracts) |
| Verified movement | [Bridge](https://github.com/fjellgrunn/bridge) | [Bridge](https://github.com/fjellgrunn/rust-bridge) | [Bridge](https://github.com/fjellgrunn/python-bridge) |
| Bounded reads | [Graph Planner](https://github.com/fjellgrunn/graph-planner) | [Graph Planner](https://github.com/fjellgrunn/rust-graph-planner) | [Graph Planner](https://github.com/fjellgrunn/python-graph-planner) |
| Disconnected edits | [Sync](https://github.com/fjellgrunn/sync) | [Sync](https://github.com/fjellgrunn/rust-sync) | [Sync](https://github.com/fjellgrunn/python-sync) |
| Effective and recorded history | [Time](https://github.com/fjellgrunn/time) | [Time](https://github.com/fjellgrunn/rust-time) | [Time](https://github.com/fjellgrunn/python-time) |

¹ One generator emits artifacts for all three languages. Validation runs
natively in each language. Tools have one implementation each
([Doctor](https://github.com/fjellgrunn/doctor),
[Studio](https://github.com/fjellgrunn/studio),
[MCP](https://github.com/fjellgrunn/mcp)). The tools and libraries have separate source releases.

Synthetic records adapted from
[example-team](https://github.com/fjellgrunn/example-team/tree/785acd728d555d5a5e91841f5bb22b3ba64e72cc/fixtures),
Apache-2.0. See [LICENSE](LICENSE).

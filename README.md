[![Fjell Specification · Reference. The Portable Item model.](https://raw.githubusercontent.com/fjellgrunn/.github/852d51c72c2be6148576036a765d66b113c54f45/art/specification.jpg)](https://getfjell.com/portable.html#tools)

[Field guide](https://getfjell.com/portable.html#tools) · [Library map](https://getfjell.com/architecture.html) · [For agents](https://getfjell.com/agents.html)

# Fjell portable Items · Draft 1

> Start here when two implementations disagree. Write down the typed key and the answer the application needs before comparing the storage layouts.

**Can ledger entry zero make a round trip without changing its owner?** Can a
player transfer clubs without moving yesterday's goals? A portable model needs
to retain the answers to those questions as well as the data types.

This repository defines a small, testable profile of the [Fjell 5 Item
model](https://getfjell.com/items.html). Existing applications can opt in at
a boundary. It makes no changes to the Fjell 5 wire format. Existing Items
with embedded data, optional fields or additional event metadata may need a
lossless mapping or a future profile. Reject unsupported data explicitly.

[Normative profile](docs/profile.md) · [CRUD and storage](docs/operations.md) ·
[Agent playbook](docs/playbooks.md) · [JSON Schema](domain.schema.json) ·
[Conformance](https://github.com/fjellgrunn/conformance)

## Try the two journeys

| Domain | Identity | Relationship | Acceptance test |
| --- | --- | --- | --- |
| [Cup](fixtures/cup.json) | [Appearance 0](fixtures/cup-items.json) belongs to match m42 | Its registration belongs to a season and team and references a player | The scorer and team stay fixed after a transfer |
| [Ledger](fixtures/ledger.json) | [Entry 0](fixtures/ledger-items.json) belongs to a statement and account | It references a merchant independently of ownership | Two USD entries total −3550 minor units and retain their original merchant |

A PItem has its own identity. A CItem needs the full, ordered owner path.
A reference targets another complete key. Those choices describe how long a
relationship should last, independently of table, document or cache layout.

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
[MCP](https://github.com/fjellgrunn/mcp)). All are source previews.

Synthetic records adapted from
[example-team](https://github.com/fjellgrunn/example-team/tree/785acd728d555d5a5e91841f5bb22b3ba64e72cc/fixtures),
Apache-2.0. See [LICENSE](LICENSE).

[Adaptive read profile 1](docs/read-1.md) defines owner cuts and partial detail.

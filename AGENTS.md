# Using specification with an agent

Use a written, executable profile to settle disagreements about a key, an Item or a named view across language implementations.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `domain.schema.json`, `check.py`. This project provides reference material. Follow the cited implementation to test a runtime claim.

Read the schema beside the valid and rejected examples. Use the repository checker to distinguish structural acceptance from agreement on the query results.

**Skip it when appropriate.** A model confined to one module can stay local until another consumer needs an independent definition.

**First test.** Change the declared identifier type or use an unknown view name. The consuming implementation must detect the disagreement.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.

---

## Working in the source repository

The following project notes apply to the source checkout. Some commands and links refer to tests or tools omitted from installed packages. Check the cited revision before comparing results.

# Working on specification

Portable Item and domain specifications, adapter capabilities and wire examples. This is a source release. Read the [README](README.md) and
[playbook](docs/playbooks.md). Use only local synthetic data for checks.
A projection is insufficient for a replacement. Preserve typed IDs, including
zero, immediate-parent-first containment and independent references. Never
silently fill in missing fields or treat an unsupported guarantee as available.

## Before opening a change

1. Add a failing example and describe the expected observable behavior.
2. For wire changes, update the [specification](https://github.com/fjellgrunn/specification)
   and the [shared conformance suite](https://github.com/fjellgrunn/conformance).
   Apply equivalent tests to each implementation. Keep prior fixtures versioned.
3. Run the commands below from a clean checkout. Record failures, skips and
   environment differences. Never publish as a side effect of testing.

```sh
python3 check.py
```

For owner cuts use [read-1](docs/read-1.md) and the versioned conformance fixture.

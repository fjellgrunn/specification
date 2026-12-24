# What a storage adapter can promise

A common verb must have a declared effect. Adapters MUST report unsupported
guarantees before any write. The table describes implementation choices,
not a blanket guarantee for any backend or existing Fjell driver.

| Operation | Required effect | Relational | Document / object | Browser cache |
| --- | --- | --- | --- | --- |
| Create | Absent only, reject duplicate | Insert with complete unique key | Transactional create or generation precondition | Stage pending intent |
| Get | Same typed path, authorized view | Composite lookup | Encoded locator and key check | Check tenant, view and revision |
| Update | Existing key and expected revision | Conditional update, check affected count | Compare version at write | Enqueue a field patch |
| Upsert | Explicit insert or update policy | Named conflict target | Transaction or bounded CAS | Cannot grant server authority |
| Delete | Declared retention policy and revision | Tombstone or restricted delete | Conditional tombstone or delete | Invalidate dependent views |
| List | Stable order and scoped page | Keyset cursor including ties | Scoped index or bounded scan | Mark incomplete or stale results |

## Mapping a contained record

For a statement entry the relational identity is `(pk, statement, account)`.
A statement FK is `(statement, account)`. A separate merchant FK points
to `(merchant)`. A document can store entries under the statement, retain
the same keys and keep merchant references separate. Never infer history
from today's joins. A filesystem layout may encode the complete token as
base64url within a controlled namespace. Check path and component limits
before selecting that strategy. Avoid raw user-provided paths. An object
generation and a database transaction have different scopes.

## Moving a snapshot

1. Choose the source authority, consistent snapshot boundary, schema version,
   scope, tombstone policy and business assertions. Verify reads are complete.
2. Compare full typed identities and content. Plan creates, unchanged records,
   conflicts and unsupported capabilities without modifying either side.
3. Apply only preconditioned operations. Keep a durable record of writes the
   transfer actually owned. Report collisions and ambiguous outcomes explicitly.
4. Read the target back. Compare complete records, references and independent
   business answers. Verify a restore in a separate disposable store.
5. Cut over readers only after review. Rollback may remove only records this
   operation created and which are still at its recorded revision. Reconcile
   later edits explicitly. Never use broad deletes or alter the source.

A source and target that each provide single-record CAS do not automatically
provide atomic multi-record transactions. A client must handle interruption
and partial completion. A cache hit cannot prove write success.

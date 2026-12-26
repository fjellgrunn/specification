# fjell-adaptive-v1/read-1

An optional application view over disjoint complete owner snapshots. This
profile does not modify the Fjell Item wire format. Changes to these semantics
require a new edition and agreement by producers and consumers.

## Trusted boundary

The host authenticates the principal and resolves a fresh authorization decision
before **every** read, including continuation pages. Resolve the allowed owner
set and a nonsecret, opaque audience identifier for that principal, tenant and
grant. Rotate it on any policy or visibility change. Isolate provider state per
grant. Client fields are assertions to check, never authority. Reject a mismatch
with one generic denial before looking up data or returning any gap metadata.
An issuer may attest only to the partition assigned by the host. Authorize each
record before computing even the count. Do not infer a hidden partition.

Call `read(view, scope, required, detail, cursor?)`. The first view is
`failed-tests/1`. Scope has audience, policy revision, schema version, full
build key, filters (only {} supported here), and order (only ["shard","id"]).
Keys follow the portable Item profile. Preserve the type of each pk and lk
(including 0 and "0") and immediate-parent-first loc order. The fixture has
PItem build 84, CItem shards with local string keys linux, mac and win, and
test children with numeric keys 0, 1, 2. Required is an exact positive safe
integer revision for each and only each authorized shard. This is an owner cut,
not a simultaneous snapshot. Detail is "count" or "ids".

Include profile, view, scope, required and detail in the result binding. Bind
cache entries and opaque cursors to those same values, the authorized context
and the exact answer generation. Reject changed or expired continuations. A
page carries whole-cut counts, ordered gaps and one slice of identities. Follow
next until absent. Never sum page counts. Physical placement, credentials,
principals and raw evidence stay outside the envelope.

## Merge and answer

An authorized owner payload has view, build, shard, rev, failed, total and
optionally ids. Within a bound stream view and build may be factored out.
Counts are safe nonnegative integers and failed ≤ total. Reject an aggregate that would exceed 9007199254740991 before adding, without returning a rounded result. In this view ids are
strictly increasing distinct zero-based test numbers less than total, with
length failed. Omitted ids means count only, even when failed is zero.
An empty list attests complete detail. Reject malformed messages atomically.

Retain the highest revision per owner. On advance withdraw all support from
the previous revision, including when the new count is unchanged. Ignore lower
revisions and duplicate deliveries. At equal revision combine compatible detail
without losing known identities. Contradictory counts, totals or complete lists
make the revision disputed until superseded. Do not choose the last writer.
A known deletion is an authoritative newer empty snapshot for the partition,
not an eviction. Storage operations never create logical revisions.

For each permitted owner in ascending ASCII order:

1. No observation gives missing. A latest-only provider ahead of the requested
   revision reports unavailable-history. A disputed usable revision gives
   disputed. None contributes to observedCount.
2. An older undisputed observation contributes only to observedCount and gives
   outdated. A matching one also supports the confirmed count and total.
3. An exact count without requested ids gives insufficient-detail. Return only
   identities supported by exact undisputed revisions as [shard, id], in
   shard then numeric order. Count requests omit ids and detail gaps.

Any gap except insufficient-detail makes both confirmedCount and confirmedTotal
null. Do not act on observedCount as a confirmed answer. Consumers invalidate
claims by owner revision, never by a change in total alone.

## Acceptance

See conformance/fixtures/fjell-adaptive-v1/read-1/build-84.json (SHA256
6ae64316dc3d54fa26b5b46a44c1d92e2a6af42ef8bc69631fcb441207f04fb9).
Seven successive reads request ids. Each send array is a sequence of trusted
owner messages in the bound scope. Expected objects are the complete answer
body before pagination. The Mac revision 1 complete list [0,2] arrives as
late replay. The first observed three cannot confirm the answer. Later two
failures in nine tests survive Linux's identity correction. A consumer must
drop the old Linux inference immediately while retaining the Mac inference.
Run the same sequence with optimization off and on. Restore the previous
provider and discard its cursors on rollback.

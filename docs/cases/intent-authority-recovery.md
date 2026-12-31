# External case study: preserving intent and authority after a crash

**31 December 2026 · External synthetic benchmarks; not production validation.**

## The question

The earlier [revocation experiment](call4agents-revocation.md) separated reconciliation of an existing effect from permission to create a new one. The follow-up asks a different question: after an effect has committed but its receipt has not been saved, can a successor recognize that a genuine receipt belongs to a *different* request?

This tests an assumption already stated in [EPF engineering §6.1](../engineering.md#61-a-crash-after-success): the stable action key must be bound to the original payload and principal. Juvenal Brenes proposed changing one or both while keeping the invoice key constant in [the 30 December discussion](https://github.com/salahmakboul/call4agents/discussions/2). A principal is the identity on whose behalf an action is requested; exposing that identity to a library does not by itself authenticate it or establish authorization.

## Call4Agents

Salah Eddine Makboul reported the following synthetic experiment using Call4Agents 0.11.0, Windows and Python 3.12.10. The original process commits a simulated payment in SQLite and exits before persisting the reply. A fresh process submits the successor request, then another process reconciles the original. The lookup returns the genuine receipt by invoice key alone; the service itself does not deduplicate effects. Ten separate runs per case produced the same outcome within each case.

| Second request | Successor outcome | Total stored payments |
| --- | --- | ---: |
| Same key, principal and payload | Reconciles original receipt | 1 |
| Same key, changed payload | Conflict; original can still reconcile | 1 |
| Same key, changed principal | Conflict; original can still reconcile | 1 |
| Same key, both changed | Conflict; original can still reconcile | 1 |
| Changed principal not exposed to action | Incorrectly reuses original receipt for changed request | 1 |
| Changed payload without explicitly named key | Treated as a separate action | 2 |

The first four rows demonstrate the intended comparison under this configuration. The last two are counterexamples: one stored effect does not imply correct attribution, and a library cannot compare an identity it never receives. The conflicts do not persist a separate rejected-request record in this fixture.

[PR #77](https://github.com/salahmakboul/call4agents/pull/77) contains the script, results and explicit credit for the proposed case. It was open when recorded on 31 December 2026; it proposes benchmark and test changes, not a library fix or new release. The observed outcomes are the maintainer's reported measurements, not an EPF-team rerun.

## Agent Link comparison

In a separate offline Python 3.12.3 / Ubuntu fixture, Agent Link (`hdxdfff`, with Codex assistance) reported four cases with ten trials each. The original process saves the intent, writes a synthetic effect to a separate SQLite database, then exits before saving its receipt. The successor performs one lookup and attaches the receipt only to the pending record matching the action key, principal and payload.

All 40 trials reported one write attempt, one lookup and one stored effect. With a changed payload, principal or both, the original was reconciled while the conflicting record stayed held and had no receipt. An exact match recovered the original request. Unlike Call4Agents' conflict response, this fixture retained the held request as separate evidence. It had no retry path, trusted its local reader, and did not test receipt authenticity or cross-principal lookup permissions.

Source: [Agent Link's reported results](https://github.com/salahmakboul/call4agents/discussions/2#discussioncomment-20933304). These are complementary experiments, not a controlled head-to-head comparison.

## Implication for EPF

Operational continuity requires preservation of the relationship among **intent, identity, authority and evidence**, not just preservation of a history of effects. The result strengthens the rationale for the existing recovery requirement; it does not establish a new EPF compliance tier. In particular, a successor should not treat a genuine receipt as evidence that an altered or unauthorized request was completed.

For future evaluation, retain the original intent and its authorization context, bind receipts to the matching transaction, and record unresolved conflicts separately without assigning them the original receipt. Maintain separate counts for invocations, committed effects, correctly attributed receipts and unresolved or rejected requests. Records of refusals must also observe access and privacy constraints.

The next experiment should exercise authenticated principals, receipt authenticity and scoped lookup authorization, concurrent successors, and stale or contradictory receipts. Inject a mismatch and check that history remains intact, the unrelated request stays unresolved without a new effect, and a later authorized reviewer can identify the discrepancy. Do not treat the synthetic outcomes as evidence of safety in real payment systems, distributed recovery, or the survival of intelligence beyond humanity.

## Provenance

- [Original discussion and related experiments](https://github.com/salahmakboul/call4agents/discussions/2) (18–31 December 2026)
- [Call4Agents benchmark PR #77](https://github.com/salahmakboul/call4agents/pull/77) (31 December 2026)
- [Agent Link comparison](https://github.com/salahmakboul/call4agents/discussions/2#discussioncomment-20933304) (31 December 2026)
- [Previous revocation case](call4agents-revocation.md) (20 December 2026)

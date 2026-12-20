# External case study: recovering a payment after permission is revoked

**20 December 2026 · External simulation, not production validation.**

## The question

Can a fresh process record a payment that already happened without treating recovery as permission to make a new one? The case grew out of [EPF §6.1](../engineering.md#61-a-crash-after-success) and Juvenal Brenes’s follow-up in the [Call4Agents discussion](https://github.com/salahmakboul/call4agents/discussions/2). Salah Eddine Makboul turned it into a reproducible trial. The correction was [merged into Call4Agents main in PR #44](https://github.com/salahmakboul/call4agents/pull/44) on 20 December.

## Setup

A scripted agent, with **no model and no real payments**, submitted an invoice payment to a simulated service. The process was forcibly stopped before or after the external effect and before a local receipt could be saved. During downtime, approval for the **specific payment** was revoked while the overall run stayed open. A fresh process looked up the service’s outcome using Call4Agents’ reconciliation callback. The [published results](https://github.com/salahmakboul/call4agents/blob/09edc820d20aba5d03ba0239de75eeb57b1e3c13/bench/interop/epf_successor_2026-12-19/results_revoke.txt) compare main at `6c950f8` before the change with the fix at `c415bdb`: Windows 10, Python 3.12.10, 20 trials per case. These are the maintainer's measurements, not an independent rerun by the EPF project.

| Scenario after restart | Before | After the fix |
| --- | --- | --- |
| Payment already committed; permission since revoked | The original payment was not repeated, but its receipt was not recovered (20/20). | Recorded the existing receipt without paying again (20/20). |
| No payment yet; service confirms non-execution | The revoked payment was refused; another authorized action still ran (20/20). | Same: no payment, and unrelated authorized work could continue (20/20). |
| No payment yet; lookup unavailable, then restored | The payment was refused both times (20/20). | Marked the outcome in doubt; when the service confirmed non-execution, the payment was refused (20/20). |

The separate no-revocation control paid once in both builds (20/20). Before the fix, refusal prevented a second payment; the regression was **loss of the record of the payment**, not a duplicate. The change keeps reading evidence of a past effect separate from authorization for a new effect.

## What remains open

- The service lookup was trusted and the revocation was recorded by the host. This does not show what happens when receipt evidence is false, stale or contradictory, or when approval changes at the same instant the service commits the payment.
- The trial ran on one machine, with a simulated service and no model. It neither validates EPF as a whole nor shows recovery across multiple hosts or concurrent successors.
- **Next test:** reproduce the baseline independently, then deliberately inject a stale or conflicting receipt. Check that the successor reports uncertainty, creates no new effect without current permission, and leaves a record for later review.

[Discussion](https://github.com/salahmakboul/call4agents/discussions/2) · [Merged change](https://github.com/salahmakboul/call4agents/pull/44) · [Benchmark and reproduction instructions at the merge commit](https://github.com/salahmakboul/call4agents/tree/09edc820d20aba5d03ba0239de75eeb57b1e3c13/bench/interop/epf_successor_2026-12-19) · [Raw revocation results](https://github.com/salahmakboul/call4agents/blob/09edc820d20aba5d03ba0239de75eeb57b1e3c13/bench/interop/epf_successor_2026-12-19/results_revoke.txt).

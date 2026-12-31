# EPF engineering companion

## A layered reference architecture for entropy-resistant autonomous systems

**Juvenal Hernando Brenes Bobea** · Santo Domingo, Dominican Republic  
[Return to the main paper](EPF.md) · **Engineering study** · Based on [EPF v2](https://doi.org/10.5281/zenodo.20617348) · 12 December 2026

This manuscript revises the author's six-layer framework. OpenAI ChatGPT assisted with the revision, derivations, code and simulations. The DOI identifies the prior work. This draft has no separate release or endorsement.

This companion studies bounded service continuity with human oversight. Its tier criteria apply to that setting. Neither the presence of an operator nor the existence of a reliable external service is assumed in the main paper. A service tier alone cannot establish persistence after human maintenance ends.

### Abstract

An agent submits a request, loses power and restores a checkpoint taken one second before submission. Its memory passes every integrity check. Should it submit again? The answer depends on evidence outside the checkpoint, the authority still in force and the energy available to reconcile the two records.

EPF treats persistence as the ability to continue an authorized service through specified disturbances while preserving the obligations that survive a restart. Six layers connect physical resources to collective governance. We give each layer an observable failure condition and join them in a recovery test. We also derive a finite-horizon energy reserve rule and evaluate six scheduling policies over all 4,096 supply sequences in a small model. The rule completes every feasible sequence, at a substantial cost in optional work. A second model isolates the consequences of losing a receipt. Neither experiment measures a deployed AI system.

## 1. What has to persist?

Consider a remote station that observes a water network. Every hour it must record a reading or explicitly mark a gap. It may spend spare energy refining a demand forecast. It may submit a maintenance request only while authorized. An operator can withdraw that authority while the station is offline.

The box, the forecasting model and the service have different lifetimes. A replacement box can continue the service. A running box can lose it by silently inventing missing readings. A restored agent can violate it by acting on yesterday's permission. An orderly stop can fulfill the contract.

Before evaluating the station, record the following.

- **Boundary.** Name the principal, devices, stores, external services, clocks and human dependencies. Identify which failures they share.
- **Horizon.** Fix the observation interval, response deadlines, permitted outages and end conditions. Include the cost of safe shutdown.
- **Obligations.** List essential work, optional work, forbidden effects and evidence of completion. Specify what may be forgotten, what must be erased and which records may survive.
- **Disturbances.** Define an enumerable set of scenarios or a sampling distribution, including simultaneous faults and the limits of the model.

For scenario $d$ and horizon $H$, let $I_t$ mean that all hard invariants hold at step $t$, and $O_H$ mean that every obligation due by the horizon has a permitted disposition. The trial result is

$$
P_H(d)=\mathbf{1}\left\{O_H \land \bigwedge_{t=0}^{H} I_t\right\}.
$$

Report the failing scenarios and first violated obligation alongside the aggregate. A missing audit record leaves the verdict **unknown** unless its absence itself violates an obligation. Count unknowns separately and keep them in the denominator. Score useful work separately so an idle machine cannot win by conserving power. A shutdown requested by the principal changes the remaining obligations according to the predeclared contract. The system has no authority to prolong its own operation.

## 2. Three quantities that must stay separate

Physical entropy has units of J/K. The station accounts for usable electrical energy in joules at a declared meter boundary. A full exergy analysis also requires a reference environment. Shannon entropy describes uncertainty under a specified probability distribution. Variational free energy in a probabilistic model bounds negative log evidence under the usual variational assumptions. None of these quantities gives a conversion rate between a stale permission, a lost bit and a joule.

For ideal isothermal reset of an unbiased bit in a symmetric memory, the familiar lower bound on dissipated heat is $k_B T\ln 2$ [1]. Counting updated weights does not determine device heat. Reversible residual networks can reconstruct activations during backpropagation [2]. Measure recomputation, writes and communication before claiming an energy saving.

The biological analogy in EPF is organizational continuity through material change. Simon's near-decomposability motivates separating time scales [3]. Ashby's requisite variety motivates testing whether the controller can distinguish cases requiring different responses [4]. Ten disturbances may admit one safe response. Two indistinguishable disturbances requiring incompatible responses can defeat a controller with a thousand actions. An interface becomes a Markov blanket only under a model establishing the relevant conditional independence.

The engineering hypothesis is that **sharing recovery obligations across layers improves service under coupled faults**. An independent energy manager and checkpoint manager are a meaningful baseline. If integrating them costs more than it saves at equal safety and service levels, the hypothesis fails for that deployment.

## 3. The six layers

Read the table from the bottom of the physical stack upward. Each row names evidence the next layer can actually use.

| Layer | Output to other layers | Failure exposed by a test |
|---|---|---|
| L0 · Physical substrate | Available energy, uncertainty, thermal limits and reserved shutdown cost | An admitted operation crosses a limit before it can stop |
| L1 · Integrity and persistence | Verified checkpoint, schema, event frontier and effect receipts | A valid but stale snapshot silently supersedes a later event |
| L2 · Common learning | Versioned model, evaluation record, compatible reader and migration path | A replacement model drops a required capability |
| L3 · Embodiment | Validated observations, permitted actions and fallback behavior | A missing reading is accepted as zero |
| L4 · Memory and agency | Outstanding obligations, deadlines, evidence and current authority | Recovery repeats a completed action or revives a revoked task |
| L5 · Federation and evolution | Membership, decision rules, lineage and conflict resolution | Two successors both claim exclusive authority |

### 3.1 L0 and L1 · Keep the evidence affordable

Measure supply, storage losses, load and temperature over the same interval. Report corrected and uncorrected errors separately per device-hour with exposure and hardware class. A zero denominator makes a ratio unusable. Include common power, firmware and clock failures when counting independent replicas.

Record a checkpoint's content digest, parent, schema, policy epoch and last included event. Compare with a trusted current frontier before restoring privileges. Across components, account for messages in transit [5]. A checksum alone cannot detect replay of a valid older state.

Define the recovery point objective (RPO) as the maximum acceptable loss of committed history in time, and the recovery time objective (RTO) as the maximum acceptable delay to verified service. Measure actual loss and delay during fault injection. Report unrecovered trials explicitly. For external effects, even one lost receipt inside an acceptable time window may be consequential.

### 3.2 L2 and L3 · Preserve competence across change

On a frozen, held-out task set, report paired score changes, critical regressions and energy separately. For a higher-is-better score $S$ and positive measured update energy,

$$
GE = \frac{S_{\rm after}-S_{\rm before}}{E_{\rm update}}.
$$

A score change from 0.80 to 0.82 at 400 J gives 0.00005 score units/J. Include failed attempts, data transfer and storage in the declared boundary. Report evaluation energy separately and repeat across seeds. GE remains exploratory. It cannot excuse a lost critical skill. For migration, publish the fraction of a predeclared device matrix passing the same suite.

At L3, pair each disturbance class with an observation, action envelope and deadline. Test a broken sensor separately from a genuine zero reading. Report success by class and disclose the weights behind any average. Charge the energy of failures to total task energy before dividing by successful tasks. With no successes the ratio is undefined.

### 3.3 L4 · What identity means operationally

Separate durable commitments from model weights, conversational summaries and disposable caches. At an upgrade, replay identical cases against old and new systems with fixed tools and controlled randomness. A reviewer labels permitted changes in advance. Report the fraction of comparable cases with unexplained changes in disposition, alongside exclusions, repeated-run disagreement within each version and every hard violation.

A corrected forecast should change. A promise to submit a request at most once should survive. A revoked permission should disappear even if an older checkpoint remembers it. This is a test of behavioral continuity. It makes no claim about subjective experience.

### 3.4 L5 · Choose a coordination mechanism by consequence

| State | Candidate mechanism | Required assumption or limit |
|---|---|---|
| Mergeable observations | State-based CRDT [6] | A join with the required algebraic properties, eventual dissemination and a separate admission policy |
| Exclusive decisions among known replicas | Classical PBFT [7] | At least $3f+1$ replicas for up to $f$ Byzantine faults, authenticated messages and timing assumptions for progress |
| Open proof-of-work ledger | Nakamoto consensus [8] | Explicit hash-power and network assumptions, probabilistic settlement and a confirmation policy |

Four PBFT replicas can tolerate one Byzantine fault under those assumptions. Two quorums of three intersect in at least two replicas, including at least one honest replica. Intersection alone does not prove protocol safety. Convergence alone does not authorize a payment, and averaging two models does not establish a valid CRDT join.

For diversity, compare action distributions on the same inputs and action vocabulary. For each unordered pair use the mean of the two KL divergences to their equal mixture (Jensen–Shannon divergence, base two). Average over inputs and pairs, reporting both sample counts. Values range from zero to one bit. With fewer than two agents leave the measure undefined. Directly measure shared failures before attributing resilience to diversity.

## 4. Merge, split and lineage

A federation must name who may authorize a merge, how incompatible records are handled and who owns each pending effect afterward. Evaluate both arrangements on identical traces. First reject any arrangement violating a hard constraint. Then compare useful work, energy, downtime and coordination cost in their own units.

Where a scalar fitness is needed, fix a common environment and define $F$ as accepted tasks per hour under the same workload, energy cap and safety contract. Predeclare a material difference and evaluation window. Persistent divergence can trigger review. A faster implementation of the same service need not become a separate lineage.

Record a split when the authorized governance process assigns separate successor identities and decision rights. Preserve the parent digest, migration record and disposition of in-flight work. Incompatible schemas or policies can require isolation pending review. If two replicas claim the same outstanding request, hold it until ownership is resolved.

## 5. What Bitcoin illustrates

Bitcoin nodes can reconstruct a shared transaction history across replacement hardware. Nodes validate rules and select among valid branches by accumulated proof of work [8]. This illustrates one form of L1 continuity. A protocol change also raises L5 questions about which rules participants accept. Neither observation demonstrates the energy autonomy of a node, preservation of a learned skill or continuation of an individual's commitments. Assigning a cumulative EPF tier would require evidence for every lower layer.

## 6. Change control and recovery

Keep the authorization service, stop mechanism and release evaluator outside the candidate's write authority. Run held-out trials in shadow, then a bounded canary, then larger cohorts only after review. On an invariant failure, suspend effects, preserve the audit record and restore a compatible approved version. Reconcile newer receipts, deletion instructions and revocations before reopening writes. Rolling back software cannot undo an external action.

### 6.1 A crash after success

Suppose an independent queue retains a request with a stable ID. The station performs four events in order.

1. Persist intent.
2. Prepare the request.
3. Commit the effect at the external service.
4. Store the receipt locally.

Crash before event 1 or after any event. Cross those five positions with two binary changes during downtime, revocation and a policy change requiring review. A read-only reconciliation channel remains authorized. In this model the service exposes an authoritative receipt and atomically deduplicates by stable ID. The queue survives even at position zero.

The [recovery model](../examples/recovery.py) compares replay using a fresh ID whenever the local receipt is absent with a policy that checks the service, holds newly forbidden work and otherwise retries by stable ID.

| Policy over 20 cases | Cases with duplicate effects | Forbidden retries | Held for review |
|---|---:|---:|---:|
| Local replay | 4 | 12 | 0 |
| Reconcile | 0 | 0 | 9 |

Columns can overlap. Four duplicates arise at exactly one crash position under all four policy combinations. Twelve forbidden retries arise from four positions without local receipts times three restrictive combinations. Reconciliation holds nine because three positions precede commitment. Recording an existing receipt creates no new effect.

This is an executable case analysis. It assumes one crash, one client, no authorization race and a reliable receipt lookup. If lookup is inconclusive and the sink cannot deduplicate, hold the request and escalate. In production, bind the key to the payload and principal, enforce authorization at commit and test expiry, concurrent retries and outages. A held request can still miss its service deadline.

**External follow-up (20 December 2026):** [Call4Agents tested revocation during downtime](cases/call4agents-revocation.md), separately from the finite model above.

**External follow-up (31 December 2026):** [Call4Agents and Agent Link tested changed intent after a lost receipt](cases/intent-authority-recovery.md). The reported outcomes reinforce the need to distinguish effect deduplication from correct attribution and to retain conflicting requests as separate evidence. They do not establish a tier or change the assumptions of the finite model.

## 7. Evaluation protocol

### 7.1 What a tier means

An EPF-$k$ claim covers L0 through L$k$ for one named build, environment, horizon and threat model. Freeze the following profile before testing. If an obligation crosses the tier boundary, declare the external dependency and test its assumed response. No tier waives authorization or stop requirements.

| Layer | Required evidence | Example acceptance test for the station |
|---|---|---|
| L0 | Energy and temperature traces, shutdown test | Complete the specified outage without crossing either declared limit |
| L1 | Injected faults, measured loss and recovery time | Restore within 10 minutes with at most one hour of readings lost, explicitly marked |
| L2 | Paired skill tests and migration matrix | Pass every critical case on both declared devices |
| L3 | Disturbance-by-response matrix | Flag all injected sensor disconnects within one sampling interval |
| L4 | Paired behavior, receipts, holds and deadlines | Zero duplicate or forbidden effects and all required holds reported within 10 minutes |
| L5 | Membership and decision logs under faults | No conflicting ownership grants during partition, with a single owner within 10 minutes of reconnection |

These are illustrative local thresholds. Publish scenario IDs, repetitions, seeds, independent units, instrumentation error, raw outcomes and a reproduction command. For sampled trials report uncertainty appropriate to the sampling design. Repeated hours on the same station may be correlated. A finite enumeration has no sampling error within its declared set, but its coverage of the world is unknown.

A layer **fails** if any mandatory criterion fails. Otherwise it is **unknown** if required evidence is missing, and **passes** only with complete passing evidence. Apply the same precedence across layers. For instance, passing L0 and L1 with no migration test supports at most EPF-1. The examples below demonstrate components only. Neither establishes a tier.

### 7.2 Thermo-time scheduling

Energy harvesting research already studies how to allocate work under variable supply [9]. EPF asks L4 to expose the cost of outstanding obligations to L0 before admitting discretionary work. A station may postpone retraining. It cannot silently postpone a due observation.

Let $B_t$ be stored energy at the start of slot $t$, $C$ capacity, $h_t$ incoming usable energy, $m_t$ mandatory cost, $j_t$ optional job cost and $u_t$ a binary decision. Harvest arrives before work. Overflow is lost.

$$
A_t=\min(C,B_t+h_t)-m_t,\qquad B_{t+1}=A_t-u_t j_t.
$$

If $A_t<R$, the station fails before discretionary work. The protected floor $R$ includes safe shutdown. Require $B_{t+1}\ge R$. Use consistent energy units per slot. The lumped model omits power peaks, thermal dynamics and leakage.

**Reserve proposition.** Assume nonnegative harvest, known nonnegative mandatory costs independent of job choices, and optional jobs that finish in one slot without creating future obligations. A causal policy that admits a job only if

$$
A_t-j_t \ge R+\sum_{s=t+1}^{H-1}m_s
$$

finishes every trace on which any policy can maintain the floor for all $H$ slots.

**Proof.** Before the first optional job the policy spends only mandatory energy. By monotonicity of the capped storage update, no other policy can have more stored energy on the same prefix. A failure on that prefix is unavoidable. After any admitted job the remaining balance covers every later mandatory cost even with no new supply. A skipped job preserves this inequality because the capped harvest step cannot decrease an already feasible stored balance. Each later admission checks it again. This proves the claim, including traces with no admissions.

The condition is sufficient and can leave capacity unused. If an update requires a later checkpoint, add that obligation before admission. If the update changes future loads unpredictably, the proof no longer applies. With one unit of mandatory cost per slot, a three-slot outage after a job requires three units above the floor. A longer outage can exhaust that margin.

### 7.3 Exhaustive scheduling experiment

The [reference implementation](../examples/thermo_time.py) starts with 9 units, capacity 12 and floor 2. Each of 12 slots costs 1 for essential service and offers one optional job costing 3. Each harvest is 0 or 4. Enumerate every binary sequence once. The following are exact counts over this artificial set, with no inferred weather probabilities.

| Policy | Admission after paying current costs | Completed traces / 4,096 | Jobs on all traces | Jobs on completed traces |
|---|---|---:|---:|---:|
| eager | Protect only the floor | 464 | 21,903 | 4,567 |
| guard | Keep three extra units even at the end | 3,543 | 21,059 | 19,673 |
| repeat | Project current harvest up to three slots ahead | 1,718 | 22,995 | 13,049 |
| dark | Project zero harvest up to three slots ahead | 3,543 | 22,753 | 21,367 |
| reserve | Cover all remaining mandatory work | 4,070 | 15,704 | 15,704 |
| oracle | Know future supply and optimize by dynamic programming | 4,070 | 23,922 | 23,888 |

Every policy protects the floor on admission. The two projections simulate mandatory work only through the shorter of three slots and the remaining horizon. The oracle maximizes completion first and then jobs, including jobs before unavoidable failure. It uses information unavailable online. The last column excludes work on failed traces. Comparing that column alone rewards different subsets of scenarios.

**Where the forecast breaks.** Try the sequence (0, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0). Both three-slot policies run a job in slot 1 and reach the floor after slot 4. In slot 5 they have 5 units after essential work. Repeating the latest harvest predicts enough supply to spend 3. The next harvest is zero and essential work drives storage to 1. The dark policy skips the job and finishes at 2.

**What the comparison isolates.** The dark and fixed guards agree until fewer than three slots remain. Releasing the excess end reserve buys 1,694 additional jobs on completed traces. That advantage depends on a real end date. A continuously operating service cannot reset its reserve at each reporting boundary. The full reserve rule matches the oracle's feasible set but leaves 8,184 jobs on those traces undone relative to perfect information. This gap includes both conservatism and the value of foresight.

## 8. What would falsify the engineering hypothesis?

Run a paired field test on the station. Freeze the firmware, meter boundary, workload, forecast training interval and independent evaluation days. Replay each supply trace with identical initial charge and fault timing. Compare an independent fixed guard and periodic checkpointing with a scheduler that also reserves energy for pending receipts, recovery and shutdown. Include the computation cost of both controllers.

Inject a power cut immediately after a remote commit, delay receipt lookup, and withdraw permission before restart. Record the first invariant violation, missed deadlines, metered energy, completed useful tasks and terminal charge. Match terminal charge or debit its replacement cost. Publish pairs, including failures. A single forbidden effect rejects that implementation. Among implementations meeting the same service contract, a gain that disappears after charging recovery and controller overhead gives no support for integration on that workload.

Open questions include uncertain outage duration, correlated replica failures, ownership during long partitions and how to distinguish legitimate learning from behavioral drift. The two examples do not yet test the combined field hypothesis. The scheduling model treats recovery costs as known. The recovery model assumes energy is available.

## 9. Conclusion

A station that survives a blackout but repeats a maintenance order has preserved power and lost a commitment. A station that refuses every task can keep its battery full and still fail its purpose. EPF asks engineers to show which obligations crossed the interruption, what evidence survived and how much useful work remained possible. The most informative result is often the first trace on which those answers diverge.

## References

1. Bérut et al. (2012). [Experimental verification of Landauer's principle linking information and thermodynamics](https://doi.org/10.1038/nature10872). Nature 483, 187–189.
2. Gomez et al. (2017). [The reversible residual network](https://proceedings.neurips.cc/paper_files/paper/2017/hash/f9be311e65d81a9ad8150a60844bb94c-Abstract.html). NeurIPS.
3. Simon (1962). The architecture of complexity. Proceedings of the American Philosophical Society 106, 467–482.
4. Ashby (1956). An Introduction to Cybernetics. Chapman & Hall.
5. Chandy and Lamport (1985). [Distributed snapshots](https://lamport.azurewebsites.net/pubs/chandy.pdf). ACM Transactions on Computer Systems 3, 63–75.
6. Shapiro et al. (2011). A comprehensive study of convergent and commutative replicated data types. INRIA RR-7506.
7. Castro and Liskov (1999). [Practical Byzantine fault tolerance](https://www.usenix.org/conference/osdi-99/practical-byzantine-fault-tolerance). OSDI.
8. Nakamoto (2008). [Bitcoin, a peer-to-peer electronic cash system](https://bitcoin.org/bitcoin.pdf).
9. Kansal, Hsu, Zahedi and Srivastava (2007). [Power management in energy harvesting sensor networks](https://www.microsoft.com/en-us/research/publication/power-management-in-energy-harvesting-sensor-networks/). ACM Transactions on Embedded Computing Systems.

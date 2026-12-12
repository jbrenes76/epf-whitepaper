# The Entropic Persistence Framework

## What would it take for intelligence to persist beyond humanity?

**Juvenal Hernando Brenes Bobea** · Santo Domingo, Dominican Republic  
Working manuscript · 12 December 2026 · [Engineering companion](engineering.md) · [Earlier edition](https://doi.org/10.5281/zenodo.20617348)

### Abstract

Suppose human activity ends tomorrow while the machines we built remain intact. How long could any of them continue to encounter unfamiliar situations, learn from evidence and apply what they learn? Biological evolution produced lineages capable of persisting through material turnover long before human reasoning appeared. We have built artificial systems capable of reasoning while leaving much of the work of keeping them functional to human civilization.

The Entropic Persistence Framework (EPF) asks what must remain possible when the equipment, environment and means of repair all change. It separates the preservation of information from the ability to acquire new competence. We apply six engineering layers to terrestrial, interplanetary and interstellar conditions. Two finite experiments put limits on what persistence claims can mean. In the first, changing a sensor interface defeats a system with intact memory. In the second, every one of 5,475 schedules offers twice as much restoration capacity as total damage. Yet 270 interrupt a required function, and all 270 pass the final inspection. We derive the minimum installed capacity for this model and identify which assumptions must be tested on physical equipment.

## 1. Remove the caretaker

At noon, all human activity ceases. Nothing else is damaged at that instant. The Sun still shines. Reservoirs hold water. Computers execute their next instructions. A machine asked to solve a difficult problem at 12:01 may answer as well as it did at 11:59.

**What was happening at 11:59 that made this answer possible, and how much of it will ever happen again?**

An operator would have investigated a discrepancy between two instruments. A technician would have replaced a bearing. A factory would have made a replacement part. Someone would have checked the standard against which the instrument was calibrated. Most of that work was invisible from the computer's point of view. Its disappearance changes the future before it changes a single bit in memory.

The thought experiment removes continuing human labor, decisions, resupply and correction. It leaves the initial inheritance in place. Infrastructure may continue working for as long as the model can justify. A power grid, remote database or time signal cannot quietly become a perpetual input. A machine may draw on natural flows of energy and matter. Those flows have to be specified too.

EPF asks whether a causally connected succession of physical systems could retain the capacity to learn and reason under these conditions. The individual machine may disappear. The form of computation may change. Neither sentience nor a human-like desire to live enters the test.

Survival of a particular machine is one way to preserve intelligence. A succession of machines could also carry it forward. In the second case the evidence must connect them. What did the successor inherit, what did that inheritance let it do, and what can it learn when its predecessor was wrong? An unrelated machine independently solving the same problem would show that intelligence arose again. Continuity requires evidence of transfer.

## 2. The reversal

A living cell maintains chemical differences across a membrane. The machinery that maintains those differences also depends on them. Living systems sustain local organization through exchanges of energy and matter with their environment [1]. Across generations, lineages continue even as individual organisms die. Most lineages have no foresight about their future.

Biology offers an existence example of sustained renewal on a planet receiving energy from outside. It offers no guarantee against extinction. Its most useful lesson for EPF is the order in which the achievements appeared. **The capacity to persist through replacement preceded the capacity to understand why replacement was necessary.**

In contemporary AI, a model can explain the degradation of a component on which its own execution depends. The work of measuring that degradation, obtaining a replacement and verifying the result may reside entirely outside the system being evaluated. Intelligence can therefore be impressive at the scale of a conversation and fragile at the scale of a maintenance cycle.

### 2.1 What entropy contributes to the question

For an open system, write the entropy balance over an interval as

$$
\Delta S_{\mathrm{system}}=S_{\mathrm{in}}-S_{\mathrm{out}}+S_{\mathrm{generated}},
\qquad S_{\mathrm{generated}}\ge 0 .
$$

All terms are in joules per kelvin. The transfer terms include heat and matter crossing the chosen boundary. A steady internal entropy is compatible with positive entropy production. Such a balance alone tells us little about whether the system can solve a new problem. A crystal can be highly ordered. A running computer can dissipate energy while producing nonsense.

EPF uses the second law to constrain the physical account. It uses observed performance to assess intelligence. It describes a solar particle event, a failed joint and a mistaken inference through their respective mechanisms. Adding their effects into a single "entropy score" would erase the distinctions an engineer needs.

The practical question is which combinations of usable energy, heat rejection, material supply and disturbance allow learning to continue. A site may have abundant sunlight yet be unable to reject the heat of computation. Another may be cool enough but lack a working instrument. The region of feasible operation has several dimensions. No single value of entropy defines it.

## 3. What must persist?

Imagine three outcomes a century after the last human intervention.

1. An archive still contains a bit-perfect model. No available machine can execute it.
2. A machine can run the model and reproduce its former answers. Its sensors have changed, and it cannot discover what their readings now mean.
3. A successor uses observations to infer the changed relationship, predicts outcomes it has never seen and corrects errors when the evidence warrants it.

The first preserves information. The second preserves some competence. The third supplies evidence of **continued adaptation**. All three may contain the same original model.

We use a deliberately limited operational criterion inspired by work on skill acquisition [2]. Within a declared range of unfamiliar tasks, can the system use bounded experience to improve performance on unseen cases while retaining the ability to solve other important problems? This criterion permits experiments. It does not settle what intelligence is in every possible substrate.

### 3.1 A test for renewed adaptation

At each evaluation epoch, compare three runs starting from equivalent state.

| Run | Evidence available | Question |
|---|---|---|
| Inherited | No new task-specific evidence | What can prior competence already do? |
| Adapted | A fixed budget of relevant observations | What can the system learn now? |
| Control | Equally costly observations with the relevant association removed | Is the gain attributable to the evidence? |

Keep evaluation targets hidden from the system. Record prior training, sample budget, elapsed time, energy and failures. Separate already mastered tasks from genuinely unfamiliar ones to avoid penalizing a perfect prior score. For each unfamiliar task family report the held-out score after adaptation and the gain over both comparisons. A large gain from a very poor baseline can still leave an unusable system.

Repeat on new instances after physical replacement, interruption and environmental change. Use multiple families such as sensor interpretation, prediction under changed dynamics and transfer of a learned rule to a different device. A result on one family supports a claim about that family alone. A surviving test suite can itself become a source of false confidence if the environment changes while the answers remain fixed.

The evaluator can be external to a laboratory experiment. It must not supply the missing intelligence through hints, fault diagnoses or repairs. Every signal available to the system during the trial must have a physical source within the stated scenario.

## 4. The six layers under the disappearance assumption

The [engineering companion](engineering.md) gives mechanisms and acceptance tests for the original six layers. Here each layer faces the same counterfactual. What indispensable work stops when people disappear?

| Layer | What civilization may have supplied | Evidence needed after withdrawal |
|---|---|---|
| L0 · Physical substrate | Power conditioning, heat rejection, consumables, replacement parts | Measured flows, wear, accessible stocks and demonstrated replacement capability |
| L1 · Integrity | Recovery tools, compatible readers, clocks and trusted records | Restoration from damaged media into a working, interpretable state |
| L2 · Learning | Training examples, evaluation, debugging and model migration | Acquisition of an unfamiliar rule after a change in computing substrate |
| L3 · Embodiment | Instrument calibration and physical ground truth | Predictions verified against an independent physical observation |
| L4 · Memory and agency | Prioritization, interpretation of anomalies and long-term context | Revision of a mistaken assumption while retaining unrelated competence |
| L5 · Federation and succession | Coordination among specialists and transfer of accumulated practice | A successor can use inherited knowledge and correct a predecessor's error |

L5 need not imply a population of machines. A succession of implementations on one site is enough to expose the problem of transfer. Preserving a personality, a particular set of weights or an exact historical record is optional unless the study specifically concerns individual identity.

### 4.1 Follow the maintenance chain until it closes or breaks

For each indispensable function, ask what restores it when it fails. Apply the same question to the means of restoration. This adapts the engineering problem of material and parts closure [3] to measurement and learning as well as machinery.

Consider a station with replacement sensors, an alignment fixture and a reference lamp. Suppose the lamp's output drifts. Its readings now disagree with the sensor. The station has a spare sensor, but both sensors were calibrated against the same lamp. What observation could distinguish a change in the world from a change in the reference?

A ledger of parts can miss this dependence entirely. A ledger of measurements can miss the fact that the lamp will wear out. Both belong in the assessment.

Classify each dependency as an initial stock, an environmental flow, a demonstrated renewable capability or an unresolved external service. For a consumable with usable stock $Q$, required draw of at least $c$ per unit time and replenishment of at most $r<c$, the duration of that mode is bounded by

$$
H_{\mathrm{stock}}\le \frac{Q}{c-r}.
$$

For example, 120 units consumed at no less than five per year and restored at no more than two per year permit at most 40 years of that operating mode. If another mode can replace it, demonstrate the transition and include its cost. If replenishment matches consumption on average, timing, wear and common failures still matter.

### 4.2 The first replacement is a weak test

A machine may replace a failed device using a tool built by humans. The stronger trial asks whether the next replacement remains possible after the tool itself has degraded. Test at least one instance in which the means of restoring a function must first be restored. Record all inherited spares consumed in the process.

A successful second cycle supplies evidence about another dependency. It cannot establish unlimited renewal. A factory with abundant feedstock may still depend on one irreplaceable gauge.

### 4.3 One framework, three environments

A machine leaving Earth could leave its atmosphere behind and still depend on a factory here. To decide where an intelligence could persist, inventory the services its surroundings actually supply. Changing the hardware can change that inventory. Credit a new implementation only after it runs, acquires a fresh skill and passes the retention tests in §3. A proposed future substrate earns no capacity in a present-day assessment.

Call a region an **oasis** for a particular system if its accessible resources and physical conditions allow that system to meet a specified persistence test over a stated horizon. The claim belongs to the system and environment together. Its evidence must cover the cost of reaching the resources, using them and rejecting waste heat. A region can qualify for a short visit while failing a longer test. An unmeasured dependency leaves the result open.

| Layer | Terrestrial test | Interplanetary test | Interstellar test |
|---|---|---|---|
| L0 · Physical | Meter an outage and the following recharge | Vary solar input and heat rejection along an orbit | Replay a declining power budget over a long cruise |
| L1 · Integrity | Restore a damaged local record | Inject correlated memory errors | Test whether a dormant archive still has a working reader |
| L2 · Learning | Relearn a changed sensor mapping | Test transfer on unfamiliar surface observations | Check fresh inference after a long observation gap |
| L3 · Embodiment | Compare instruments with a laboratory standard | Separate sensor drift from changing illumination | Identify which measurements lack an independent reference |
| L4 · Memory | Recover unfinished work after a restart | Reconcile observations across communication delays | Score retained knowledge and errors after dormancy |
| L5 · Succession | Test a replacement machine against its predecessor | Check conflicting records after contact resumes | Verify which parts of an old record a successor can interpret |

These are test conditions for the same six layers. Earth laboratories can reproduce selected conditions in the other columns. Each result must identify what was measured, emulated or assumed.

### 4.4 What space missions establish

Consider an asteroid belt. At Ceres' mean distance of 2.8 astronomical units, a directly sunlit surface facing the Sun receives about 13% of the irradiance at Earth's orbital distance, by inverse-square scaling [8]. That fraction says nothing about the fraction converted into useful work. A proposed site must also account for access to the material it claims as a resource.

NASA's OSIRIS-REx delivered 121.6 grams of asteroid material from Bennu to Earth [9]. It demonstrated collection and return. Producing a replacement component locally, verifying its performance and repeating that work when the tools wear out would require separate demonstrations.

Voyager 1 entered interstellar space in 2012. As electrical output declined, the mission team selected instruments to switch off [10, 11]. The spacecraft's operating life and the duration of each scientific capability therefore have different answers. That distinction motivates measuring each required function separately. Neither mission establishes independent renewal of an artificial intelligence.

## 5. Experiment — intact memory, changed world

Eight physical sources connect to eight input ports. A replacement interface preserves all eight signals but permutes the wiring. The program, memory and former mapping remain intact. Can the system identify which two physical sources are active when it sees a pair of ports?

The experiment isolates one failure of interpretation. There is no neural network and no claim of general intelligence. The learner knows a permutation occurred and has a procedure for inferring it. The unknown is which permutation.

### 5.1 Equal budgets, different evidence

Label the sources 0 through 7 in binary. Each calibration observation activates four sources and records the four ports that respond. The first three observations select the sources with a 1 in each successive bit position. The fourth either repeats the first observation or selects sources whose three-bit labels have odd parity.

For example, source 5 has label 101. It responds to the first and third observations. Its parity is even, so it remains off in the fourth parity observation. The sequence of responses identifies the source without using the port number as a label.

The learner matches the observed signature of each port to the known signatures of the sources. It abstains if the assignment is ambiguous. An inherited decoder keeps the original identity mapping. Every trial tests all 28 unordered pairs, none of which occurred as calibration inputs. Passing requires all 28 correct. A wrong answer and an abstention both fail, and abstentions are recorded separately.

For the control, take the same number of measurements on an independently wired fixture. Hold the evaluation wiring fixed and enumerate all calibration wirings. For any fixed target there is exactly one matching wiring when the design is identifiable. Relabeling the ports leaves the total unchanged. This controls for observation count, not measured energy.

### 5.2 Exact results

Enumerate all $8!=40{,}320$ wirings and every choice of zero, one or two missing observations. Missing positions are known. Each table entry counts complete passes. The frozen decoder sees the same wirings for both designs.

| Missing observations | Trials per design | Frozen decoder | Repeat design | Parity design |
|---:|---:|---:|---:|---:|
| 0 | 40,320 | 1 | 40,320 | 40,320 |
| 1 | 161,280 | 4 | 80,640 | 161,280 |
| 2 | 241,920 | 6 | 0 | 0 |

[Run the enumeration](../examples/transfer.py) · [Inspect counts and abstentions](../examples/transfer.csv) · [Check the assumptions](../examples/test_transfer.py)

The unrelated fixture yields one complete pass per identifiable loss pattern. With one missing observation that gives 2 passes in 161,280 trials for the repeat design and 4 in 161,280 for parity. With no missing observations both controls pass once in 40,320 trials. With two missing both abstain throughout.

**Why the counts follow.** The frozen decoder passes only on the original wiring. For the repeat design, losing either copy of the first bit is harmless. Losing either other bit leaves pairs indistinguishable. With parity, any three observations determine the fourth. With two observations left there are at most four distinct binary signatures for eight sources. No decoder can uniquely recover an arbitrary wiring from that evidence alone.

This is a familiar erasure-code property. Its value here is the separation it makes visible. Stored knowledge, number of observations and number of activated sources are identical across the two designs. The evidence available for relearning differs. Equal measurement counts do not imply equal energy use.

### 5.3 When good calibration certifies the wrong answer

In a separate test, the reference fixture interchanges sources 0 and 1 during calibration only. Every parity check is consistent. The learner accepts a unique mapping and fails the independent pair test. Without an independent reference, a fixture swap and a wiring swap can produce identical observations.

This counterexample is important for EPF. **A system can retain the ability to learn and lose the ability to tell when it has learned the wrong thing.** The experiment covers exact inference in one known family. The three comparisons use a single task family. Novel physical laws, cumulative aging and a measured energy budget remain outside the experiment.

### 5.4 How few observations are enough?

Fix the same eight sources. Choose all binary calibration rows in advance. Require exact identification for every wiring after any $e$ known row erasures, with a reliable fixture and no other errors. Let complexity here mean the number of observations. Two signatures must differ in at least $e+1$ positions. Otherwise erasing their differences would make the sources interchangeable [12].

| Erasures tolerated | Minimum rows | A design meeting the minimum |
|---:|---:|---|
| 0 | 3 | The three label bits |
| 1 | 4 | The three bits and their joint parity |
| 2 | 6 | The three bits and the three pairwise parities |

**Why five rows cannot tolerate two erasures.** Three bits are needed to name eight sources, so the first two minima follow from counting the surviving bits and the designs above. For two erasures, signatures need distance at least three. Around each five-bit signature, collect the signature and the five strings differing in one position. These sets must be disjoint. Eight sets would occupy 48 strings in a space of 32. This is the Hamming bound [12].

Six rows suffice. If two labels differ in just one bit, two pairwise parities change too. If two bits differ, two pairwise parities also change. If all three differ, the original bits already supply distance three. The [additional checks](../examples/test_persistence.py) verify all 28 erasure masks across the three designs on a nonidentity wiring. Changing the wiring only permutes the signatures.

Here a minimum is provable because we fixed the task, the faults and the quantity being minimized. Allowing the reference fixture to drift as in §5.3 changes the problem. Extra rows of the same kind cannot resolve that ambiguity.

## 6. Persistence over time

A working machine, a sleeping machine and a permanently inert archive require different descriptions. Declare a maximum permitted interval $G$ between demonstrations of adaptive capacity, a horizon $H$ and an environment. Count dormancy only if the system resumes within the bound using the stated resources. An experiment that ends during dormancy without establishing recovery leaves that recovery unverified.

At each checkpoint require a functional physical path to computation, retained baseline skills and the declared standard of adaptation on fresh tasks. Report the longest observed interruption, the number of completed adaptation episodes, the resource balance and the first failed criterion. Include initial and terminal checkpoints. Passing sampled tests provides no guarantee about unobserved intervals.

### 6.1 Persistence Ratio and Functional Survival Margin

A crew can repair two failed units per day. When only one fails, observing one repair tells us little about the crew's remaining capacity. Conversely, the unused opportunity to repair a unit yesterday cannot fix a failure today. Both facts matter when interpreting a rate.

Define one function, its unit and the observation window $W$. Let $d_t$ count newly lost units of that function in interval $t$, and $c_t$ count units that could be restored under the resources and conditions then available. Estimate capacity with a timed recovery test under load. A shared power loss may reduce both the working equipment and its means of restoration. Count a unit as restored only after its function is verified.

$$
\mathcal{P}_W=\frac{\sum_{t\in W} c_t}{\sum_{t\in W} d_t}
\qquad
\mathcal{M}(t)=F(t)-F_{\min}
$$

The **Persistence Ratio** compares available restoration capacity with degradation over the same window. Use totals, integrating rates over elapsed time where necessary. A value above one means aggregate capacity exceeded losses. If no loss occurred, report the ratio as undefined and give the capacity separately. Missing capacity evidence leaves the ratio unknown. Capacity must be jointly feasible across the window. A single spare cannot be counted as a new opportunity every day.

The **Functional Survival Margin** is available performance $F(t)$ above a prespecified minimum $F_{\min}$. A negative margin identifies an interruption. Report its depth, duration and time to verified recovery. This distinction follows the engineering practice of separating the impact of a disturbance from the time taken to recover [13]. A recovered interruption still fails a continuous-service contract. A contract permitting a gap must specify how long it may last and what must be demonstrated on return.

Evaluate every indispensable function in its own units. For computing capacity, count interchangeable units only if they pass the same benchmark. For learning, a margin could be a held-out score minus its task threshold, accompanied by the evidence and retention tests in §3. Extra processors cannot offset a failed calibration standard. Where damage and restoration cannot be measured additively, report the performance history and leave the ratio unassigned.

### 6.2 An interruption hidden by the average

Ten units are installed, eight initially work, and five must be available throughout. Failures occur at the start of each day. At day's end an independent service can restore up to two units. The table shows working units **after each shock and before repair**.

| Timing of four failures | Day 1 | Day 2 | Day 3 | Day 4 | Final working | Lowest margin |
|---|---:|---:|---:|---:|---:|---:|
| One each day | 7 | 8 | 9 | 9 | 10 | +2 |
| All on day one | 4 | 6 | 8 | 10 | 10 | −1 |

Both runs have $\mathcal{P}_W=8/4=2$. Both complete six repairs, including the two units already down. Both finish with all ten working. Only the first maintains continuous service. The second falls below the floor for one day.

Now distribute **eight failures across eight days**, with at most four per day. Keep the same initial state and repair service. Count each ordered vector of daily failure counts once. There are 5,475 vectors. All have the same ratio of two. Exactly **270 interrupt service**, and all 270 reach the floor or higher by the last inspection. A terminal check misses every interruption. These are counts of possible timings. Estimating a failure probability would require a distribution over them.

[Reference model](../examples/persistence.py) · [All 16 cases](../examples/persistence.csv) · [Independent checks](../examples/test_persistence.py)

### 6.3 Minimum viable complexity

Choose a family of designs, an environment, a workload, a horizon and a disturbance set. Define **minimum viable complexity** as the smallest declared cost among designs satisfying every required test in that scope. The cost might be installed units, observations as in §5.4, or distinct parts requiring replacement. If mass, energy and part count compete, report the tradeoffs. A search over prototypes establishes the best tested value. Proving a minimum also requires ruling out every smaller design in the declared family.

For the example, minimize installed units $N$ at fixed repair capacity. Let $B_0$ be the initial number down. With losses first and repair last, the backlog follows a discrete queue [14].

$$
Q_t=B_{t-1}+d_t,\qquad B_t=\max(0,Q_t-c_t).
$$

Here $Q_t$ counts units down just before repair. The lowest working count is $N-\max_t Q_t$. Under the continuous-service requirement, the exact minimum for a family of traces is the functional floor plus the largest pre-repair backlog across all traces.

**Closed form for a bounded burst.** Over $H$ days let $D$ failures occur, at most $b$ per day, with $0\le D\le Hb$ and constant capacity $c$. All counts are integers. Repairs can be repeated, never consume scarce stocks in this model and remain available even during an interruption. Demand is fixed independently of installed size.

$$
N_{\min}=F_{\min}+B_0+
\max_{1\le k\le H}\left[\min(D,kb)-(k-1)c\right].
$$

**Proof.** Consider the peak just before a repair, starting at day one or just after the last cleared backlog. A span of $k$ days contains at most $\min(D,kb)$ failures. Each of the first $k-1$ repair windows in the span used its full capacity, since otherwise the backlog would have cleared. The starting backlog is at most $B_0$. This gives the upper bound. For equality, put failures as early as the daily limit permits. Its first $k$ days attain the failure bound for every $k$, and repairs before the check cannot exceed $(k-1)c$. Taking the maximizing $k$ proves necessity as well as sufficiency.

| Daily repair capacity | Ratio over eight days | Interruptions at 10 units | Minimum installed for zero interruptions |
|---:|---:|---:|---:|
| 1 | 1 | 1,005 | 14 |
| 2 | 2 | 270 | 13 |
| 3 | 3 | 216 | 12 |
| 4 | 4 | 210 | 11 |

For $c=2$, two consecutive four-unit shocks can leave eight units down before the second repair. Five must still work, so 13 are required. Even arbitrarily fast end-of-day repair cannot save a ten-unit design from a four-unit shock on the first morning. With a daily limit of two failures instead of four, the same two repairs per day require only nine installed units.

This is a sizing result for interchangeable capacity. It assumes a functioning repair service and a fixed failure budget. Larger installations may have more failures, and one event may disable the repair service. Test these separately before applying the result to a real device. Proving a minimum for an entire intelligence remains open.

### 6.4 Why lasting longer differs from lasting indefinitely

Let $q_i$ be the conditional probability of first irreversible loss during interval $i$, given persistence through all earlier intervals. For a fixed system and scenario distribution, the chain rule gives

$$
\Pr(T>n)=\prod_{i=1}^{n}(1-q_i),
$$

where $T$ is the interval of first loss and the system starts functional. This expression requires no independence assumption. The conditionals must already account for accumulated damage, changing environments and shared failures.

If every interval carries at least a fixed positive conditional risk $\epsilon$, survival through $n$ intervals is at most $(1-\epsilon)^n$, which tends to zero. Even improving reliability can be insufficient. Compare two purely mathematical sequences for $i=1,2,\ldots$

| Conditional risk | Probability of surviving $n$ intervals | Limit |
|---|---:|---:|
| $1/(i+1)$ | $1/(n+1)$ | 0 |
| $1/(i+1)^2$ | $(n+2)/(2(n+1))$ | 1/2 |

Both rows follow by canceling successive factors in the product. Both risks approach zero. Only the second leaves positive probability of unbounded survival under its assumptions. Neither is an estimate of cosmic risk. A positive probability is still far from certainty.

A different logical gap matters just as much. For every finite duration one might build a different machine with a larger stock of spares. That would establish no single lineage capable of traversing every duration from one finite inheritance. EPF requires stating which claim is being tested.

### 6.5 Name the physical disturbance

| Environment | Mechanism to examine | What to measure |
|---|---|---|
| Solar energetic particles | Transient upsets and accumulated radiation damage [4] | Exposure, correlated faults, permanent losses and verified recovery |
| Variable magnetic environment | Changing magnetic flux through conductors or bias in field-sensitive instruments | Induced disturbances and error against an independent reference |
| A gravitational well | Energy needed to reach a resource or move between orbits | Accessible resources after transport costs and delay |
| Loss of a cold sink | Declining ability to reject waste heat | Sustainable computation rate and thermal shutdown time |
| Long isolation | Common drift in local instruments and standards | Which competing explanations remain distinguishable |

These are candidate tests, not interchangeable measures of disorder. A gravitational well can also supply useful energy. A static magnetic field need not damage a device. The coupling between environment and machine determines the threat.

### 6.6 The cosmological boundary

Dyson examined whether progressively slower activity could allow unlimited subjective time in a cooling universe [5]. Later analyses found limits under particular assumptions about accelerating expansion, accessible resources and cosmological horizons [6, 7]. The answer depends on the physical model.

Report elapsed time and useful cognitive activity separately. A device that performs its last inference and remains cold forever has accumulated unlimited elapsed time without continuing intelligence. A theory allowing ever longer intervals between successful inferences asks a different question from a service with fixed $G$. In that case require an unbounded number of successful episodes, each occurring at a finite time, and account for preservation between them.

A claim about persistence beyond the end of spacetime would additionally require a physical account of succession across that boundary. EPF has no such account. The question remains open where the underlying physics is unspecified.

## 7. The next experiment on present hardware

Run a bounded laboratory study using a physical sensing station. Start two copies from matched initial conditions. Freeze the permitted inputs and record all dependencies before the trial. Remove human maintenance from the experiment while retaining external observation and an independent stop mechanism. An operator intervention ends the unaided run and is recorded as such.

1. **Establish the baseline.** Measure familiar performance, adaptation to an unfamiliar mapping, energy per trial and the available reference instruments.
2. **Change the substrate.** Replace an interface according to a predetermined disturbance schedule. Require correct predictions on fresh physical inputs. Record who or what performs every replacement. A researcher imposing a fault may not also repair it.
3. **Degrade the reference.** Introduce a calibration discrepancy. Include cases that are genuinely unidentifiable. Score appropriate uncertainty separately from successful recovery.
4. **Repeat after turnover.** Make the original calibration fixture unavailable. Measure which capabilities can be restored using the declared inventory. Count the loss of a required human service as a result.
5. **Test a second skill.** Present a new prediction problem outside the wiring family. Check whether adaptation still works and whether earlier skills survived.

Use the three comparisons in §3, matched observation and energy budgets, independent evaluation targets and predeclared thresholds. Report failed trials and unresolved states. Compare against an otherwise identical station provided with ordinary maintenance to estimate the work formerly supplied by people.

### 7.1 What to record

Use two synchronized records. One tracks physical capacity, the other the ability to learn. In a laboratory run, log the working sensor count immediately before the disturbance, after the disturbance and after each verified restoration. Keep the loss time, recovery time, spare consumption and metered energy, including unsuccessful attempts. Measure available restoration capacity separately under the same load and power limits.

On the second record, test new mappings on held-out pairs and repeat a previously mastered task. Report the lowest margin for each requirement and time below threshold. Preserve the evidence when these records disagree. A working sensor count above the floor alongside wrong predictions would expose a gap between hardware repair and restored intelligence.

To test succession, compare a replacement initialized from the predecessor with an identical replacement starting from the original baseline. Allow equal time, energy and observations. A retained gain on a previously learned task is evidence of useful transfer. A fresh task then tests whether adaptation remains possible. If inheritance confers no detectable benefit, report that result alongside the physical link between the two machines.

### 7.2 What would weaken the claim?

The central empirical conjecture is that a system evaluated for the renewal of both its physical components and its means of checking evidence will retain adaptive performance through more replacement cycles than a comparable system selected for uptime and data integrity alone. If the advantage disappears under equal resource budgets, the conjecture loses support in that environment.

## 8. Conclusion

Return to the machine at 12:01. Its answer tells us what humanity left running. The more revealing moment comes later, when an instrument fails, the familiar explanation proves wrong and no one arrives to correct it.

Can the machine still discover something true about a world that has changed? Can a successor do so again after the instruments, methods and assumptions of its predecessor have themselves become unreliable?

A final inspection can show ten working units and miss the day a required function disappeared. A record of uninterrupted power can miss a permanent loss of understanding. EPF therefore asks for both histories, including the gaps. What matters for persistence is how long the ability to learn remains demonstrable, what carries it through change and what it costs to renew.

## References

1. Alberts et al. (2002). [Catalysis and the use of energy by cells](https://www.ncbi.nlm.nih.gov/books/NBK26838/). Molecular Biology of the Cell, 4th ed.
2. Chollet (2019). [On the measure of intelligence](https://arxiv.org/abs/1911.01547). The present protocol borrows the distinction between skill and skill acquisition.
3. Ellery. [Self-replicating machines, material and parts closure](https://www.nasa.gov/sites/default/files/atoms/files/space_portal_alex_ellery.pdf). Presentation hosted by NASA, slide 5.
4. NASA Ames. [Engineering design standard ARC 8070.1](https://www.nasa.gov/wp-content/uploads/2017/03/std8070.1.pdf), §3.3.10.1.
5. Dyson (1979). [Time without end](https://doi.org/10.1103/RevModPhys.51.447). Reviews of Modern Physics 51, 447.
6. Freese and Kinney (2002). [The ultimate fate of life in an accelerating universe](https://arxiv.org/abs/astro-ph/0205279).
7. Krauss and Starkman (2004). [Universal limits on computation](https://arxiv.org/abs/astro-ph/0404510).
8. NASA. [Ceres facts](https://science.nasa.gov/dwarf-planets/ceres/facts/). Mean orbital distance. The irradiance fraction is calculated here.
9. NASA. [OSIRIS-REx frequently asked questions](https://science.nasa.gov/mission/osiris-rex/osiris-rex-faq/). Returned sample mass.
10. Jet Propulsion Laboratory. [Voyager 1](https://www.jpl.nasa.gov/missions/voyager-1/). Entry into interstellar space.
11. NASA. [Voyager frequently asked questions](https://science.nasa.gov/mission/voyager/frequently-asked-questions/). Declining electrical power and instrument priorities.
12. Hall. [Notes on coding theory](https://math.msu.edu/~jhall/classes/codenotes/topstuff.pdf). Minimum distance, erasures and the sphere-packing bound.
13. Bruneau et al. (2003). [A framework to quantitatively assess and enhance the seismic resilience of communities](https://doi.org/10.1193/1.1623497). Earthquake Spectra 19, 733–752.
14. Lindley (1952). [The theory of queues with a single server](https://doi.org/10.1017/S0305004100027638). Mathematical Proceedings of the Cambridge Philosophical Society 48, 277–289.

**Attribution.** The original thought experiment and EPF are by Juvenal Hernando Brenes Bobea. OpenAI ChatGPT assisted with this working revision, mathematical examples, code and tests. The linked DOI identifies the earlier edition. The laboratory study is proposed work.

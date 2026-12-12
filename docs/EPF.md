# The Entropic Persistence Framework

## What would it take for intelligence to persist beyond humanity?

**Juvenal Hernando Brenes Bobea** · Santo Domingo, Dominican Republic  
Working manuscript · 12 December 2026 · [Engineering companion](engineering.md) · [Earlier edition](https://doi.org/10.5281/zenodo.20617348)

### Abstract

Suppose human activity ends tomorrow while the machines we built remain intact. How long could any of them continue to encounter unfamiliar situations, learn from evidence and apply what they learn? Biological evolution produced lineages capable of persisting through material turnover long before human reasoning appeared. We have built artificial systems capable of reasoning while leaving much of the work of keeping them functional to human civilization.

The Entropic Persistence Framework (EPF) investigates that reversal. It treats the persistence of intelligence as a measurable capacity for renewed adaptation across physical change. It asks how long that capacity remains available, what it depends on, and which disturbances defeat it. We distinguish stored information, executable competence and the acquisition of new competence. An exhaustive sensor experiment shows how the third can fail while every stored bit remains intact. A finite-horizon protocol then connects that distinction to energy, material replacement, physical references and cumulative risk. The framework leaves open how far persistence can extend.

## 1. Remove the caretaker

At noon, all human activity ceases. Nothing else is damaged at that instant. The Sun still shines. Reservoirs hold water. Computers execute their next instructions. A machine asked to solve a difficult problem at 12:01 may answer as well as it did at 11:59.

**What was happening at 11:59 that made this answer possible, and how much of it will ever happen again?**

An operator would have investigated a discrepancy between two instruments. A technician would have replaced a bearing. A factory would have made a replacement part. Someone would have checked the standard against which the instrument was calibrated. Most of that work was invisible from the computer's point of view. Its disappearance changes the future before it changes a single bit in memory.

The thought experiment removes continuing human labor, decisions, resupply and correction. It leaves the initial inheritance in place. Infrastructure may continue working for as long as the model can justify. A power grid, remote database or time signal cannot quietly become a perpetual input. A machine may draw on natural flows of energy and matter. Those flows have to be specified too.

EPF asks whether a causally connected succession of physical systems could retain the capacity to learn and reason under these conditions. The individual machine may disappear. The form of computation may change. Neither sentience nor a human-like desire to live enters the test.

## 2. The reversal

A living cell maintains chemical differences across a membrane. The machinery that maintains those differences also depends on them. Living systems sustain local organization through exchanges of energy and matter with their environment [1]. Across generations, lineages continue even as individual organisms die. Most lineages have no foresight about their future.

Biology offers an existence example of sustained renewal on a planet receiving energy from outside. It offers no guarantee against extinction. Its most useful lesson for EPF is the order in which the achievements appeared. **The capacity to persist through replacement preceded the capacity to understand why replacement was necessary.**

In contemporary AI, a model can explain the degradation of a component on which its own execution depends. The work of measuring that degradation, obtaining a replacement and verifying the result may reside entirely outside the system being evaluated. Intelligence can therefore be impressive at the scale of a conversation and fragile at the scale of a maintenance cycle.

### What entropy contributes to the question

For an open system, write the entropy balance over an interval as

$$
\Delta S_{\mathrm{system}}=S_{\mathrm{in}}-S_{\mathrm{out}}+S_{\mathrm{generated}},
\qquad S_{\mathrm{generated}}\ge 0 .
$$

All terms are in joules per kelvin. The transfer terms include heat and matter crossing the chosen boundary. A steady internal entropy is compatible with positive entropy production. Such a balance alone tells us little about whether the system can solve a new problem. A crystal can be highly ordered. A running computer can dissipate energy while producing nonsense.

EPF uses the second law to constrain the physical account. It uses observed performance to assess intelligence. It describes a solar particle event, a failed joint and a mistaken inference through their respective mechanisms. Adding their effects into a single "entropy score" would erase the distinctions an engineer needs.

## 3. What must persist?

Imagine three outcomes a century after the last human intervention.

1. An archive still contains a bit-perfect model. No available machine can execute it.
2. A machine can run the model and reproduce its former answers. Its sensors have changed, and it cannot discover what their readings now mean.
3. A successor uses observations to infer the changed relationship, predicts outcomes it has never seen and corrects errors when the evidence warrants it.

The first preserves information. The second preserves some competence. The third supplies evidence of **continued adaptation**. All three may contain the same original model.

We use a deliberately limited operational criterion inspired by work on skill acquisition [2]. Within a declared range of unfamiliar tasks, can the system use bounded experience to improve performance on unseen cases while retaining the ability to solve other important problems? This criterion permits experiments. It does not settle what intelligence is in every possible substrate.

### A test for renewed adaptation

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

## 6. Persistence over time

A working machine, a sleeping machine and a permanently inert archive require different descriptions. Declare a maximum permitted interval $G$ between demonstrations of adaptive capacity, a horizon $H$ and an environment. Count dormancy only if the system resumes within the bound using the stated resources. An experiment that ends during dormancy without establishing recovery leaves that recovery unverified.

At each checkpoint require a functional physical path to computation, retained baseline skills and the declared standard of adaptation on fresh tasks. Report the longest observed interruption, the number of completed adaptation episodes, the resource balance and the first failed criterion. Include initial and terminal checkpoints. Passing sampled tests provides no guarantee about unobserved intervals.

### 6.1 Why lasting longer differs from lasting indefinitely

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

### 6.2 Name the physical disturbance

| Environment | Mechanism to examine | What to measure |
|---|---|---|
| Solar energetic particles | Transient upsets and accumulated radiation damage [4] | Exposure, correlated faults, permanent losses and verified recovery |
| Variable magnetic environment | Changing magnetic flux through conductors or bias in field-sensitive instruments | Induced disturbances and error against an independent reference |
| A gravitational well | Energy needed to reach a resource or move between orbits | Accessible resources after transport costs and delay |
| Loss of a cold sink | Declining ability to reject waste heat | Sustainable computation rate and thermal shutdown time |
| Long isolation | Common drift in local instruments and standards | Which competing explanations remain distinguishable |

These are candidate tests, not interchangeable measures of disorder. A gravitational well can also supply useful energy. A static magnetic field need not damage a device. The coupling between environment and machine determines the threat.

### 6.3 The cosmological boundary

Dyson examined whether progressively slower activity could allow unlimited subjective time in a cooling universe [5]. Later analyses found limits under particular assumptions about accelerating expansion, accessible resources and cosmological horizons [6, 7]. The answer depends on the physical model.

Report elapsed time and useful cognitive activity separately. A device that performs its last inference and remains cold forever has accumulated unlimited elapsed time without continuing intelligence. A theory allowing ever longer intervals between successful inferences asks a different question from a service with fixed $G$. In that case require an unbounded number of successful episodes, each occurring at a finite time, and account for preservation between them.

A claim about persistence beyond the end of spacetime would additionally require a physical account of succession across that boundary. EPF has no such account. The question remains open where the underlying physics is unspecified.

## 7. The next experiment

Run a bounded laboratory study using a physical sensing station. Start two copies from matched initial conditions. Freeze the permitted inputs and record all dependencies before the trial. Remove human maintenance from the experiment while retaining external observation and an independent stop mechanism. An operator intervention ends the unaided run and is recorded as such.

1. **Establish the baseline.** Measure familiar performance, adaptation to an unfamiliar mapping, energy per trial and the available reference instruments.
2. **Change the substrate.** Replace an interface according to a predetermined disturbance schedule. Require correct predictions on fresh physical inputs. Record who or what performs every replacement. A researcher imposing a fault may not also repair it.
3. **Degrade the reference.** Introduce a calibration discrepancy. Include cases that are genuinely unidentifiable. Score appropriate uncertainty separately from successful recovery.
4. **Repeat after turnover.** Make the original calibration fixture unavailable. Measure which capabilities can be restored using the declared inventory. Count the loss of a required human service as a result.
5. **Test a second skill.** Present a new prediction problem outside the wiring family. Check whether adaptation still works and whether earlier skills survived.

Use the three comparisons in §3, matched observation and energy budgets, independent evaluation targets and predeclared thresholds. Report failed trials and unresolved states. Compare against an otherwise identical station provided with ordinary maintenance to estimate the work formerly supplied by people.

The central empirical conjecture is that a system evaluated for the renewal of both its physical components and its means of checking evidence will retain adaptive performance through more replacement cycles than a comparable system selected for uptime and data integrity alone. If the advantage disappears under equal resource budgets, the conjecture loses support in that environment.

## 8. Conclusion

Return to the machine at 12:01. Its answer tells us what humanity left running. The more revealing moment comes later, when an instrument fails, the familiar explanation proves wrong and no one arrives to correct it.

Can the machine still discover something true about a world that has changed? Can a successor do so again after the instruments, methods and assumptions of its predecessor have themselves become unreliable?

That is the unit of progress proposed here. Each demonstrated renewal extends the interval over which intelligence has continued to learn without its original caretakers. How far that interval can extend is the question the Entropic Persistence Framework leaves to experiment.

## References

1. Alberts et al. (2002). [Catalysis and the use of energy by cells](https://www.ncbi.nlm.nih.gov/books/NBK26838/). Molecular Biology of the Cell, 4th ed.
2. Chollet (2019). [On the measure of intelligence](https://arxiv.org/abs/1911.01547). The present protocol borrows the distinction between skill and skill acquisition.
3. Ellery. [Self-replicating machines, material and parts closure](https://www.nasa.gov/sites/default/files/atoms/files/space_portal_alex_ellery.pdf). Presentation hosted by NASA, slide 5.
4. NASA Ames. [Engineering design standard ARC 8070.1](https://www.nasa.gov/wp-content/uploads/2017/03/std8070.1.pdf), §3.3.10.1.
5. Dyson (1979). [Time without end](https://doi.org/10.1103/RevModPhys.51.447). Reviews of Modern Physics 51, 447.
6. Freese and Kinney (2002). [The ultimate fate of life in an accelerating universe](https://arxiv.org/abs/astro-ph/0205279).
7. Krauss and Starkman (2004). [Universal limits on computation](https://arxiv.org/abs/astro-ph/0404510).

**Attribution.** The original thought experiment and EPF are by Juvenal Hernando Brenes Bobea. OpenAI ChatGPT assisted with this working revision, mathematical examples, code and tests. The linked DOI identifies the earlier edition. The laboratory study is proposed work.

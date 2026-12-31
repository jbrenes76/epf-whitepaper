# The Entropic Persistence Framework (EPF)

**What would it take for intelligence to persist beyond humanity?**

Juvenal Hernando Brenes Bobea · Santo Domingo, Dominican Republic · v3.0.0 · 12 December 2026

[Read the v3.0.0 PDF](docs/EPF-Whitepaper-v3.0.0.pdf) · [Manuscript](docs/EPF.md) · [Engineering companion](docs/engineering.md) · [Revision notes](docs/proposal.md) · [Discussion](https://github.com/jbrenes76/epf-whitepaper/discussions/1)

Suppose human activity ends tomorrow and every machine remains intact. The first question is how long those machines will run. The harder question is how long any of them can continue to learn when the world changes and nobody arrives to repair or recalibrate their instruments.

The paper follows six layers across terrestrial, interplanetary and interstellar environments. It asks which capabilities survive a change of equipment, which can be restored and what a final inspection might miss.

**A result from the finite model.** Eight failures in eight days can occur in 5,475 different daily patterns if no day has more than four. A ten-unit system with two repair slots per day regains the required capacity by the final check in every case. Yet 270 patterns interrupt service. The [persistence metrics](docs/EPF.md#61-persistence-ratio-and-functional-survival-margin) distinguish repair capacity from the lowest available performance. The [sizing proof](docs/EPF.md#63-minimum-viable-complexity) gives the minimum installed count for that disturbance set.

## Reproduce the experiments

Use Python 3.9 or later from the repository root. The examples use only the standard library.

```sh
python3 examples/persistence.py
python3 examples/transfer.py
python3 examples/thermo_time.py
python3 examples/recovery.py
python3 -m unittest discover -s examples -v
```

| Study | What is tested | Results |
|---|---|---|
| Restoration and capacity | Sixteen combinations of burst limits and repair capacity | [Counts](examples/persistence.csv) and [derivation](docs/EPF.md#62-an-interruption-hidden-by-the-average) |
| Sensor transfer | Relearning a physical mapping after a change of interface | [Counts](examples/transfer.csv) and [interpretation](docs/EPF.md#5-experiment--intact-memory-changed-world) |
| Energy scheduling | Six policies across 4,096 supply traces | [Counts](examples/results.csv) |
| Crash recovery | Twenty combinations of interruption and policy changes | [Analysis](docs/engineering.md#61-a-crash-after-success) |

The schedule counts measure coverage of a finite model. They do not assign probabilities to failures. The physical study in §7 of the paper has yet to be run.

## External case studies

- **20 December 2026:** [Call4Agents: recovering a payment after permission is revoked](docs/cases/call4agents-revocation.md). The maintainer tested an EPF engineering §6.1 follow-up, then merged a fix that records an already-completed simulated payment without authorizing another.
- **31 December 2026:** [Preserving intent and authority after a crash](docs/cases/intent-authority-recovery.md). Call4Agents and Agent Link tested whether a genuine receipt can be attributed to the correct original intent when the request changes. The benchmarks identify two failure modes and the value of retaining a separate record of conflicts. Call4Agents [PR #77](https://github.com/salahmakboul/call4agents/pull/77) was open at the time of this entry.

These external synthetic experiments address specific recovery assumptions. They do not validate EPF as a whole, establish a compliance tier, or demonstrate production safety.

## Repository files

- `EPF_whitepaper.pdf` — earlier edition
- `EPF_whitepaper.docx` — source of the earlier edition
- `CITATION.cff` — preferred citation for the paper
- `.zenodo.json` — publication metadata for the Zenodo archive
- `LICENSE-TEXT` — license for the paper (CC BY 4.0)
- `LICENSE-CODE` — license for any code/examples (MIT)
- `CONTRIBUTING.md` — how to propose changes (issues, PRs, EIP-style proposals)
- `CODE_OF_CONDUCT.md` — community standards
- `CHANGELOG.md` — notable changes per release

## Cite this work

Brenes Bobea, J. H. (2026). *The Entropic Persistence Framework (EPF): What would it take for intelligence to persist beyond humanity?* (v3.0.0). [GitHub release](https://github.com/jbrenes76/epf-whitepaper/releases/tag/v3.0.0).

The [previous edition, v2.0.1](https://doi.org/10.5281/zenodo.20617348), was archived on 9 June 2026.

_AI‑assistance disclosure:_ v1.0 drafting/editing support by GPT-5 and Google Gemini Thinking. v2.0 drafting and structural revision support by Claude Sonnet (Anthropic). OpenAI ChatGPT assisted with the v3.0.0 manuscript, examples and tests. All claims, intellectual direction, and final editorial decisions are the sole responsibility of the human author.

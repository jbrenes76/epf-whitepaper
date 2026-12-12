# The Entropic Persistence Framework (EPF)

**What would it take for intelligence to persist beyond humanity?**

Juvenal Hernando Brenes Bobea · Santo Domingo, Dominican Republic

[Read the PDF](docs/EPF-working-paper.pdf) · [Working manuscript](docs/EPF.md) · [Engineering companion](docs/engineering.md) · [Revision notes](docs/proposal.md) · [Discussion](https://github.com/jbrenes76/epf-whitepaper/discussions/1)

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

The schedule counts measure coverage of a finite model. They do not assign probabilities to failures. The physical study in §7 of the working paper has yet to be run.

## Archived edition

- `EPF_whitepaper.pdf` — earlier edition
- `EPF_whitepaper.docx` — source of the earlier edition
- `CITATION.cff` — how to cite this work
- `LICENSE-TEXT` — license for the paper (CC BY 4.0)
- `LICENSE-CODE` — license for any code/examples (MIT)
- `CONTRIBUTING.md` — how to propose changes (issues, PRs, EIP-style proposals)
- `CODE_OF_CONDUCT.md` — community standards
- `CHANGELOG.md` — notable changes per release

## Cite this work

If you reference or build on this work, please cite:

Brenes Bobea, J. H. (2025). _The Entropic Persistence Framework (EPF): A Layered Reference Architecture for Entropy-Resistant Autonomous Systems_. v2.0.0. https://doi.org/10.5281/zenodo.20617348

A machine-readable citation is in `CITATION.cff`.

The DOI and release files refer to the earlier publication. Cite a specific Git commit when referring to the working revision.

_AI‑assistance disclosure:_ v1.0 drafting/editing support by GPT-5 and Google Gemini Thinking. v2.0 drafting and structural revision support by Claude Sonnet (Anthropic). OpenAI ChatGPT assisted with the working manuscript, examples and tests. All claims, intellectual direction, and final editorial decisions are the sole responsibility of the human author.

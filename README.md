# The Entropic Persistence Framework (EPF)

### A Layered Reference Architecture for Entropy-Resistant Autonomous Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20617348.svg)](https://doi.org/10.5281/zenodo.20617348)

**Author:** Juvenal Hernando Brenes Bobea
**Email:** juvenal.brenes@gmail.com
**Version:** v2.0.0
**Date:** 2025-06-08

This repository hosts the white paper and materials for the **Entropic Persistence Framework (EPF)** — a six-layer reference architecture for designing and evaluating entropy-resistant autonomous systems — specified with formal metrics, a tiered compliance protocol, and engineering mechanisms per layer.

👉 **Join the technical feedback thread:** [#1](https://github.com/jbrenes76/epf-whitepaper/discussions/1)

## Proposed revision for review

[Read the revised whitepaper](docs/EPF.md) · [Review the proposal](docs/proposal.md) · [Inspect the results](examples/results.csv)

What should an agent do when it remembers sending a request but loses the receipt? The draft follows one station through an outage, defines an evidence standard for each layer and evaluates two small models. The PDF, DOCX and citation below describe the prior release.

Reproduce from the repository root using Python 3.9+ with no third-party packages.

```sh
python3 examples/thermo_time.py
python3 examples/recovery.py
python3 -m unittest discover -s examples -v
```

## Files

- `EPF_whitepaper.pdf` — publication-ready PDF
- `EPF_whitepaper.docx` — source document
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

## Summary

EPF treats persistence as an applied fight against entropy, layered from **L0** (energy, hardware, reliability) up to **L5** (governance, merge/split, evolution). Each layer is specified with engineering responsibilities, composable mechanisms, and measurable metrics.

v2.0 adds: a formal evaluation protocol defining **EPF-k compliance tiers**; **thermo-time scheduling** (co-aligning cognitive operations with energy availability); a **consensus decision table** distinguishing CRDT, PBFT, and Nakamoto by state type and trust topology; **generalization efficiency (GE)** as a formally defined L2 metric; **formal speciation gates**; and a Limitations and Open Problems section.

## Feedback & discussion

Open a **GitHub Discussion** or **Issue** with concrete critique, references, or experiments. Please prefer primary/peer-reviewed sources when challenging claims.

## Reproducibility / Artifacts

White paper PDF and DOCX are included. Diagrams and code examples (if any) will live under `docs/` and `examples/` in future releases.

---

_AI‑assistance disclosure:_ v1.0 drafting/editing support by GPT-5 and Google Gemini Thinking. v2.0 drafting and structural revision support by Claude Sonnet (Anthropic). All claims, intellectual direction, and final editorial decisions are the sole responsibility of the human author.

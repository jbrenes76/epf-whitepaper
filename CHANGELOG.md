# Changelog

## Unreleased

### Added

- External case study on the preservation of intent, authority and receipt attribution after crash recovery, including reported counterexamples and limits (31 December 2026).
- Pull request template with Added, Changed, Removed and Validation sections.

### Changed

- Cross-reference the new case from the README and engineering companion without revising the v3.0.0 manuscript or archived PDF.

### Removed

- None.

## v3.0.0 — 2026-12-12

- Apply six layers to terrestrial, interplanetary and interstellar environments.
- Define the Persistence Ratio and Functional Survival Margin and derive minimum installed capacity under bounded shocks.
- Add reproducible sensor, restoration, energy and recovery studies. Distinguish model results from the proposed physical study.
- Include the [17-page white paper](docs/EPF-Whitepaper-v3.0.0.pdf), [source](docs/EPF.md) and [engineering companion](docs/engineering.md).
- Synchronize the preferred citation and Zenodo publication metadata.

## v2.0.1 — 2026-06-09

- [Published the second edition](https://github.com/jbrenes76/epf-whitepaper/releases/tag/v2.0.1) with metadata and date corrections. [Zenodo archive](https://doi.org/10.5281/zenodo.20617348).

## v2.0.0 — 2026-06-09

### Added

- Section 2.8: Tensions and integrations among conceptual frameworks
- Table 1: Consensus mechanism decision table (CRDT / PBFT / Nakamoto)
- Table 2: Bitcoin-to-EPF layer mapping with compliance assessment
- Table 3: EPF compliance criteria per layer (EPF-k tiered compliance)
- Section 7: Formal evaluation protocol defining EPF-k compliance tiers
- Section 8: Limitations and open problems
- Thermo-time scheduling: formally defined as a named concept in L4
- Generalization Efficiency (GE) metric: formally defined and operationalized in L2
- Behavioral diversity metric (D_behavioral) defined in L5
- Fitness function F(a, E) formalized for speciation gates
- Missing references added: Maturana & Varela (1980), Maynard Smith & Szathmary (1995), Gomez et al. (2017), Soares et al. (2015), Bai et al. (2022)

### Changed

- Title revised to "A Layered Reference Architecture for Entropy-Resistant Autonomous Systems"
- Abstract rewritten: opens with literature gap, enumerates four specific contributions
- Introduction expanded with literature gap argument against ISO 25010, NIST RMF, AI safety, and ALife literatures
- Section 2 restructured: each framework now includes interaction with others, not just definition
- L2 "reversible blocks" clarified and cited (Gomez et al. RevNets)
- L4 thermo-time scheduling elevated from bullet to named subsection
- L5 diversity quotas operationalized as KL-divergence metric
- Section 6 safety rails expanded: self-referential validation problem named and engaged
- AI-assistance disclosure updated to reflect Claude (Anthropic) as drafting assistant for v2

### Fixed

- Maturana & Varela and Maynard Smith & Szathmary cited in body but missing from references in v1 — corrected

## v1.0.0 — 2025-08-11

- Initial public release of the EPF white paper.
- Includes PDF/DOCX, citation file, dual licenses (CC BY 4.0 for text, MIT for code).

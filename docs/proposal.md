# EPF improvement proposal · Persistence through interruption

**Status** Proposed for review. The published files remain unchanged.

## Motivation and prior art

The original Table 3 requires GE while §3.3 calls it unvalidated. Its Byzantine margin also conflicts with the fault bound in Table 1. A restart can satisfy the original recovery objective while repeating a completed external effect. See the [revised paper](EPF.md) for the underlying work on snapshots, replication and energy harvesting (references 5–9).

## Changes and metrics

- L0–L1 replace error ratios and ambiguous quorum margins with exposure, measured recovery, explicit fault assumptions and receipt reconciliation.
- L2–L3 retain GE as exploratory and require paired skill tests and disturbance-specific evidence.
- L4 makes behavioral continuity and energy admission testable. L5 separates diversity and performance differences from authority to split.
- Table 3 in v2 is superseded in the draft by §7.1. EPF-0 through EPF-5 remain cumulative. Missing evidence cannot pass a tier.

## Review and rollback

First reproduce the enumerations and challenge their assumptions. Then run §8 in shadow before considering any canary. The prior PDF, DOCX and DOI remain the release of record. Closing the proposal or reverting its commit removes the draft and examples without migrating any live state.

Before release, reconcile the title, date and version across the README, citation file, manuscript and archive record. No new version or DOI is assigned here.

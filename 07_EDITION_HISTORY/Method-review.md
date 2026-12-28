# Protocol v1.0 · Critical review

> **Historical document.** The design review preceded the first case and describes the tools available then. See [edition history](README.md) for the current result.

26 December 2026 · [Project instructions v2.2](Project-Instructions-v2.2.md) · [Chapter 7](Evidence-Tiers-26-Dec.md) · Handbook baseline

Three AI reviewers separately critiqued the design and returned to inspect the draft. They reviewed methods and infrastructure only. They shared the project context, so this exercise does not qualify as a blind case review. The director incorporated their findings and tested the revised database.

## Changes following review

| Review | Objection | Resolution |
| --- | --- | --- |
| Control design | A famous resolution can leak through metadata, web search, or a different packet schedule. | Use isolated readers, neutral identifiers, private keys, equivalent staging and first-stage locks. Exclude exposed readings from blind counts. |
| Control design | Readers could omit hard questions and improve apparent performance. | Lock mandatory claims and denominators. Count missing returns explicitly. Assess additional claims separately and verify commitments before scoring. |
| Investigation method | Scope changes could defeat the pause or allow a new prediction after seeing the result. | Require an explicit release amendment. Keep the first predictions and freeze a second observation ledger before comparing rival accounts. |
| Investigation method | A material being commercially available does not link it to an event. | Test existence, local distribution, access, mechanism and actual use separately. Retain alternatives, gaps and dissent. |
| Provenance | Many records can describe one observation. Two analyses can share one faulty input. | Trace derivation across case boundaries. Separate citation from dependence. Flag shared inputs or error sources with a query. Document uncertainty about ancestry. |
| Provenance | A memo could be mislabelled T2, or a missing log could be promoted to counterevidence. | Check record kinds, require traced T2 roots and a documented comparison for each adverse null. Keep each T−1 finding attached to its basis. |
| Provenance | An export could lose the cutoff. An untouched template could masquerade as a reviewed case. | Export case metadata. Check for filled-in review and conclusion files and recorded findings. Require manual verification of the actual review. |

## Acceptance record

The 22 synthetic tests passed in Python 3.12. They exercise release and folder checks, cutoffs, unavailable sources, warnings, documentary and physical thresholds, a shared clock, shared laboratory intake, derivative retellings across fictional cases, circular citations, logical cycles, adverse nulls and the scope of one test across three claims.

The initial SQLite export passed its integrity check. The live registers contained 29 held subjects, seven reserved control slots, no releases, no case snapshots, no sources, no evidence and no findings. The templates were empty. No real case packet or answer key was created.

## Remaining limits

The checker can reject a missing field or incompatible classification. It cannot establish the honesty of an entry, whether a stated independent source really is independent, or whether a prediction had adequate sensitivity. The historical controls remain unrun. Their value will depend on the match to the evidence, the quality of the keys and actual masking. A single pilot cannot validate the full method. No substantive objection was left out of the design review on grounds of reviewer disagreement.

The next decision belongs to the owner. The preparation ends here, before any case selection work beyond the planning inventory.

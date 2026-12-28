# UAP Case Investigation Protocol v1.0

> **Historical document.** These instructions applied to the six original investigations on 26 December 2026. See [edition history](README.md) for the current result.

26 December 2026 · [Project instructions](Project-Instructions-v2.2.md) · [Evidence tiers](Evidence-Tiers-26-Dec.md) · [Database guide](Fields.md)

**Which observations can we establish, which explanations do they distinguish, and what evidence would change the answer?** Investigate each proposition on its own merits. A positive identification, a verified discrepancy and an honest failure to discriminate are all useful results.

## 1. Authority and selection

The case programme is paused before its first investigation. A place in the [inventory](../03_CASE_RESEARCH/CASES.csv) reserves an identifier. It confers no permission to retrieve case material, interview anyone, perform measurements or generate findings. Adoption of this protocol starts nothing.

On explicit release by the project owner, record the exact ID, scope, date and reference to the decision in RELEASES.csv. Activate only that ID in the same change. Resume or expand scope only within the recorded permission. The pilot is a single investigation. Return its report and the method review to the owner before moving to another subject. No automatic rollover. Control selection and runs also wait for release.

This is a purposive inventory drawn from earlier work. It mixes incidents, physical samples, analyses and transmission chains. Its size measures workload. It cannot estimate the prevalence of extraordinary events. Keep additions, exclusions, aliases, duplicates and splits visible in Git. Give distinct episodes separate IDs when their dates, records or causal claims differ. Link related entries through shared evidence. Treat a series as an index until its constituent events are defined. Do not count both an index and its members as independent events.

## 2. Freeze the question before evaluating it

The research director assigns an ID and records the scope in the case README. Freeze a dated intake commit before interpretation. Include the following.

- Selection reason, boundaries, neutral question, provisional component claims, relevant time and place, literature cutoff, planned searches, languages, effort budget and stopping rule.
- Expected observations under each plausible account, likely backgrounds, meaningful uncertainty, what could distinguish accounts and which missing tests might remain unavailable. Use simple predictions where quantitative inputs cannot be justified.
- Reviewer roles, prior exposure, documents each person may see and which parts of the exercise can be masked. Record the starting packet version and its permitted contents. Keep old dispositions outside the packet.
- The source preservation plan. Record a stable locator and version for each item, a checksum for retained bytes where possible, and access restrictions. Keep private contact details and unreleased material out of Git. Use lawful archive copies or links with pinpoint references.

Record out-of-scope leads without pursuing them. Obtain and log an explicit release amendment before expanding scope or adding a linked case. Date each amendment, explain why it is needed and preserve the original prediction. Label a hypothesis suggested by a result as exploratory until tested on fresh evidence.

## 3. Separate discovery from judgement

A curator locates original records. A historical researcher builds the timeline. A source investigator traces quotations and custody. A witness analyst compares first statements. A technical specialist examines measurements. Two reviewers develop the strongest conventional and extraordinary explanations that fit the evidence. A hostile reviewer then challenges the synthesis. The director resolves the report and records dissent. Adapt staffing to the case and disclose combined roles.

For independent first readings use fresh contexts with only the neutral brief and authorised packet. Withhold inherited conclusions, preferred mechanisms, prior ratings and other reports. A familiar case name can reveal an outcome. Mask identifying cues when practical and ask reviewers to declare recognition. Record actual exposure, including web searches and shared context. A reviewer who sees previous conclusions can still contribute an informed critique. Label it accordingly.

Each reader submits a dated claim list, evidence, alternatives, objections, unknowns and the most useful next test. Lock the reports separately with commit IDs or hashes before sharing them. Preserve the first readings, including mistakes. Then release earlier research, reconcile discrepancies and explain what changed. Multiple agents reading one source give several analyses of one record.

## 4. Reconstruct what happened

Separate observation time, reporting time and publication time. Preserve original wording, units, time zones, clock uncertainty, locations at appropriate precision and translation decisions. State where two reports might describe different events. A plausible association between a video and an eyewitness account needs its own evidence.

For each record work back to the earliest accessible version. Log archives and catalogues searched, queries, dates, languages, successful and failed access, missing pages, contrary findings and search limits. A quotation of an unavailable source is evidence from the quoting document. Mark the underlying source as inaccessible. Repeated copies retain their common ancestry.

For testimony, distinguish direct perception, inference, hearsay and details added after discussion or publicity. For measurements, preserve raw inputs, calibration, geometry, processing, assumptions, uncertainties, controls and enough detail for independent reconstruction. For physical material, distinguish field collection, intake, splits, contamination, comparison samples, analytical results and links to the event. Keep later reanalysis distinct from new observations.

Freeze a second, shared observation ledger after the independent reports are locked and before comparing mechanisms. Record each observation ID, source or gap, packet version, cutoff, measurement uncertainty and contested associations. Separate observations from interpretations. Give every competing account the same ledger. Late additions require a new version and symmetric reassessment. A prediction added after seeing the result stays exploratory.

## 5. Compare mechanisms

Use these nine families as prompts. Record applicability and the best specific mechanism in each relevant family. Several mechanisms can contribute to a single report.

| Family | Questions for the investigation |
| --- | --- |
| H1 Natural phenomena | Which known process fits the conditions, timing and observations? |
| H2 Ordinary human activity | Which activity, object or product could be present at that location and date? |
| H3 Classified or experimental technology | What independent records or operational traces would distinguish it from H2? |
| H4 Measurement or processing error | Could geometry, instrument response, timing or processing generate the recorded feature? |
| H5 Perception or memory | Which details were present before interpretation, retelling or outside influence? |
| H6 Deliberate fabrication | What establishes alteration, who was responsible, and what independently establishes intent? |
| H7 Combined or misassociated events | Which observations actually need a common cause? |
| H8 Uncharacterised physical process | What measurable departure survives checks against a defined baseline? What further observation would test a proposed mechanism? |
| H9 Non-human technology | What positive evidence links manufacture, agency and origin to the observation? What would distinguish this from human manufacture or natural material? |

For each candidate record the observations it predicts, accommodates, fails to explain or contradicts, the assumptions it needs and a possible disconfirming test. Compare against the same frozen observations. Keep inconvenient residuals. H8 and H9 need positive support. The failure of the other candidates earns neither a default victory. Avoid numerical odds without defensible inputs.

### Historical availability

For every time-sensitive explanation distinguish five questions. Did it exist then? Was it distributed locally? Could the relevant people or processes have had access? Would it produce the measured effects under the proposed conditions? What links it to this incident? Cite each answer separately. A catalogue can establish availability. A later experiment may support physical feasibility. Neither establishes actual use. Missing local records can leave the matter open.

### Negative evidence

Specify the signature, where and when it should appear, how long it should persist, the records or sensors that could detect it and actual access, coverage and sensitivity. Compare the chance of a blank result under the claim with the alternatives. Consider shared failures and selection. For alleged operational systems, include industrial dependencies, technical history, training, logistics and potential adversary responses on an explicit timeline. A missing file, a coverage gap and an adequately covered negative observation have different meanings.

## 6. Record the evidence and the outcome

Use [Chapter 7](Evidence-Tiers-26-Dec.md) on each claim–evidence pair. Keep the testable basis, direction of effect and current conclusion separate. Record T−1 only for a scoped adverse finding with a reason. A single test may support a narrow measurement and count against a broader assertion. Count the test once. Record a missing test as a gap. Resolve claims separately, including contested links between events. See the [database rules](Fields.md).

For a verified anomaly give the baseline, uncertainties and checks survived. For a cause give positive discrimination against credible alternatives. Physical claims of non-human technology, exotic operation or new physics require relevant T2 evidence for the extraordinary step. An established administrative action can rest on a suitable T1 record. Keep allegations about individuals scoped to documented conduct and evidence. Disagreement or error alone cannot establish deception.

## 7. Challenge, publish and reopen

The hostile reviewer should try to break the strongest proposed conclusion in both directions. Check source independence, reperform decisive calculations from the inputs, test sensitivity to assumptions, look for omitted contrary records and identify any finding that outruns its evidence. State what could not be reproduced. The director preserves the strongest dissent, its author or role, the disputed evidence, response and the smallest test likely to resolve it. No vote sets a tier.

Stop at the declared cutoff and budget, or earlier if the planned discriminating tests are complete. Record inaccessible material and remaining work. An unresolved result is publishable. A missing essential record blocks the inference that needs it.

Submit one case PR containing the case files, linked registers, checks, independent reports and a comparison with the earlier assessment. Keep review notes separate from the reader summary. Mark a reviewed snapshot with its date, commit and evidential limits. On new evidence, trace downstream claims, reopen affected conclusions in a new revision, record what changed and retain prior versions. Reopen a whole incident only when the changed dependency warrants it.

Before scaling up, review [control performance](Control-design.md), reviewer disagreements, missing fields, workload and errors in the method. Present any proposed protocol changes separately and preserve the version used for the pilot.

# Database rules

> **Historical document.** These definitions explain the early case tables. The former database tools have been retired. See [edition history](README.md) for the current result.

The UTF-8 CSV registers and per-case JSON files in Git are authoritative. The former offline checker loaded them into a relational database. The optional SQLite export is disposable. Quote fields containing commas. IDs stay stable across revisions. Place a new version of a source under a new ID. Reuse existing IDs when a record recurs across cases. Use ISO dates for assessments and access checks. Preserve uncertainty in historical source dates as text.

## Case state

[CASES.csv](../03_CASE_RESEARCH/CASES.csv) holds one neutral subject per ID. Phase A covers physical traces and reported encounters, B military and recorded observations, C astronomical claims and D custody narratives or document chains. Phase is a planning label. Series and analyses may share observations. IDs indicate order of entry only.

A held row has no release and no case folder. On specific authorisation add one release record with the original decision reference and scope, change that row to active, and copy the template to `04_CASES/UAP-NNNN/`. Fill the ID and cutoff in CLAIM_REGISTER.json. Retain the release for reviewed snapshots and reopening within scope. Reviewers check authorisation and scope against the actual decision. The checker cannot grant permission. It performs no case creation or research.

## Claims

Each case JSON has the template’s exact top-level keys and three arrays of objects. See fictional tests for filled examples. Use non-empty text unless a field is explicitly optional.

| Array | Fields |
| --- | --- |
| claims | id (UAP-NNNN-Cnnn), proposition, kind, disposition, rationale, gap, reopen, assessed_on |
| assessments | claim_id, evidence_id, basis, effect, reason, independence, scope |
| dependencies | claim_id, requires, reason |

Claim kinds are `record`, `physical`, `association`, `extraordinary` and `intent`. Use extraordinary for claims of non-human manufacture, exotic operation, custody of extraterrestrial technology and new physics. Give the event link, measurement, manufacture and attribution their own claims. Record explicit logical prerequisites in dependencies, including cross-case ones. A true prerequisite must itself be established to close a dependent assertion positively. Related but nonessential facts belong in notes. Cycles in logical prerequisites need resolution.

Dispositions are `open`, `insufficient`, `anomaly`, `established` and `contradicted`. A gap describes what could not be checked, or is empty when none remains. State a concrete reopening test even for settled claims. A reviewed file may contain insufficient findings, with their limitations stated. An anomaly requires a baseline, a measured departure and tested alternatives in the rationale and technical file. Document intent separately before finding deliberate fabrication.

Assess one evidence item once per claim. Basis is T0, T1a, T1b, T1c, T2a, T2b or T2c. Effect is `supports`, `neutral` or `T-1` (the ASCII spelling of T−1). Keep the underlying basis when a test counts against a claim. Specify which inference the assessment bears on in scope. Record `independent`, `shared` or `unknown` relative to the other evidence for that inference and justify it in reason. Lack of access is a gap. An inspected secondary account of an inaccessible original is a separate source. No vote, score or promotion by repetition.

## Sources, evidence and dependencies

[Sources](../05_SOURCE_REGISTER/SOURCES.csv) identify documents, files, interviews or datasets. Record creator, original date or uncertainty, edition or digest, stable locator, date checked, provenance notes and access (`inspected`, `partial`, `unavailable`). Give the inspected extent for partial records. Use SRC-nnnn or longer. Avoid unnecessary personal data.

[Evidence](../06_CROSS_CASE_ANALYSIS/EVIDENCE.csv) identifies a specific observation, assertion, test or result within a source (EV-nnnn or longer). Use page, timestamp, frame, sample or data range as locator. Kind is `account`, `document`, `measurement`, `sample`, `experiment` or `null`. Record shared risks such as common clocks, algorithms, witnesses, sample intake or laboratory handling. An origin can be `primary` for that observation, `derived` when traced to another item, or `unknown` when ancestry is unverified. A primary record can be wrong.

[Links](../06_CROSS_CASE_ANALYSIS/LINKS.csv) point from child to parent evidence. Use `derived_from` for transmission of the same asserted observation. Use `cites` for a bibliographic link, `shares_input` for reuse such as the same specimen or frames and `shares_error` for a common vulnerability. Explain scope and reason. A new measurement of the same sample can be a primary measurement with a shared input. Do not count it as independent field collection. For a memo, enter its administrative act and its repeated narrative separately. Only the repeated narrative inherits the earlier observation. Preserve circular citations as cites with unknown origins pending investigation. Never fabricate a primary root to resolve a loop.

[Warnings](../05_SOURCE_REGISTER/WARNINGS.csv) (WRN-nnnn or longer) link an affected source and claim to a documenting source, precise locator, defect and reassessment route. Warnings do not automatically falsify a claim. Keep independent routes to original materials open.

## Interpreting the queries

The lineage view follows only derived_from. A root is the earliest traced evidence item, with unresolved roots explicitly marked. Several primary roots can still share a clock, a witness or an assumption. The impact view follows evidence dependencies downstream and then logical claim dependencies, including other cases. It flags claims to revisit, without automatically changing their findings. For a warning or a changed evidence item, review scope before acting. Cites alone are discoverable in links but do not imply causal dependence.

## Integrity checks and their limits

The export includes a snapshots table for the protocol and evidence cutoff of each released case. Keep the current release reference in one row per case. Preserve prior scope and amendments in the research log and Git history. A reviewed case requires completed claim findings and changes to the review and conclusions templates. A human or designated research director still has to verify authority, content, paths, disclosure, dates and report locks.

Use T1a for account items, T1b for documents, T1c for limited measurement, sample, experiment or null items. Use T2a for measurements or qualified nulls, T2b for samples and T2c for experiments. If a memo reproduces test data, record the underlying data as a separate item with its own locator. An untraced root cannot itself earn T2. A T0 lead alone cannot supply T−1. Enter the inspected counterevidence separately.

Each adverse null requires a prediction test for the same claim and evidence item. Explain the prediction, time and location window, coverage, sensitivity and discrimination against the alternatives. An unobserved interval is a gap in the claim, never a qualified null.

Point shared input or error dependencies from each affected item to the common input or error record, using the literal relations `shares_input` and `shares_error`. Run `--shared` to review common upstream items within a claim. Assessors must explain the scope of any independence claim despite a shared input. A shared specimen may permit separate laboratory measurements, while two tracks sharing a clock could inherit the same timing error. The tool flags these relationships without deciding whether a particular shared risk invalidates the inference. Unrecorded dependencies remain invisible.

## Attribution decisions

**For Phase A use the [accepted verdict table](Phase-A-26-Dec.md).** The 24 original v1.0 rows in [ATTRIBUTIONS.csv](../03_CASE_RESEARCH/ATTRIBUTIONS.csv) and the SQLite attributions table preserve the questions used in the audit. They predate the split into smaller questions. A historical C cannot be counted as a corroborated unexplained observation. Use the snapshot protocol to distinguish versions.

For each v1.1 review, put the verdict table and summary in the conclusions. Use the same scopes in ATTRIBUTIONS.csv. Keep category A, B, C or D. For C start the rationale with `C-I` (insufficient data) or `C-U` (unresolved), followed by a space and the reason. The checker also accepts the corresponding en dash. Record confidence, leading explanation, strongest alternative, evidence, mismatches and any tie in the rationale. Give the reopening test in the final field. Inventory phase and evidence tier are separate from these letters.

The checker accepts the six original protocol 1.0 snapshots alongside 1.1 and checks the C qualifier on new rows. Readers check whether the evidence supports the category and whether the summary follows the [eight rules](Protocol-v1.1.md#eight-standing-rules).

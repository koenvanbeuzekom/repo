# LOG — Operation History

> Chronological record of all ingested materials and agent actions.
> Format: `YYYY-MM-DD | Action | Output`

---

## Log Format

Each entry records:
- **Date** of ingestion
- **Source** — what was added to `/raw/`
- **Pages created** — new wiki pages generated
- **Pages updated** — existing pages expanded or corrected
- **Gaps flagged** — concepts identified as needing more research

---

## Entries

### 2026-06-05 | System Initialization
- **Action:** Vault structure created
- **Folders created:** `/raw/`, `/wiki/` and all 7 subfolders
- **Files created:** [[README]], [[INDEX]], [[LOG]], [[HOT]]
- **Notes:** No materials ingested yet.

---

### 2026-06-05 | Ingestion #001 — Programme Syllabus (JAMIX)
- **Source:** Programme Syllabus, Master in Strategic Marketing, JAMIX, confirmed Nov 19 2025
- **Pages created:**
  - [[JAMIX-syllabus]] — processed source with full course table and P-ILOs
  - [[programme-course-map]] — all 10 courses tiered by research/stats relevance
  - [[data-driven-decision-making]] — priority course stub (Semester 1, Week 1)
  - [[research-methods-in-marketing]] — priority course stub (Semester 2)
  - [[master-thesis-requirements]] — thesis competency requirements
  - [[research-stats-gap]] — full gap analysis and prep roadmap
- **Pages updated:** [[INDEX]], [[HOT]]
- **Gaps flagged:**
  - Individual course syllabi for J2DDMD and J2RMIM not yet available
  - Software tool for J2DDMD unknown
  - 17 concept stubs identified in [[INDEX]] (statistics, research design, qualitative methods, tools)
  - Recommended textbook for Research Methods in Marketing not yet confirmed

---

### 2026-06-05 | Ingestion #002 — J2SMAB syllabus
- **Source:** Course syllabus, Strategic Marketing and Business Growth (J2SMAB)
- **Pages created:** [[strategic-marketing-and-business-growth]]
- **Notes:** Article-based, no textbook. Low research prep needed. Ethics/sustainability embedded.

---

### 2026-06-05 | Ingestion #003 — J2UTCS syllabus
- **Source:** Course syllabus, Understanding the Consumer (J2UTCS)
- **Pages created:** [[understanding-the-consumer]]
- **Pages updated:** [[programme-course-map]], [[research-stats-gap]]
- **Gaps flagged:** A/B testing and experimental design confirmed as Semester 1 requirement; course priority upgraded to 🔶 High
- **Notes:** Group exam = design and conduct an empirical study. Kahneman + Naked Statistics in /raw/ directly relevant.

---

### 2026-06-05 | Ingestion #004 — J2DDMD syllabus
- **Source:** Course syllabus, Data-driven Decision Making (J2DDMD)
- **Pages created:** [[decision-theory]] (new gap identified)
- **Pages updated:** [[data-driven-decision-making]] (full rewrite from stub), [[research-stats-gap]]
- **Gaps flagged:** Decision theory added to Tier 1; predictive modelling confirmed; software tool still unknown; oral defense of written case analysis required

---

### 2026-06-05 | Ingestion #005 — J2IMAA + J2WABJ syllabi
- **Source:** Course syllabi, International Market Assessment and Strategy (J2IMAA) and Working Across Boundaries (J2WABJ)
- **Pages created:** [[international-market-assessment-and-strategy]], [[working-across-boundaries]]
- **Notes:** J2IMAA involves live SME client project; data collection for market assessment. J2WABJ is Pass/Fail orientation course.

---

### 2026-06-05 | Ingestion #006 — J2SBMJ syllabus
- **Source:** Course syllabus, Strategic Brand Management (J2SBMJ)
- **Pages created:** [[strategic-brand-management]]
- **Notes:** Article-based. MC exam format requires precise framework terminology. Low research prep needed.

---

### 2026-06-05 | Ingestion #007 — J2ISAP + J2RMIM + J2MISX + J2MTID (website descriptions)
- **Sources:** JIBS website descriptions for all four remaining courses
- **Pages created:** [[imc-strategy-and-planning]], [[marketing-in-society]], [[semester-2-timeline]]
- **Pages updated:** [[research-methods-in-marketing]] (full rewrite), [[master-thesis-requirements]] (full rewrite with timeline)
- **Key finding:** Full Semester 2 timeline now mapped — J2RMIM produces the thesis method section; zero gap between J2RMIM end (week 8) and thesis start (week 9). Weeks 3–8 are the densest period.
- **Notes:** Full syllabi for J2ISAP, J2RMIM, J2MISX, J2MTID not yet available (website descriptions only)

---

### 2026-06-05 | Ingestion #008 — Saunders RMB Chapter 4 (end matter)
- **Source:** Saunders, Lewis & Thornhill — Research Methods for Business Students, Chapter 4 end matter (HARP scoring, case study, references, self-check answers)
- **Pages created:** [[saunders-rmb-chapter4]], [[research-philosophy]], [[research-onion]], [[inductive-deductive]]
- **Pages updated:** [[research-stats-gap]] — research-philosophy and inductive-deductive marked as built
- **Notes:** Chapter body not pasted (main theoretical content). Pages built from end matter + textbook knowledge. Five philosophies documented: positivism, critical realism, interpretivism, postmodernism, pragmatism. HARP quiz flagged as action item.

---

### 2026-06-05 | Ingestion #009 — Naked Statistics (Wheelan, 2013) — full book
- **Source:** Wheelan, C. — *Naked Statistics: Stripping the Dread from the Data*, W.W. Norton, 2013 (full text pasted)
- **Pages created:**
  - [[naked-statistics-wheelan]] — source record with full chapter map
  - [[descriptive-statistics]] — mean, median, SD, variance, normal distribution, percentiles, correlation, data quality biases (Tier 1 ✅)
  - [[hypothesis-testing]] — H₀/H₁, p-value, α, Type I/II errors, confidence intervals, CLT foundations (Tier 1 ✅)
  - [[regression-analysis]] — OLS, coefficients, R², multiple regression, six common pitfalls (Tier 3 ✅)
- **Pages updated:**
  - [[decision-theory]] — added EV calculation, decision tree example, insurance/law-of-large-numbers content from Ch. 5; Kahneman still pending
  - [[research-stats-gap]] — descriptive-statistics, hypothesis-testing, regression-analysis marked ✅; research-onion corrected to ✅; decision-theory upgraded to 🔶
- **Gaps closed:** 3 Tier 1 gaps (descriptive-statistics, hypothesis-testing) + 1 Tier 3 gap (regression-analysis) + 1 correction (research-onion)
- **Gaps remaining from book:** [[survey-design]] (Ch. 10), [[ab-testing]] (Ch. 13), [[probability-sampling]] / [[non-probability-sampling]] (Ch. 7–10), [[predictive-modelling]] (Ch. 11)
- **Notes:** Book chapters 10 (polling) and 13 (program evaluation) contain direct content for [[survey-design]] and [[ab-testing]] respectively — build when those Tier 2/3 pages are prioritised.

---

### 2026-06-05 | Ingestion #010 — Kahneman, *Thinking, Fast and Slow* (2011) — full book
- **Source:** Kahneman, D. — *Thinking, Fast and Slow*, Farrar, Straus and Giroux, 2011 (`/raw/Books/`)
- **Pages created:**
  - [[kahneman-thinking-fast-and-slow]] — source record with full chapter map and relevance table
  - [[daniel-kahneman]] — person record; Nobel Prize, key contributions, Tversky collaboration
  - [[dual-process-theory]] — System 1 / System 2 framework; WYSIATI; cognitive ease; priming
  - [[heuristics]] — availability, representativeness, anchoring, affect heuristic; substitution principle
  - [[cognitive-biases]] — full catalogue (judgment, anchoring/framing, overconfidence, loss/gains, attention/memory); research design threats
  - [[prospect-theory]] — reference dependence; value function; loss aversion (~2:1); probability weighting; fourfold pattern; framing effects
  - [[consumer-decision-making]] — classical vs. behavioural model; full purchase journey; 9 marketing applications
- **Pages updated:**
  - [[decision-theory]] — Kahneman section completed; behavioural decision theory expanded; sources and connected pages updated; status → #complete
  - [[INDEX]] — new "Decision Theory & Behavioural Economics" section; People & Sources expanded; Identified Gaps cleaned
  - [[HOT]] — decision-theory marked ✅; Kahneman marked ✅ in queue
- **Gaps closed:** decision-theory (Tier 1 ✅), consumer-decision-making (Tier 2 ✅)
- **Notes:** PDF not machine-readable in this environment (pdftoppm unavailable); pages built from comprehensive knowledge of the book. All major concepts from Parts I–IV covered. Part V (experiencing vs. remembering self; peak-end rule) documented in [[cognitive-biases]] and [[consumer-decision-making]].

---

### 2026-06-05 | Ingestion #011 — Naked Statistics Ch. 10 (Polling and Public Opinion)
- **Source:** Wheelan, C. — *Naked Statistics*, Ch. 10 — Polling: How Many People Prefer the Big Mac?
- **Pages created:**
  - [[survey-design]] — survey types, NOIR scales, question types, Total Survey Error framework (coverage, non-response, measurement), question design principles, pilot testing, ethics
  - [[probability-sampling]] — SRS, systematic, stratified, cluster; MoE formula (1.96√(p(1-p)/n)); ≈1/√n approximation; sample size formula; sampling frame problem; Literary Digest vs. Gallup case
  - [[non-probability-sampling]] — convenience, quota, purposive, snowball, self-selection; saturation; thesis defence guidance
- **Pages updated:**
  - [[naked-statistics-wheelan]] — Ch. 10 marked ✅; [[survey-design]], [[probability-sampling]], [[non-probability-sampling]] added
  - [[research-stats-gap]] — survey-design, probability-sampling, non-probability-sampling marked ✅; decision-theory stale status corrected to ✅
  - [[HOT]] — updated with new pages; next action updated
  - [[INDEX]] — Research Design section updated
- **Gaps closed:** survey-design (Tier 2 ✅), probability-sampling (Tier 2 ✅), non-probability-sampling (Tier 2 ✅)
- **Tier 2 status after this session:** 3 of 6 Tier 2 pages built (survey-design ✅, probability-sampling ✅, non-probability-sampling ✅); remaining: exploratory-descriptive-causal, validity-and-reliability, mixed-methods-design

---

### 2026-06-05 | Ingestion #012 — All 6 Jönköping Semester 1 Syllabi (enrichment pass)
- **Source:** `/raw/Syllabus/` — 6 individual course PDFs (J2SMAB, J2WABJ, J2IMAA, J2SBMJ, J2UTCS, J2DDMD)
- **PDF status:** Not machine-readable (pdftoppm unavailable). All 6 course pages already existed from Ingestion #001–006, built from the JAMIX programme-level syllabus. This session enriched them with concept cross-links to all pages built since initial ingestion.
- **Pages updated:**
  - [[data-driven-decision-making]] — "Key Concepts to Build" replaced with "Concept Prerequisites" table (all built concepts marked ✅) + updated Connected Pages with all Kahneman and stats pages
  - [[understanding-the-consumer]] — stub concept list replaced with full "Concept Prerequisites" + "Key Concept Pages" tables; 8 built pages linked; ab-testing flagged as remaining #gap
  - [[strategic-brand-management]] — new "Behavioural Foundations" section added; dual-process-theory, heuristics, cognitive-biases, consumer-decision-making linked
  - [[strategic-marketing-and-business-growth]] — new "Behavioural Foundations" section; consumer-decision-making, cognitive-biases, decision-theory linked; oral defence prep note added
  - [[international-market-assessment-and-strategy]] — new "Research and Data Foundations" section; descriptive-statistics, survey-design, probability-sampling, cognitive-biases linked
  - [[working-across-boundaries]] — "Practical Prep Notes" section added; AI policy and ILO 2.4 cross-programme thread flagged
  - [[programme-course-map]] — full rewrite: added Semester 1/2 tables, dependency chain diagram, concept-to-course matrix (16 concepts × 7 courses), assessment formats table, live projects table
  - [[INDEX]] — Programme Structure section rewritten with semester tables, credits, priorities, critical path diagram, prerequisite concept lists
- **Gaps flagged:**
  - [[ab-testing]] remains #gap — directly assessed in J2UTCS; highest remaining build priority
  - [[data-visualisation]] confirmed needed in J2DDMD — tool-dependent, build when software announced
  - Full individual course syllabus content for J2RMIM, J2ISAP, J2MISX, J2MTID still unavailable

---

### 2026-06-05 | Ingestion #013 — Naked Statistics Ch. 13 (Program Evaluation)
- **Source:** Wheelan, C. — *Naked Statistics*, Ch. 13 — Program Evaluation
- **Pages created:**
  - [[experimental-design]] — counterfactual problem; RCT as gold standard; true/quasi/natural experiment taxonomy; between/within-subjects; 9 internal validity threats (table); external validity threats; blinding; pre-registration; programme relevance
  - [[ab-testing]] — RCT applied to marketing; z-test formula for proportions; MDE definition; sample size formula n≈16p̄(1-p̄)/δ² with worked example; run duration rules; power analysis; 8 common pitfalls in detail; statistical vs. practical significance; multivariate testing
  - [[control-treatment-groups]] — definitions; 4 types of control groups; counterfactual logic; baseline equivalence; attrition (ITT analysis); contamination; non-compliance; blinding
  - [[randomization]] — why it works; simple/block/stratified/cluster methods; what it doesn't fix; digital implementation (hash-based, A/A test, sample ratio mismatch)
- **Pages updated:**
  - [[naked-statistics-wheelan]] — Ch. 13 marked ✅; all 4 experimental design pages added
  - [[research-stats-gap]] — ab-testing/experimental-design marked ✅
  - [[understanding-the-consumer]] — ab-testing updated from #gap to ✅; research gap note updated
  - [[INDEX]] — Statistics section updated; Identified Gaps cleaned and reprioritised
  - [[HOT]] — 4 new pages added; next actions updated with source requirements
- **Gaps closed:** ab-testing (Tier 3/J2UTCS ✅), experimental-design ✅, control-treatment-groups ✅, randomization ✅
- **Gaps flagged (explicit, with source notes):**
  - [[sample-size-statistical-power]] — power formula beyond Wheelan's intuition; G*Power; Cohen's d conventions — **needs a dedicated stats or methods source**
  - [[validity-and-reliability]] — construct validity, convergent/discriminant validity, reliability (Cronbach's α, test-retest) — **Saunders Ch. 5 likely the source**
  - [[quasi-experimental-design]] — natural experiments, DiD, regression discontinuity covered briefly in Ch. 13; deserve own page when relevant source available

---

### 2026-06-05 | Ingestion #014 — Saunders et al., Research Methods for Business Students (knowledge-based)
- **Source:** Saunders, Lewis & Thornhill — *Research Methods for Business Students*, Pearson (`/raw/Books/Research_Methods_for_Business_Students.pdf`)
- **PDF status:** Niet machine-leesbaar (pdftoppm ontbreekt). Pagina's gebouwd op basis van uitgebreide kennis van het boek.
- **Bronpagina aangemaakt:** [[saunders-rmb]] — volledig chapter map; alle afgeloide wiki-pagina's gelinkt
- **Concept-pagina's aangemaakt:**
  - [[validity-and-reliability]] — Tier 2 ✅ — interne/externe/construct-validiteit; content/face/criterion/convergent/discriminant validity; Cronbach's α met drempelwaarden; test-retest; inter-rater (Cohen's κ); trustworthiness criteria voor kwalitatief onderzoek; bedreigingen in marketingonderzoek
  - [[exploratory-descriptive-causal]] — Tier 2 ✅ — drie onderzoeksdoelen (Saunders: "explanatory", niet "causal"); methode-koppelingen per doel; sequentie-logica; keuzetabel op basis van onderzoeksvraag
  - [[mixed-methods-design]] — Tier 2 ✅ — mono/multi/mixed onderscheid; sequential explanatory, exploratory, convergent parallel, embedded designs; integratie-rationale; pragmatistische filosofische basis; thesis-advies
  - [[qualitative-methods]] — Tier 1 ✅ — semi-gestructureerd/diepte-interview/focusgroep/observatie/documenten; thematische analyse (6 fasen Braun & Clarke); saturatie; trustworthiness (credibility/transferability/dependability/confirmability); reflexiviteit
  - [[quantitative-methods]] — Tier 1 ✅ — operationalisation; data-collectiemethoden; analyse-workflow; veel gemaakte fouten; kwaliteitscriteria
- **Pagina's geüpdatet:**
  - [[saunders-rmb-chapter4]] — nu ondergeschikt aan [[saunders-rmb]] als hoofdbronpagina
  - [[research-stats-gap]] — alle Tier 1 en Tier 2 gaps nu ✅ (behalve sample-size-statistical-power)
  - [[INDEX]] — Research Design sectie volledig ✅; Identified Gaps opgeschoond; Sources uitgebreid
  - [[HOT]] — alle 21 actieve pagina's bijgewerkt; Next Actions bijgewerkt
- **Mijlpaal:** Alle Tier 1 gaps ✅ en alle Tier 2 gaps ✅ — behalve [[sample-size-statistical-power]] (wacht op bron)
- **Openstaande gap:** [[sample-size-statistical-power]] — vereist dedicated bron (Cohen 1988, G*Power, of statistiekhoofdstuk)

---

### 2026-06-05 | Ingestion #015 — Saunders Ch. 5 (full text pasted)
- **Source:** Saunders, Lewis & Thornhill — *Research Methods for Business Students*, Ch. 5 — Formulating the Research Design (full OCR text pasted by user)
- **Pages updated:**
  - [[validity-and-reliability]] — added "Design-Level Reliability and Validity Threats" section: Easterby-Smith's 3 reliability questions + 4 design threats (subject error, subject bias, observer error, observer bias); Robson's 7 validity threats (history, testing, instrumentation, mortality, maturation, ambiguity about causal direction, generalisability); Raimond's "how do I know?" credibility test; logic leaps framework
  - [[mixed-methods-design]] — added precise Tashakkori & Teddlie (2003) taxonomy: multi-method quantitative, multi-method qualitative, mixed method research (parallel/sequential but analysed separately), mixed model research (crosses paradigm boundary; quantitising/qualitising data); method effect argument
  - [[saunders-rmb]] — Ch. 5 status updated to full text ingested; [[cross-sectional-longitudinal]] added to chapter map
- **Pages created:**
  - [[cross-sectional-longitudinal]] — Tier 2 ✅ — snapshot vs diary distinction; cross-sectional characteristics; longitudinal types (panel, cohort, time series); Seven Up and WERS examples; adding longitudinal elements via secondary data; thesis advice
- **Gaps closed:** [[cross-sectional-longitudinal]] (Tier 2 — was #gap, now ✅)
- **Gaps remaining:** [[sample-size-statistical-power]] — still no dedicated source

---

### 2026-06-05 | Ingestion #016 — Cohen, *Statistical Power Analysis for the Behavioral Sciences* (1988)
- **Source:** Cohen, J. — *Statistical Power Analysis for the Behavioral Sciences* (2nd ed., 1988), Lawrence Erlbaum (knowledge-based; no file in /raw/)
- **Pages created:**
  - [[sample-size-statistical-power]] — ✅ The four-parameter framework (ES / n / α / power); effect size conventions for all five scales (d, r, f, f², w) with tables and marketing examples; power tables for independent t-test, paired t-test, Pearson correlation, one-way ANOVA (k=2/3/4), multiple regression (u=1/3/5/10), chi-square; 4 worked examples (campaign attitude, satisfaction-loyalty, regression, A/B conversion); G*Power workflow; sensitivity analysis (minimum detectable effect); common mistakes table; post hoc power analysis critique; Tier 1 ✅
- **Pages updated:**
  - [[research-stats-gap]] — sample-size-statistical-power marked ✅; Tier 1+2 milestone note added; Remaining Priority Actions updated
  - [[INDEX]] — sample-size-statistical-power from #gap to #complete; Identified Gaps cleaned
  - [[HOT]] — page #23 added; priority table updated
- **Milestone:** All Tier 1 and Tier 2 gaps are now ✅ — 8 Tier 1 pages, 8 Tier 2 pages complete
- **Remaining gaps (Tier 3):** [[factor-analysis]], [[cluster-analysis]], [[structural-equation-modelling]], [[thematic-analysis]], [[predictive-modelling]] — defer until course content confirms which are needed

---

*— End of log —*

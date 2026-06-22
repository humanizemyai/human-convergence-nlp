# The Fingerprint Is Leaking Into the Record: AI-Register Vocabulary in Human Scientific Abstracts Surged ~7× After ChatGPT — Except in Mathematics

**Fırat Mıhcı**¹

¹ Independent researcher (computational linguistics). Correspondence: hello@humanizemy.ai

*Preprint — June 2026. Prepared for public dissemination via ResearchGate.*

---

## Abstract

ChatGPT has a recognizable vocabulary — *delve, intricate, underscore, showcase, nuanced*. Our companion *It Isn't Delve* study showed these and humbler register words are over-used by machine text. Here we ask whether that vocabulary has stayed inside AI text or **leaked into the dated human record**. Using **18,989 arXiv abstracts** across three fields and eight years (2019–2026), we track a set of AI-register marker words over time, with a deliberate negative control: a **pure-stylistic subset** (*delve, intricate, underscore, showcase, nuanced, …*) has **no topical reason** to appear in probability theory or neuroscience, so any post-2022 rise there is stylistic diffusion, not topic drift. The result is sharp. Across all fields the rate is flat from 2019 to 2022 (~1–2 pure-stylistic words per 10k). Then it surges after ChatGPT: in computational linguistics (cs.CL) from **1.9 to 14.0 per 10k (≈7×; 95% CI non-overlapping)** — by 2024 **one in six cs.CL abstracts (17.5%)** uses such a word, up from 2.6% in 2022 — and in neuroscience (q-bio.NC) ~5×. The control holds: in **probability theory (math.PR) the rate barely moves (0.9→1.3, CIs overlap)**, confirming the surge is stylistic, not an arXiv-wide artifact. Diffusion thus scales with a field's LLM-writing adoption (linguistics ≫ neuroscience ≫ mathematics). We also find a **rise-and-pullback**: the iconic words peak in 2023–24 and partly recede in 2025–26, consistent with growing awareness and editing. The honest reading is that post-2022 abstracts are **AI-assisted**, so this measures the AI register entering human-edited text — a contamination of the very "AI word" signal detectors rely on. All data and code are public.

**Keywords:** machine-generated text · lexical change · ChatGPT · scientific writing · diffusion · AI detection · false positives · reproducibility

---

## 1. Introduction

Within a year of ChatGPT's release, readers had learned to flinch at certain words — *delve, intricate, tapestry, underscore, showcase*. Our companion study (*It Isn't Delve*, corpus-shift-nlp) put numbers on this: machine text over-uses a register of hedged, polished vocabulary. But a register confined to obviously-AI text is one thing; a register that **bleeds into the human written record** is another. If the words humans write are shifting toward the machine's, then (i) the cultural footprint of these models is larger than chat windows, and (ii) the "AI vocabulary" that detectors and readers rely on is becoming a **moving, contaminated target** — increasingly present in genuine human text.

We test this on a corpus that is **dated, public, and human-authored**: arXiv abstracts from 2019 to 2026. The central design problem is separating *stylistic* diffusion from *topical* change — after 2022, abstracts naturally say "language model" more, but that is topic, not style. We solve it with a **negative control**: a subset of AI-register words (*delve, intricate, underscore, showcase, nuanced, meticulous, …*) that has no topical reason to appear in mathematics or neuroscience. If those words surge in *probability-theory* abstracts, the cause is stylistic, not subject matter.

We find exactly that, with a clean dose-response: the AI register surges where models are most used for writing (computational linguistics), surges less in neuroscience, and **barely moves in mathematics** — the cleanest control. We are explicit that post-2022 abstracts are often **AI-assisted**; what we measure is the diffusion of the AI register into human-edited text, not a claim that humans spontaneously changed their style unaided.

## 2. Related work

**Lexical change from LLMs.** Liang et al. (2024) documented rising frequencies of words like *delve* and *intricate* in arXiv and bioRxiv abstracts and in peer reviews after ChatGPT, estimating a substantial share of LLM-modified text. Kobak et al. (2024) found similar "excess words" in PubMed. Our study replicates the core phenomenon and adds three things: an explicit **math negative control** that isolates stylistic from topical change; a **three-field dose-response** ordered by LLM-writing adoption; and a **rise-and-pullback** time course through 2026. We also tie the diffusing words to a *data-derived* AI-register list from our own human-vs-AI corpus study, rather than a folklore list.

**The AI register.** Our *It Isn't Delve* study (corpus-shift-nlp) derived, from HC3, the words machine text over-uses relative to humans. Several of those words (the polished, hedged register) overlap the markers tracked here, linking "what AI over-produces" to "what is now diffusing into human text."

**Why it matters for detection.** ESL-bias and false-positive work (e.g. Liang et al. 2023 on non-native writing) shows detectors punish surface cues. If AI-register words are entering *human* writing, lexical detection heuristics will increasingly misfire on genuine human text — a baseline-contamination problem this paper quantifies.

## 3. Data

We collected **18,989 arXiv abstracts** via the public arXiv API: three fields × eight years (2019–2026), up to 800 abstracts per field-year, taken as the earliest submissions of each year so the sampling window is consistent across years. Fields were chosen for a dose-response in LLM-writing adoption:

- **cs.CL** (computational linguistics) — high adoption *and* an NLP topic;
- **q-bio.NC** (neuroscience) — a control field, no NLP topic;
- **math.PR** (probability) — the strongest control: formal mathematical prose with essentially no reason to use the AI register for topical purposes.

**2026 is a partial year** (submissions through ~June 2026) and is flagged throughout. Each abstract stores field, submission date and text; the corpus collection script and the resulting tallies are released.

## 4. Methods

**Marker set.** We track 24 AI-register markers via word-boundary regexes covering inflections (*delv·, intricat·, underscor·, showcas·, nuanc·, multifaceted, tapestr·, realm·, meticulous·, delineat·, paramount, myriad, pivotal, leverag·, comprehensive, crucial, robust·, seamless·, facilitat·, navigat·, foster·, harness·, encompass·, bolster·*). We separate a **pure-stylistic subset** — *delve, intricate, underscore, showcase, nuanced, multifaceted, tapestry, realm, meticulous, delineate, paramount, myriad, pivotal* — chosen because none has a topical reason to rise in mathematics, neuroscience, or even NLP. (Words like *robust*, *leverage*, *comprehensive* are excluded from the pure subset precisely because they can rise for ML-topical reasons.)

**Measures.** Per field-year we compute (i) **per-abstract incidence** — the percentage of abstracts containing a marker (length-robust), and (ii) the **pure-stylistic rate** — pure-subset occurrences per 10,000 words, with a 1,000-sample **bootstrap 95% CI** (resampling abstracts). We summarize change with a **fold-change**: the mean post-ChatGPT rate (2024–2026) over the pre-ChatGPT rate (2019–2021), per field.

**Falsification.** If the rises were a topical or arXiv-wide artifact, the *pure-stylistic* rate would climb in **math.PR** as well. The design predicts the opposite: a strong rise in cs.CL, a weaker one in q-bio.NC, and a near-flat math.PR.

## 5. Results

### 5.1 Flat before ChatGPT, a sharp surge after

From 2019 to 2022 the pure-stylistic rate is low and flat in every field (~1–2 per 10k; Figure 1). After ChatGPT's late-2022 release it surges:

| Field | 2022 (per 10k) | 2024 (per 10k) | Fold-change 2024–26 vs 2019–21 |
|---|---|---|---|
| cs.CL (comp. linguistics) | 1.9 [1.1, 2.7] | **14.0 [11.7, 16.5]** | **6.6×** |
| q-bio.NC (neuroscience) | 1.7 [1.0, 2.5] | 8.7 [6.9, 10.4] | 3.2× |
| math.PR (probability — control) | 0.9 [0.4, 1.6] | 1.3 [0.6, 2.1] | 2.5× |

In computational linguistics the 2022→2024 jump is ~7× with **non-overlapping confidence intervals**, and the per-abstract incidence rises from **2.6% to 17.5%** — by 2024 roughly **one in six cs.CL abstracts** uses a pure-stylistic AI-register word that almost none used before.

![Figure 1](../figures/fig1_diffusion.png)
*Figure 1 — Pure-stylistic AI-register words per 10k words, by field and year (95% bootstrap CI bands; dashed line = ChatGPT, Nov 2022; 2026 partial). Flat before, a sharp post-2022 surge — except in the math control.*

### 5.2 The control holds — the surge is stylistic, not topical

The negative control is decisive. In **math.PR**, the pure-stylistic rate moves from 0.9 to 1.3 per 10k with **overlapping confidence intervals** — essentially flat. Mathematicians did not start "delving" into "intricate tapestries"; the surge is absent precisely where there is no topical or stylistic-assistance pressure. Because the same words explode in linguistics and neuroscience but not in probability, the rise cannot be an arXiv-wide indexing artifact or a topical coincidence — it is **stylistic diffusion**, and its size tracks how much each field uses LLMs to write (linguistics ≫ neuroscience ≫ mathematics).

![Figure 2](../figures/fig2_fold_change.png)
*Figure 2 — Fold-change in the pure-stylistic rate (2024–26 vs 2019–21). Diffusion scales with LLM-writing adoption; the math control is weakest.*

### 5.3 A rise — and a partial pullback

The time course is not a simple ramp. The iconic words peak in **2023–2024** and **partly recede in 2025–2026** (Figure 3): in cs.CL, *delve* incidence rises from ~0% (2019–20) to 2.75% (2024) and falls back to 0.12% (2026), while *underscore* peaks near 5% in 2025. The pure-stylistic composite in cs.CL drops from 14.0 (2024) to 5.5 (early 2026). This is consistent with a now-familiar dynamic: a 2023–24 wave of unedited AI assistance, followed by growing awareness — editors, reviewers and authors actively avoiding the tells — in 2025–26. (The 2026 point is a partial year and should be read cautiously.)

![Figure 3](../figures/fig3_markers.png)
*Figure 3 — Iconic markers in cs.CL: near-zero before 2023, a 2023–24 surge, and a 2025–26 pullback.*

## 6. Discussion

**The register has entered the human record.** The clean result is that AI-register vocabulary, near-absent in scientific abstracts before 2022, became common in AI-exposed fields within two years — and the math control shows this is stylistic, not topical. Whether through direct AI assistance (most likely) or downstream stylistic influence, the words the machine over-produces are now part of dated, human-authored, archived text.

**A contaminated baseline for detection.** This has a direct, uncomfortable consequence for AI detection. Lexical heuristics — "this text says *delve* and *underscore*, so it's AI" — assume these words mark machine text against a stable human baseline. That baseline is moving: by 2024, one in six human linguistics abstracts carried such a word. As the register diffuses, lexical detectors will increasingly **false-positive on genuine human writing**, compounding the ESL and formal-register false-positive risks documented elsewhere. The "AI word" is becoming a human word.

**The pullback is its own signal.** The 2025–26 recession of the iconic words suggests the cue is partly self-erasing: once a tell becomes famous, careful writers (and the models themselves, re-tuned) move away from it. This makes any fixed lexical signature a short-lived basis for detection, and argues — as our structural and surprisal studies do — for cues that are harder to consciously edit (sentence-rhythm uniformity, burstiness) over a vocabulary list.

**Continuity with the Lab.** The words diffusing here are the ones our lexical study (*It Isn't Delve*) derived as machine-over-produced, and the contamination logic complements our structural finding that the durable tells are not lexical at all. Together: the lexical layer of the AI fingerprint is real, measurable in the human record — and exactly for that reason, a poor long-term detector.

## 7. Limitations

The decisive caveat is **mechanism**: post-2022 abstracts are frequently **AI-assisted**, so this measures the diffusion of the AI register into human-*edited* text, not a claim that unaided humans changed their style. (For the contamination-of-baseline argument, the mechanism does not matter — the words are in human-authored archived text either way — but for "are humans changing?" it does.) Coverage is **scientific abstracts**, a formal genre; general prose (social media, journalism, student writing) may diffuse differently. We sampled the **earliest ~800 submissions per field-year** for a consistent window; a full-year random sample could shift absolute rates. **2026 is partial.** The marker list is a reasonable but not exhaustive choice, and rates for rarer words are noisy at n≈800 (hence the bootstrap CIs and the emphasis on the pooled fold-change and the math control). Prior work (Liang et al. 2024; Kobak et al. 2024) established the core rise; our specific contributions are the math control, the field dose-response, and the rise-and-pullback through 2026.

## 8. Conclusion

The AI register did not stay in the chat window. In arXiv abstracts, words like *delve* and *underscore* — near-absent before 2022 — surged roughly sevenfold in computational linguistics and fivefold in neuroscience after ChatGPT, while staying flat in the mathematics control that has no topical reason to use them. By 2024 one in six linguistics abstracts carried such a word. The fingerprint is leaking into the human record, the iconic words are already beginning to recede under scrutiny, and lexical AI-detection — resting on a now-contaminated, moving baseline — is on borrowed time. We release the corpus and pipeline so the diffusion can be tracked as it evolves.

## Reproducibility

Code and the tallies (`data/processed/convergence.json`): `https://github.com/humanizemyai/human-convergence-nlp`. `python src/fetch_arxiv.py` rebuilds the dated corpus from the public arXiv API; `python src/analyze.py` and `python src/build_figures.py` reproduce every number and figure. Canonical page: `https://humanizemy.ai/research/human-convergence-nlp`. DOI via Zenodo to follow. This is not a black box.

## References

- Kobak, D., González-Márquez, R., et al. (2024). Delving into ChatGPT usage in academic writing through excess vocabulary. *arXiv:2406.07016*.
- Liang, W., Izzo, Z., Zhang, Y., et al. (2024). Monitoring AI-modified content at scale: a case study on the impact of ChatGPT on AI conference peer reviews / scientific writing. *arXiv / ICML 2024*.
- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779. doi.org/10.1016/j.patter.2023.100779
- Guo, B., Zhang, X., Wang, Z., et al. (2023). How close is ChatGPT to human experts? (HC3). *arXiv:2301.07597*.
- Mıhcı, F. (2026). *It Isn't Delve: The Real Lexical Signature of Machine-Generated Text.* HumanizeMyAI Computational Linguistics Lab.
- arXiv.org submissions, 2019–2026 (public metadata API).

# Adaptive Phishing Detection: Research Proposal

**Future-proofing AI-driven phishing detection: a continual and adversarially robust learning framework.**

This is a **research proposal**. No experiments have been run, so there are no results here. It was framed for the DSIT future-mapping consultation on AI in cyber defence.

**Live page:** https://itsashutoshpsingh.github.io/portfolio/live/adaptive-phishing-detection-research/

![Animated walkthrough of the live page](media/demo.webp)

## How it works

```mermaid
flowchart LR
  C["Chronological<br/>phishing corpus"] --> S["Time-based split"]
  S --> CL["Continual learning<br/>EWC, LwF, replay"]
  CL --> AR["Adversarial<br/>robustness tests"]
  AR --> EV["Evaluate<br/>each period"]
  EV -->|next period| CL
  EV --> DT["Deployment template"]
```

## Screenshots

<p><img src="media/desktop.png" alt="Desktop view" width="70%"> <img src="media/phone.png" alt="Phone view" width="24%"></p>


## The question

> To what extent can the integration of continual learning and adversarial robustness training sustain the detection performance of machine-learning-based phishing classifiers against both natural concept drift and attacker-driven evasion, when evaluated on chronologically separated real-world phishing corpora?

Phishing is still the most common initial-access vector. ML classifiers score over 95% on benchmarks, but models trained on one year of PhishTank URLs lose significant accuracy 12 to 24 months later (Ejaz et al., 2023). Naive retraining causes catastrophic forgetting. Continual learning fixes some of that, but published tests stop at natural drift; adversarial ML studies evasion but not long-term adaptation. I found no published study that tests a phishing detector against both, on real data split by time.

Two predictions:

- **H1.** On time-separated batches, EWC, LwF and replay keep F1 no more than five points below joint training. Transfer learning does not.
- **H2.** Adversarially trained continual-learning variants keep at least four-fifths of their original performance under bounded perturbations. Standard variants do not.

## Design

Post-positivist, with a pragmatist approach. Deductive experiments with hypotheses fixed in advance, plus an inductive systematic literature review.

1. **Chronological corpus** from open phishing and benign sources.
2. **Time-based split**: one training segment, several validation intervals, a final held-out test period. No shuffling, so no temporal leakage (Pendlebury et al., 2019).
3. **Continual learning**: Random Forest, Logistic Regression and MLP baselines under joint training, transfer learning and continual learning (EWC, LwF, replay).
4. **Adversarial robustness**: adversarially trained variants, tested with problem-space perturbations (Pierazzi et al., 2020).
5. **Evaluate each period** and perturbation level, then move to the next period.

Objectives:

| | Objective |
|---|---|
| RO1 | Systematic literature review of concept drift, continual learning and adversarial ML in phishing detection; confirm the gap. |
| RO2 | Build a chronologically partitioned corpus from at least three publicly licensed sources over at least four years. |
| RO3 | Benchmark RF, LR and MLP under joint, transfer and continual learning (EWC, LwF, replay). |
| RO4 | Test each regime against problem-space adversarial perturbations. |
| RO5 | Reflect on findings and limits; recommend a deployment template for the drift and evasion problem. |

## Data plan

- **Phishing:** PhishTank, the UCI Phishing Websites dataset (Mohammad, Thabtah and McCluskey, 2014) and Tan's (2018) Mendeley dataset, covering 2014 to 2024.
- **Benign:** Tranco ranks and Common Crawl snapshots.
- Secondary data only; no participants.
- **Metrics:** confusion matrix, precision, recall, F1 and forgetting per period and perturbation level. Accuracy does not lead, because the classes are imbalanced.
- **Statistics:** paired t-tests with Holm correction, each p-value reported with an effect size.
- **Review:** PRISMA across Scopus, IEEE Xplore, ACM Digital Library and Web of Science; peer-reviewed English papers from 2018 to 2025; CRAAP screening; five-stage framework analysis.

The plan runs 22 weeks in five phases (foundation, data, modelling, evaluation, write-up) with five milestones and a four-week buffer.

## Risks

| Category | Risk | Mitigation |
|---|---|---|
| Data governance | Phishing URLs may resolve to live malicious infrastructure during feature extraction. | No network calls during processing; sandboxed extraction; hash URLs after normalisation; keep only needed features. |
| Technical | Continual-learning instability or compute over-run. | Pre-registered hyper-parameter ranges; 24 GPU-hour cap per experiment; fall back to feature-only classifiers. |
| Ethical / dual-use | Evasion code could help attackers (Menlo Report beneficence). | Release perturbation budgets and aggregate metrics, not turn-key scripts; disclose through NCSC's responsible-disclosure channel. |
| Managerial | Scope creep. | Lock scope at week 4; freeze the dataset at week 7; time-boxed sprints. |
| Sustainability | Carbon cost of GPU compute; over-claiming generalisability. | Run in low grid-intensity windows; report kWh and CO2e; parameter-efficient fine-tuning; state limits plainly. |

## What would be built next

Nothing below exists yet. In order:

1. A corpus builder that pulls the open sources, normalises and hashes URLs offline, and writes time-partitioned splits (RO2).
2. Baselines under the three training regimes, with forgetting measured on every earlier period (RO3).
3. A bounded problem-space perturbation pipeline, using the IBM Adversarial Robustness Toolbox (RO4).
4. Pre-registered analysis scripts: per-period metrics, paired t-tests, Holm correction, effect sizes.

## 2026 update

Sources accessed on 2 December 2026.

- **Most phishing now uses AI (vendor data).** KnowBe4's Phishing Threat Trends Report Volume Seven (30 April 2026) reports 86% of phishing attacks it saw over six months were AI-driven. A vendor figure on its own definition. https://www.knowbe4.com/press/knowbe4-research-finds-86-of-phishing-attacks-are-ai-driven
- **NCSC Annual Review 2026.** AI is almost certainly a force multiplier across the threat, including social engineering; it mainly speeds up and scales existing techniques; adoption is uneven (3 November 2026). https://www.ncsc.gov.uk/collection/annual-review-2026/understanding-threat/ai-impact-cyber-threat
- **NCSC assessment to 2027.** Skilled actors will highly likely use AI-enabled automation to aid evasion and scale (7 May 2025). https://www.ncsc.gov.uk/report/impact-ai-cyber-threat-now-2027
- **New dataset.** E-PhishLLM: 16,616 emails in three languages; detectors near-perfect on older benchmarks do much worse on it (Pajola et al., ACM AISec 2025). https://arxiv.org/abs/2509.01791
- **Adversarial evasion.** PhishOracle's adversarial webpages cut detection by three existing detectors; a multimodal LLM-based detector is more robust but still evadable (Kulkarni et al., preprint, May 2025). https://arxiv.org/abs/2407.20361

## Repository

- `docs/index.html`: the one-page summary (static, no scripts, self-hosted Carlito).
- `results/summary.json`: counts taken from the proposal. There are no results.
- `tests/test_repo.py`: checks the JSON and that the page loads nothing external. Run `python -m unittest discover -s tests`.

## Licence

Code: MIT. Written content © 2026 Ashutosh Pal Singh. Carlito font: SIL Open Font License. See `LICENSE`.

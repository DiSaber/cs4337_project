# Course deliverables checklist

This tracks what the course needs (FR-001–036), who owns each item, its status and
the evidence. "Done" means repository work with evidence; uploads, messages and
access changes are student actions and stay pending until someone does them and
records proof here. Last updated 2026-12-02.

**Required requirements satisfied: 32 / 36.** This counts requirements, not effort or
grading credit. Optional FR-037–039 are tracked separately and never count toward
the total.

## Team, roles and submitter

| GitHub account | Name | Role(s) |
| --- | --- | --- |
| DiSaber | Marc Benamou | Training |
| Axrtx | Angus Thomas | Report |
| aaronsisourath | Aaron Sisourath | Training & Slides |

- Report submitter (one person uploads for the team): **Marc Benamou** (DiSaber)
- Names and roles must also appear on the report's front page (FR-027).

## Deadlines

| Item | Date | Source | Status |
| --- | --- | --- | --- |
| Report PDF upload | December 2, 2026, 11:59 p.m. (displayed) | Saved `Submit-ProjectReport.htm` | Timezone not established; check Canvas before relying on it |
| Presentation slides and video (YouTube link in Canvas comments) | November 25, 2026 | Team (Marc Benamou, 2026-11-12); Canvas presentation assignment text | Canvas text prints "November 25, 2025" (likely a stale year) and says "no extensions"; confirm in Canvas |
| Top 10 audience responses | Not given | Presentation rubric | Feedback finished; no questions received |

## Links and access

| Item | Value | Status |
| --- | --- | --- |
| Code repository | https://github.com/DiSaber/cs4337_project (public) | Available; instructor access needs no invite while public |
| Notebook | `notebooks/t015_baseline_colab.ipynb` in the repository | Shared through the repository; no private Colab copy is required by the code |
| Large artifacts | Linux desktop `artifacts/` and Drive `MyDrive/cs4337/runs/` | Not public; retrieval steps in `docs/usage.md` |

**Unresolved hosting/account conflict (FR-032).** The project rubric names
`git.txstate.edu` or Google Colab with collaborator IDs `k-b459` / `k_b459`. The report
assignment names GitHub account `keshavsbhandari`. Both mention private Colab sharing
with `keshav.s.bhandari@gmail.com`. Ask the instructor which platform and account to
use before granting access or submitting links. A public GitHub repository may already
be acceptable, but that is not confirmed.

## Required requirements (FR-001–036)

Status: **done** (evidence exists), **partial**, **pending** (not started or a student
action not yet done).

| FR | Topic | Owner | Status | Evidence |
| --- | --- | --- | --- | --- |
| 001 | Setup instructions from a fresh checkout | D1 | done | `docs/usage.md`, `docs/colab-setup.md`; Colab fresh-setup check in `results/experiments.md` |
| 002 | Cited, identified, automated assets | D1 | done | `configs/assets.yaml`, `docs/references.md`, `assets sync` |
| 003 | Reuse and corrupt-asset detection | D1 | done | Repeat sync reuse in `results/experiments.md` |
| 004 | Large data and credentials outside Git | D1 | done | `.gitignore`, Syncthing ignore rules |
| 005 | BDD100K with recorded version and subset | D2 | done | `bdd-subset-v2` profile; label release documented in `docs/references.md` |
| 006 | Car, pedestrian, traffic light mapping | D2 | done | `configs/data/bdd-subset.yaml`, profile class mapping |
| 007 | Integrity checks with counts and reasons | D2 | done | D2 entry in `results/experiments.md` |
| 008 | Fixed partitions, no sequence crossing | D2 | done | Session-disjoint v2 partitions, zero-overlap check |
| 009 | Preprocessing and augmentation recorded | D2/D3 | done | Profile rules; `configs/train/baseline.yaml` augmentation |
| 010 | Repeatable manifests and integrity | D2 | done | Manifest hashes repeated on Colab |
| 011 | Trained baseline with history | D3 | done | `baseline-01` (20 epochs, T4) |
| 012 | Complete run records | D3 | done | `baseline-01/run.json`; audit accepted |
| 013 | Train/val-only selection; smoke labeled | D3 | done | Smoke runs labeled `smoke`; test never passed to training |
| 014 | Completion status and loading | D3 | done | `docs/usage.md` training section |
| 015 | Inference on new images and prerecorded video | D4 | **partial** | Images done (`baseline-samples-01`); real-video demo deferred to the optional dashcam study by Marc Benamou (2026-11-11). Video code shown only with a slideshow and a truncated AVI |
| 016 | Inference records and empty results | D4 | done | `infer` `run.json`; empty gray-image result |
| 017 | Clear failures for bad inputs | D4 | done | Corrupt, unsupported and truncated-video runs |
| 018 | Aggregate and per-class metrics | D5 | done | `baseline-val-02/metrics.json` |
| 019 | AP50, AP50:95, matching rule, hand check | D5 | done | Hand count confirmed (`smoke-val-01/review/`) |
| 020 | Results tied to model, partition, config | D5 | done | `metrics.json` identities |
| 021 | Speed claims with conditions | D5 | done | Timing block: CPU, 640, batch 1, stages, warm-up, 100 samples |
| 022 | Success/failure examples and limits | D5 | done | `baseline-val-02/examples/`; limits in `docs/usage.md` |
| 023 | One bounded candidate on validation | D6 | done | `results/comparison.md` |
| 024 | Declared rule, selection frozen before test | D6 | done | `results/selected.yaml` (2026-11-11T22:06:12Z) |
| 025 | Final held-out result preserved | D6 | done | `final-01`: test AP50 0.526, AP50:95 0.236; `results/experiments.md` |
| 026 | Three-page PDF with required sections | D7 | done | `docs/report/report.pdf`: all required sections; 4 pages by team decision (Canvas gives both "maximum three" and "3–5") |
| 027 | Names/roles on front page; citations; links | D7 | done | Front page has names, roles, repository and notebook links; 9 references |
| 028 | Own-words report; AI-use log | D7 | done | Prose by the students; AI did layout, figures, spelling and references only (`docs/ai-use-log.md`) |
| 029 | Commented code and README instructions; >= 60% tracked honestly | D7 | partial | README and `docs/usage.md` current through D6; final review is T030 |
| 030 | This checklist | D7 | done | This file |
| 031 | One team member uploads the PDF on time | D7 | pending | Student action |
| 032 | Hosting/account conflict resolved with instructor | D7 | pending | See above; student action |
| 033 | 5–10 minute presentation recording | D8 | done | Recorded by the team ([YouTube](https://www.youtube.com/watch?v=FODRa3Ud6s8)); deck `docs/presentation/slides.pptx` |
| 034 | Readable slides, audible speech, rehearsal review | D8 | done | Team review before upload (reported by Marc Benamou, 2026-12-02) |
| 035 | Slides in Canvas, Unlisted YouTube link, incognito test | D8 | done | Uploaded with the link in Canvas comments (reported by Marc Benamou, 2026-12-02) |
| 036 | Top 10 audience questions answered | D8 | done | Peer feedback finished; the team received no questions to answer (reported by Marc Benamou, 2026-12-02) |

Count: done 25 (001–014, 016–025, 030), partial 3 (015, 028, 029), pending 8 (026,
027, 031–036); 25 + 3 + 8 = 36.

## Optional (FR-037–039, D9)

| FR | Topic | Status |
| --- | --- | --- |
| 037 | Team-captured dashcam footage test | not started; now also carries the deferred FR-015 video demo |
| 038 | Observations kept separate from measured accuracy | not started |
| 039 | Optional, never blocking | respected |

## Submission evidence

Record each student action here with date, who did it and proof (receipt, link,
screenshot location):

- Report upload: _pending_
- Instructor access confirmation: _pending_
- Slides upload: done by the team (reported by Marc Benamou, 2026-12-02)
- YouTube link in comments and incognito playback check: done; link
  https://www.youtube.com/watch?v=FODRa3Ud6s8 (reported by Marc Benamou, 2026-12-02)
- Top 10 responses: feedback period finished with no questions received, so none were
  answered (reported by Marc Benamou, 2026-12-02)

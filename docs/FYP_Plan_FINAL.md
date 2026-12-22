# Two-Week Implementation Plan (Final Version)

5–6 hours a day, 4 AI assistants in parallel (a 5th is optional). Use this together with `FYP_SRS_FINAL.md`.

**Dates:** write your Day 1 here: ________. Day 14 is 13 days later. If Day 1 is 23 December, Day 14 is 5 January. Confirm your exact submission date with your supervisor; if it is one month after 16 December (about 16 January), that leaves roughly 10 days of buffer. The plan is a target, not a guarantee: free GPUs and real bugs will cost time.

---

## 1. The lanes

| Lane | Job | Owns these files only |
|---|---|---|
| **AI-1** | LULC pipeline | `common/`, `lulc/` |
| **AI-2** | Change detection pipeline | `change/` |
| **AI-3** | Inference module, web app, `requirements.txt`, clean-install test | `app/`, `requirements.txt` |
| **AI-4** | Report, literature, dataset licences and provenance, README, model cards, diagrams, slides | `report/`, `README.md` |
| **AI-5** (optional) | Code reviewer: finds bugs, data leakage, metric errors | writes no files |
| **You** | Run code, commit, merge, verify, understand | everything |

Give your strongest coding model to AI-2, because change detection is the hardest part.

**Rules for every lane:** do not edit another lane's files, do not change the contract yourself, do not invent results, and always return a smoke test with exact run instructions.

## 2. Interface contract (paste into every coding chat)

```
Repo layout
  common/seed.py, common/checkpoint.py
  configs/lulc.yaml, configs/change.yaml      (train.py reads these)
  lulc/data.py, model.py, train.py, evaluate.py
  change/data.py, model.py, train.py, evaluate.py
  notebooks/   thin Kaggle notebooks that clone the repo and call the scripts
  app/inference.py, app/streamlit_app.py, app/examples/
  splits/  weights/  results/<run_id>/  report/  requirements.txt  README.md

Common (written by AI-1)
  set_seed(seed=42)
  save_checkpoint(path, model, meta: dict)
  load_checkpoint(path) -> dict

Models
  lulc.model.build_lulc_model(name, num_classes=10, pretrained=True)
      name: "resnet50" | "efficientnet_b3"; returns logits (B,10)
  change.model.build_change_model(name, pretrained=True)
      name: "early_fusion" | "siamese_diff"
      forward(img_a, img_b) -> logits (B,1,H,W)

Checkpoint keys
  model_name, state_dict, class_names, mean, std, img_size, threshold, val_metrics
  ("threshold" is None for LULC)

App functions (app/inference.py)
  predict_lulc(image: PIL.Image) -> list[tuple[str, float]]   # top 3
  predict_change(before: PIL.Image, after: PIL.Image)
      -> (prob_map: np.ndarray HxW, mask: np.ndarray HxW, changed_percent: float)

Outputs of every run (results/<run_id>/)
  config.json (copy of the yaml used), history.csv, metrics.json, figures as PNG,
  predictions (CSV for LULC, mask PNGs for change)
  plus one row added to results/experiment_log.csv (see section 6)

Preprocessing
  RGB, ImageNet mean/std. LULC resized to 224. Change tiles of 256.

Run ids: L1, L2, C1, C2, C3
```

## 3. Starting prompts

Attach the SRS file and paste the contract with each one.

**AI-1 (LULC)**
> You own `common/` and `lulc/` only. Implement the LULC requirements (FR-01 to FR-03, FR-10 to FR-14, FR-30) in PyTorch for a Kaggle T4 notebook, following the contract exactly. Include mixed precision, checkpoint resume, and a `--smoke` flag that runs 1 epoch on 500 images. Start with a data audit (FR-04, FR-05) and show me the checks. Give complete files, then the exact notebook cells to run them. Explain the important choices simply so I can defend them in my viva.

**AI-2 (Change detection)**
> You own `change/` only. Implement FR-02, FR-03, FR-20 to FR-25, FR-31 and FR-32 on LEVIR-CD 256×256 tiles using PyTorch and segmentation-models-pytorch, following the contract. Pin library versions. Compute F1 and IoU from pixel counts over the whole split. Start with a ResNet-18 encoder and keep the model simple; no attention modules. Include mixed precision, checkpoint resume, a `--smoke` flag and an `--overfit8` flag. Do the data audit first, including 20 before/after/mask overlays. Import seed and checkpoint functions from `common/`.

**AI-3 (App)**
> You own `app/` only. Build `inference.py` and a Streamlit app for FR-40 to FR-45 and NFR-03/04, following the contract. Until real checkpoints exist, use randomly initialised models from the build functions, or stubs. Use CPU-only PyTorch and cache model loading. Also write `requirements.txt` with pinned versions and a clean-install test.

**AI-4 (Report)**
> You own `report/` only. Using the SRS, prepare the report outline in university FYP style, then draft Introduction, Literature Review and Methodology. For every paper give title, authors, year and DOI or link so I can verify it. Also verify dataset licences and sources, and prepare the README and short model cards. Never invent results or citations; write [RESULT PENDING] where numbers are missing.

**AI-5 (Reviewer, optional)**
> Review this code against the SRS and contract. Look for data leakage, mask value errors, wrong metric computation, augmentation applied to validation/test, and threshold tuning on test data. List problems by severity.

## 4. Day-by-day plan

| Day | Date | AI-1 (LULC) | AI-2 (Change) | AI-3 (App) | AI-4 (Report) | Done when |
|---|---|---|---|---|---|---|
| 1 | Day 1 | `common/`, EuroSAT download and audit | LEVIR-CD download and audit | App skeleton | Outline, licences | Accounts ready, GPU tested, repo pushed, both downloads started, supervisor messaged |
| 2 | Day 2 | Models, training loop | Both models, loss | Upload and display UI | Introduction | **Both datasets verified**, 20 overlays checked, both smoke tests run |
| 3 | Day 3 | **Run L1** | Overfit 8 pairs | LULC inference | Literature review | L1 done; overfit F1 above 0.9 |
| 4 | Day 4 | **Run L2** | **Run C1** | Change inference, tiling | Literature review (verify papers) | L2 and C1 saved |
| 5 | Day 5 | Evaluation, confusion matrices | **Run C2** | Overlay, changed % | Methodology | C2 saved |
| 6 | Day 6 | Comparison table (size, speed) | **Run C3** | Input validation | Methodology, diagrams | C3 saved |
| 7 | Day 7 | **Checkpoint day:** review all 5 runs, fix failures | | Connect real weights | Requirements and design chapters | All minimum targets checked; progress message sent to supervisor |
| 8 | Day 8 | Grad-CAM (optional) | 10+ qualitative scenes | Example images, limitations text | Experiment setup | Test results and figures complete |
| 9 | Day 9 | One improvement only if needed | One improvement only if needed | Local end-to-end testing | Results tables | Final models frozen |
| 10 | Day 10 | Pakistan patch check | Failure analysis | **Deploy** to Streamlit Cloud | Results chapter | Public app link works |
| 11 | Day 11 | Fresh notebook rerun (LULC eval) | Fresh notebook rerun (change eval) | Bug fixes | Discussion, limitations | Metrics reproduce |
| 12 | Day 12 | Docstrings, notebook cleanup | Docstrings, notebook cleanup | README, screenshots | Abstract, conclusion | Repo is presentable |
| 13 | Day 13 | Viva questions on LULC | Viva questions on change detection | Demo video | Slides | Full report draft |
| 14 | Day 14 | Final review | Final review | Final review | Proofread, format | Full report draft sent to supervisor; checkpoints backed up in two places |

## 5. Your daily routine (5–6 hours)

1. **30 min:** check yesterday's runs, pick one measurable goal for today.
2. **2.5 h:** protected deep work: get code from the AI chats, run it, send errors (pasted in full) back to the same chat.
3. **1 h:** merge, run the smoke tests, commit.
4. **1 h:** report writing, using only real logs and numbers.
5. **30 min:** update the experiment log, back up checkpoints, and explain today's code in your own words. Write it down; this is your viva preparation.

Start long training runs first, with Kaggle **Save & Run All**, and work on other lanes while they run. Stop idle GPU sessions, since they use your quota.

## 6. Merging rules

- Each AI edits only its own folder and returns **complete files**, not fragments.
- If an AI wants to change the contract, you decide, then tell every chat.
- Never merge code you have not run yourself in your Kaggle or Colab environment.
- Never ask an AI to estimate or invent results. Paste the real logs and ask it to interpret them.
- Keep `results/experiment_log.csv` with one row per run: run id, date, model, split, image size, batch size, learning rate, epochs, best validation score, test score, checkpoint path.
- Commit after every working step: `git commit -m "change: add siamese model"`.
- Integrate early: Day 2 (imports work), Day 7 (real weights in app), Day 10 (deployed).
- Integration test: fresh clone, install `requirements.txt`, run one LULC and one change example.
- When a chat gets long or confused, start a new one with the SRS, contract, current file and error.

## 7. Day 1 checklist

1. Send your supervisor this message:
   > Sir, I plan to focus Project 2 on training and evaluating the LULC and change detection models, with a web application instead of the Android app and TFLite export. I have also corrected the change detection input (LEVIR-CD is RGB) and the IoU target. May I proceed with this revised scope?
2. Create a Kaggle account and verify your phone (needed for GPU). In the notebook settings, turn on a T4 GPU and turn Internet on. Run `torch.cuda.is_available()` and note the GPU model.
3. Create a public GitHub repository with the folder layout.
4. Start downloading EuroSAT and LEVIR-CD now; downloads and checks are on the critical path.
5. Start the four chats with the prompts above.

**First milestone:** by the end of Day 2, both datasets are downloaded and checked, you understand their structure, and the GPU works. Then build the smallest working training pipeline for each task.

Do not wait for the reply to start the data loaders; both datasets are needed either way.

## 8. If you fall behind

Cut in this order: Grad-CAM, Pakistan patch check, C3, public deployment (run the demo locally or use an inference notebook), then L1. Never cut proper test evaluation or the report.

If change detection is still not working on Day 8, stop experimenting: keep the simple Siamese model with BCE loss and report its honest results and failure cases.

## 9. After Day 14 (your buffer)

| Days | Use |
|---|---|
| 15–18 | Fix only high-impact bugs; one controlled improvement per task; final metrics and figures |
| 19–22 | Report revisions from supervisor feedback; model cards; check every number against the logs |
| 23 to submission | Proofread, final clean-run check, backups, submission package. No new architecture experiments |

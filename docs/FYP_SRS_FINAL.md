# Software Requirements Specification (Final Revised Scope)

**Project:** Artificial Intelligence and Deep Learning for the Analysis of Satellite Remote Sensing Images
**Student:** Muhammad Shoaib Khalid (S23BSEEN1E02056), BS Software Engineering, IUB
**Supervisor:** Mr. Muhammad Nabeel Sarwar
**Revision date:** 22 December 2026 (final version; revises the June 2026 proposal)

---

## 1. Introduction

Satellites produce far more imagery than people can interpret by hand. This project trains and evaluates two deep learning pipelines and shows them in a web application:

1. **Land Use / Land Cover (LULC) classification:** one Sentinel-2 image patch in, one of 10 land cover classes out.
2. **Building change detection:** two images of the same place at different times in, a pixel mask of building changes out.

### 1.1 Problem statement
- Manual interpretation of satellite imagery does not scale.
- Hand-crafted methods (index thresholds, SVM, Random Forest) are sensitive to season, sensor and region.
- Change detection has severe class imbalance: unchanged pixels dominate, so pixel accuracy alone is misleading.
- Benchmark results are often hard to reproduce or try without ML expertise.

### 1.2 Contribution
A reproducible, seed-fixed comparison of lightweight architectures (both tasks) and loss functions (change detection), with a usable web demo and an honest note on how the LULC model behaves on imagery from Punjab, Pakistan.

## 2. Changes from the Approved Proposal

**These changes need the supervisor's written approval (email or message).**

| Item in proposal | Revised decision | Reason |
|---|---|---|
| Android app (Kotlin/Compose) | Streamlit web app | Time; focus on model quality |
| TFLite INT8 export | Removed | Only needed for mobile |
| TensorFlow + PyTorch | PyTorch only | One framework for both tasks |
| Landsat, BigEarthNet, UC Merced, DOTA, ViT | Removed | Not needed for the two core tasks |
| Raw Sentinel-2 pipeline (6 bands, cloud masking) | Removed | EuroSAT and LEVIR-CD are ready-made datasets |
| Change detection on 6-channel Sentinel-2 | 3-channel RGB | LEVIR-CD is 0.5 m RGB Google Earth imagery of buildings, not Sentinel-2 |
| Copernicus Open Access Hub, sentinelsat | Copernicus Data Space Ecosystem browser | The old hub has been shut down |
| IoU ≥ 0.75 with F1 ≥ 0.80 | IoU ≥ 0.67 minimum, ≥ 0.74 expected | IoU = F1 / (2 − F1), so F1 0.80 equals IoU 0.67 |
| Mobile deployment as research gap | Contribution in 1.2 | The mobile work is removed |
| MLflow | CSV and JSON logs | Simpler |

### 2.1 Status of the original objectives (copy this table into the report)

| Objective | Status |
|---|---|
| O1 Satellite preprocessing pipeline | Replaced by dataset preparation for EuroSAT and LEVIR-CD (FR-01 to FR-05) |
| O2 LULC classification | Planned in full |
| O3 Change detection | Planned in full (RGB, buildings) |
| O4 TFLite INT8 export | Deferred, described as future work |
| O5 Android application | Replaced by a web application |
| O6 Documentation and reproducibility | Planned in full |

Update the status column with what you actually completed. Never mark an objective complete without results to show.

## 3. Scope

**In scope:** data preparation, training, evaluation, five experiments, inference module, Streamlit app, report, slides, public GitHub repository.

**Out of scope:** mobile app, live satellite feeds, SAR, hyperspectral, 13-band input, server API, user accounts, change detection for anything other than buildings.

## 4. Datasets

| | EuroSAT (RGB) | LEVIR-CD |
|---|---|---|
| Task | Classification | Change detection |
| Content | 27,000 patches, 64×64, 10 classes | 637 image pairs, 1024×1024, 0.5 m |
| Source | `torchvision.datasets.EuroSAT` or Zenodo | Official LEVIR page, or Hugging Face `ericyu/LEVIRCD_Cropped256` |
| Split | 70/15/15, stratified, seed 42, saved to CSV | Official 445/64/128 pairs = 7120/1024/2048 tiles of 256×256 |

Classes: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River, SeaLake.

The Hugging Face copy is third-party: confirm the tile counts before using it.

## 5. Functional Requirements

Priority: **M** = must, **S** = should (only if on schedule).

### 5.1 Data
| ID | Requirement | P |
|---|---|---|
| FR-01 | Load both datasets and show sample images with labels/masks | M |
| FR-02 | Save split files so every run uses identical data | M |
| FR-03 | Augment training data only; for change detection apply the same geometry to both images and the mask | M |
| FR-04 | Data audit before training: class counts, corrupted files, sample montage (EuroSAT); matching filenames for before/after/mask, masks containing only 0/1, and 20 random before/after/mask overlays checked by eye (LEVIR-CD) | M |
| FR-05 | Confirm that tiles of one source image never appear in two splits (use the official split, never re-split after cropping) | M |

### 5.2 LULC classification
| ID | Requirement | P |
|---|---|---|
| FR-10 | Train ResNet-50 (baseline), ImageNet pretrained | M |
| FR-11 | Train EfficientNet-B3 (main), ImageNet pretrained | M |
| FR-12 | Resize 64×64 to 224×224, ImageNet normalisation | M |
| FR-13 | Freeze backbone for 3 epochs, then fine-tune all layers | M |
| FR-14 | AdamW (lr 1e-4), cosine schedule, batch 64, up to 20 epochs, early stopping (patience 5) on validation macro-F1, cross-entropy; mixed precision on GPU | M |
| FR-15 | If compute is short, fall back to EfficientNet-B0 and report the model actually used | M |

### 5.3 Change detection
| ID | Requirement | P |
|---|---|---|
| FR-20 | Baseline: early-fusion U-Net (two images stacked into 6 channels) | M |
| FR-21 | Main: Siamese U-Net with a shared ResNet-18 encoder (ImageNet pretrained) and absolute feature difference at every scale | M |
| FR-21b | Upgrade only if FR-21 already works and time allows: EfficientNet-B0 encoder | S |
| FR-22 | Focal loss (γ=2, α=0.75) | M |
| FR-23 | Ablation: the Siamese model with BCE + Dice loss. The better of FR-22 and FR-23 on validation F1 becomes the final model | S |
| FR-24 | AdamW (lr 3e-4), batch 16 (reduce to 8 if out of memory), up to 50 epochs, early stopping (patience 10) on validation F1; mixed precision | M |
| FR-25 | Choose the probability threshold on validation data only | M |

### 5.4 Evaluation
| ID | Requirement | P |
|---|---|---|
| FR-30 | LULC: overall accuracy, macro-F1, per-class precision/recall/F1, Cohen's kappa, confusion matrix | M |
| FR-31 | Change: precision, recall, F1, IoU of the changed class, from pixel counts summed over the whole test set | M |
| FR-32 | Qualitative results for at least 10 change detection test scenes, including failures | M |
| FR-33 | Comparison table of all runs with parameters, model size and CPU inference time | M |
| FR-34 | Qualitative LULC check on 20–40 Sentinel-2 patches from the Bahawalpur area | S |
| FR-35 | Grad-CAM heatmaps for LULC | S |
| FR-36 | Save test predictions (CSV for LULC, mask PNGs for change detection) for error analysis | M |
| FR-37 | Training and validation curves for every run | M |
| FR-38 | For change detection, show true positives, false positives and false negatives in different colours, with hard examples | M |

### 5.5 Web application
| ID | Requirement | P |
|---|---|---|
| FR-40 | LULC tab: upload an image, show top-3 classes with probabilities | M |
| FR-41 | Change tab: upload before and after images, show mask overlay and changed-area percentage | M |
| FR-42 | Tile and stitch images larger than 256×256 for change detection | M |
| FR-43 | Include example images | M |
| FR-44 | Show limitations (training regions, buildings only, aligned images required) | M |
| FR-45 | Reject wrong file types and mismatched image sizes with a clear message | M |
| FR-46 | Show a note that predictions are research demonstrations, not authoritative land-use or building-change decisions | M |
| FR-47 | Fallback: if hosting or the app threatens the deadline, deliver the same functions as an inference notebook with saved example outputs | M |

## 6. Non-Functional Requirements

- **NFR-01 Reproducibility:** fixed seed, pinned `requirements.txt`, saved splits and configs.
- **NFR-02 Cost:** free tiers only.
- **NFR-03 Performance:** under 5 seconds per 256×256 input on CPU.
- **NFR-04 Resources:** app runs within the free host's memory, using CPU-only PyTorch.
- **NFR-05 Reliability:** training saves a checkpoint each epoch and can resume.
- **NFR-06 Maintainability:** shared folder structure and function signatures (see the plan file); data loading, models, training, evaluation and inference in separate files, with thin notebooks that call them.
- **NFR-07 Data integrity:** no test-set tuning, no augmentation on validation or test data, paired images and masks stay aligned. Test data is evaluated once, after model selection on validation data.
- **NFR-08 Experiment log:** one table row per run: run id, date, model, split, image size, batch size, learning rate, epochs, best validation score, test score, checkpoint path.
- **NFR-09 Honest reporting:** targets are goals, not pass conditions. Report the actual test results even if a target is missed, and never estimate or invent a number.

## 7. Tools and Tech Stack

| Purpose | Choice |
|---|---|
| Training | Kaggle Notebooks (free T4 GPUs, weekly quota; turn Internet on in the notebook settings to download datasets and pretrained weights); Google Colab as backup (its free GPU is not guaranteed) |
| Editor | VS Code (writing code, running the app locally) |
| Language | Python 3 |
| Deep learning | PyTorch, torchvision, timm, segmentation-models-pytorch |
| Data | albumentations, Pillow, NumPy, pandas, Hugging Face `datasets` |
| Evaluation and plots | scikit-learn, matplotlib, seaborn |
| Web app | Streamlit |
| Hosting | Streamlit Community Cloud (free); if it causes trouble, run the app locally (FR-47) |
| Code and weights | GitHub (files above 100 MB go in a GitHub Release) |
| Report | Google Docs or Word; diagrams in draw.io |

Hugging Face Spaces is not used: Gradio apps on its free CPU hardware now require a paid plan.

## 8. System Architecture

```
Datasets -> Preprocessing -> Training (Kaggle) -> Best checkpoint (.pt)
                                   |                     |
                                   v                     v
                           Metrics and figures    Inference module -> Streamlit app -> User
```

## 9. Performance Targets

| Metric | Minimum (must) | Expected |
|---|---|---|
| LULC overall accuracy | 85% | 95% or more |
| LULC macro-F1 | 0.83 | 0.95 or more |
| LULC Cohen's kappa | 0.80 | 0.94 or more |
| Change F1 | 0.80 | 0.85 or more |
| Change IoU | 0.67 | 0.74 or more |

## 10. Experiments

| Run | Task | Model | Loss |
|---|---|---|---|
| L1 | LULC | ResNet-50 | Cross-entropy |
| L2 | LULC | EfficientNet-B3 | Cross-entropy |
| C1 | Change | Early-fusion U-Net | Focal |
| C2 | Change | Siamese U-Net (difference) | Focal |
| C3 | Change | Siamese U-Net (difference) | BCE + Dice |

## 11. Deliverables

1. Trained checkpoints for both tasks
2. Training notebooks and source code on GitHub with README
3. Metrics, figures and comparison tables
4. Deployed Streamlit app
5. Short model cards (intended use, data, metrics, limitations) for both models
6. Final report in the IUB format, with the objective status table (section 2.1), and presentation slides

## 12. Risks

| Risk | Mitigation |
|---|---|
| GPU quota runs out | Smoke-test on small data first; stop idle sessions; use Colab |
| Session disconnects | Resume from checkpoint; use Kaggle "Save & Run All" |
| Change F1 stays low | Check mask values (0/1), pair alignment, and that 8 pairs can be overfitted |
| App runs out of memory | Load one model at a time and cache it |
| Code from different AI assistants does not fit | Fixed interface contract; integrate early; require a smoke test with every piece of code |
| The Siamese model takes too long to get working | Start with ResNet-18 encoder and plain BCE; no attention or transformer additions |
| LEVIR-CD download or preparation is slow | Start the download on Day 1; use the 256×256 tiled copy if it passes the audit (FR-04, FR-05) |

## 13. Limitations and Ethics

- EuroSAT covers Europe and LEVIR-CD covers Texas, so no claim of global accuracy.
- EuroSAT has no official split. A random split puts patches from the same region in both train and test sets, which can make accuracy look better than it would be on a new region. State this in the report.
- The change model detects building changes in very high resolution imagery. It should not be expected to work on 10 m Sentinel-2.
- Cite every dataset and follow its licence; LEVIR-CD is for academic use.
- The tool is for civilian and educational use, not surveillance.
- Cite only papers you have opened and checked. Report only results your own runs produced.

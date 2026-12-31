# Satellite Image Analysis with Deep Learning

Two deep learning pipelines for remote sensing imagery, with a Streamlit web app to try them:

1. **Land use / land cover (LULC) classification:** one Sentinel-2 RGB patch in, one of 10 classes out.
2. **Building change detection:** two aligned images of the same place in, a pixel mask of building changes out.

Final Year Project, BS Software Engineering, The Islamia University of Bahawalpur.

| Task | Final model | Dataset | Test result |
|---|---|---|---|
| Land cover | EfficientNet-B3 | EuroSAT RGB | 98.99% accuracy, 0.9895 macro-F1 |
| Building change | Siamese U-Net (ResNet-18), BCE + Dice | LEVIR-CD | 0.897 F1, 0.814 IoU |

## Contents

- [Quick start](#quick-start)
- [Datasets](#datasets)
- [Land cover classification](#land-cover-classification)
- [Building change detection](#building-change-detection)
- [Web app](#web-app)
- [Reproducing the experiments](#reproducing-the-experiments)
- [Project structure](#project-structure)
- [Limitations](#limitations)
- [References](#references)

## Quick start

The trained weights for both final models are in `weights/`, so the app runs without any training.

```bash
git clone https://github.com/Shoaibkhalid65/satellite-image-analysis.git
cd satellite-image-analysis

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -r app/requirements.txt    # CPU only, enough for the app
streamlit run app/streamlit_app.py
```

For training, evaluation and tests, install the full environment instead:

```bash
pip install -r requirements.txt
pytest app/tests
```

The full environment was tested with Python 3.13.

## Datasets

| | EuroSAT (RGB) | LEVIR-CD |
|---|---|---|
| Content | 27,000 patches, 64×64, 10 classes | 637 image pairs, 1024×1024, 0.5 m per pixel |
| Source | `torchvision.datasets.EuroSAT` | Hugging Face [`ericyu/LEVIRCD_Cropped256`](https://huggingface.co/datasets/ericyu/LEVIRCD_Cropped256) |
| Split | 70 / 15 / 15, stratified, seed 42 (18,900 / 4,050 / 4,050) | Official split as 256×256 tiles (7,120 / 1,024 / 2,048) |

Both datasets download automatically on first use.

- The EuroSAT split is saved in `splits/eurosat_split.csv`, so every run uses the same images.
- Five LEVIR-CD training tiles whose "before" image is identical to a test tile are excluded to avoid leakage (`splits/levir_train_exclude.json`). This leaves 7,115 training tiles.

## Land cover classification

**Classes:** AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River, SeaLake.

**Training setup**

- ImageNet-pretrained backbone, images resized to 224×224
- Backbone frozen for 3 epochs, then all layers fine-tuned
- AdamW (learning rate 1e-4, weight decay 0.01), cosine schedule, cross-entropy loss
- Batch size 64, up to 20 epochs, early stopping on validation macro-F1
- Augmentation: flips, 90° rotations, mild colour jitter

### Results (test set, 4,050 images)

| Run | Model | Accuracy | Macro-F1 | Cohen's κ | Parameters | Weights | CPU time / image |
|---|---|---|---|---|---|---|---|
| L1 | ResNet-50 (baseline) | 98.99% | 0.9896 | 0.9887 | 23.53 M | 94.3 MB | 70.9 ms |
| **L2** | **EfficientNet-B3** | **98.99%** | **0.9895** | **0.9887** | **10.71 M** | **43.2 MB** | **70.6 ms** |

The two models perform almost identically (L1 was slightly ahead on validation). EfficientNet-B3 is used in the app because it has less than half the parameters and weight size.

The EfficientNet-B3 model makes 41 errors on the test set (95% Wilson interval for accuracy: 98.63% to 99.25%). The most frequent confusions are between AnnualCrop and PermanentCrop (4 in each direction).

### Training curves

The backbone was frozen for the first 3 epochs. Loss drops sharply once all layers are fine-tuned at epoch 4, and validation macro-F1 levels off after about epoch 7.

![Training and validation curves of EfficientNet-B3](results/L2/curves.png)

### Confusion matrix

![Normalised confusion matrix of EfficientNet-B3 on the EuroSAT test set](results/L2/figures/confusion_matrix_normalized.png)

### Grad-CAM

The heatmaps show which regions drove the predicted class. Red titles mark mistakes, several of them made with high confidence.

![Grad-CAM heatmaps for correct and wrong predictions](results/L2/figures/gradcam.png)

## Building change detection

Three runs compare how the two images are combined and which loss is used. All use a ResNet-18 encoder (ImageNet pretrained) and a U-Net decoder.

- **Early fusion:** the two images are stacked into a 6-channel input.
- **Siamese difference:** a shared encoder processes both images, and the decoder receives the absolute difference of their features at every scale.

**Training setup:** AdamW (learning rate 3e-4, weight decay 0.01), batch size 16, up to 50 epochs, early stopping on validation F1 (patience 10), flips and 90° rotations applied identically to both images and the mask. Focal loss uses γ = 2 and α = 0.75. The decision threshold is chosen on validation data only.

### Results (test set, 2,048 tiles, changed class)

| Run | Architecture | Loss | Threshold | Precision | Recall | F1 | IoU |
|---|---|---|---|---|---|---|---|
| C1 | Early fusion | Focal | 0.56 | 0.895 | 0.870 | 0.882 | 0.789 |
| C2 | Siamese difference | Focal | 0.54 | 0.892 | 0.888 | 0.890 | 0.802 |
| **C3** | **Siamese difference** | **BCE + Dice** | **0.39** | **0.905** | **0.890** | **0.897** | **0.814** |

C3 was selected as the final model because it had the highest validation F1 (0.905). Metrics are computed from pixel counts summed over the whole test set. Each run has about 14.3 M parameters. These are single-seed runs, so read the small gaps between them with care.

### Training curves

C1 reached its best validation F1 at epoch 47, close to the 50-epoch limit, while C2 and C3 peaked earlier and stopped early. C3 shows a clear gap between training and validation loss, but its validation F1 stays stable. Loss values of focal and BCE + Dice are on different scales, so compare the runs by F1. The F1 shown here uses a fixed threshold of 0.5.

![Loss and validation F1 curves of C1, C2 and C3](results/C3/figures/training_curves.png)

### Comparing the three runs

Four tiles of median difficulty (ranked by C3 F1):

![Predicted masks of C1, C2 and C3 on four median test tiles](results/C3/figures/comparison_C1_C2_C3.png)

### Successes and failures of the final model

Examples were picked by a fixed rule, not by eye: best, median and worst tiles by F1, plus false alarms. Green is a true positive, red a false positive, blue a false negative.

![Best, median, worst and false-alarm scenes for C3](results/C3/figures/scenes_overview.png)

### Threshold selection

![Validation metrics of C3 across decision thresholds](results/C3/figures/threshold_curve_val.png)

### Error analysis

Small changes are much harder to detect:

| Changed pixels in the tile | Tiles | Recall |
|---|---|---|
| 1 – 500 | 104 | 0.35 |
| 501 – 2,000 | 173 | 0.69 |
| 2,001 – 10,000 | 368 | 0.86 |
| over 10,000 | 290 | 0.91 |

Of the 1,113 test tiles with no real change, 38 (3.4%) have at least one pixel flagged as changed.

## Web app

The Streamlit app runs both final models on CPU.

- **Land cover:** upload an image and get the top 3 classes with probabilities. A warning appears below 60% confidence.
- **Building change:** upload a "before" and an "after" image and get the changed-area percentage, a probability map and a red overlay. The threshold is adjustable.
- Built-in example images from the test splits.
- Larger images are processed in 256×256 tiles for change detection.

Uploads must be JPG or PNG, 8-bit, up to 10 MB and 2048×2048 pixels. Change detection needs two aligned images of the same size.

`app/fallback_cells.py` runs the examples without the web interface and saves the outputs to `results/demo/`.

## Reproducing the experiments

Training was done on Kaggle T4 GPUs; the notebooks used are in `notebooks/`. Run all commands from the repository root.

**Before LULC training,** set `data_root` in `configs/lulc.yaml` to a local folder such as `data` (the default is a Kaggle path).

```bash
# Land cover (L1 = ResNet-50, L2 = EfficientNet-B3)
python -m lulc.train --run L2              # add --resume after a disconnect
python -m lulc.evaluate --run L2           # validation
python -m lulc.evaluate --run L2 --split test

# Change detection (C1, C2, C3); full training needs a GPU
python -m change.train --run C3            # resumes automatically
python -m change.evaluate --run C3         # choose threshold on validation
python -m change.evaluate --run C3 --test
```

Test-set evaluation is locked once results exist. `--force` repeats it and overwrites the saved results.

```bash
# Figures and analysis
python -m lulc.analyze                     # uses weights/L2_best.pt
python -m lulc.gradcam
python -m change.visualize --run C3 --ckpt weights/C3_best.pt \
    --ckpt-c1 weights/C1_best.pt --ckpt-c2 weights/C2_best.pt
python -m common.make_tables               # comparison table of all runs
```

`change.visualize` also needs the C1 and C2 checkpoints, which are not stored in the repository; train those runs first.

All runs use seed 42. Settings are in `configs/`, and every run's configuration, history and metrics are in `results/`.

## Project structure

```
├── app/              Streamlit app, inference code, examples, tests
├── change/           Change detection: data, models, losses, training, evaluation, figures
├── common/           Seeding, checkpoints, comparison table
├── configs/          YAML settings for both tasks
├── docs/             Project plan and requirements specification
├── lulc/             Classification: data, models, training, evaluation, Grad-CAM
├── notebooks/        Data audit and Kaggle training notebooks
├── results/          Metrics, figures and tables for every run
├── splits/           Fixed EuroSAT split and LEVIR-CD exclusions
├── weights/          Final checkpoints (L2_best.pt, C3_best.pt)
└── requirements.txt  Full environment
```

## Limitations

- EuroSAT covers Europe and LEVIR-CD covers Texas, USA. No accuracy is claimed for other regions, sensors or resolutions.
- EuroSAT has no official split. With a random split, patches from the same area can appear in both training and test sets, so accuracy on a new region is likely to be lower.
- Change detection covers buildings only, was trained on 0.5 m RGB imagery and needs aligned image pairs. It should not be expected to work on 10 m Sentinel-2 images.
- This is a research demonstration, not a tool for operational decisions.

## References

- Helber, P., Bischke, B., Dengel, A., & Borth, D. (2019). EuroSAT: A novel dataset and deep learning benchmark for land use and land cover classification. *IEEE JSTARS*, 12(7), 2217–2226.
- Chen, H., & Shi, Z. (2020). A spatial-temporal attention-based method and a new dataset for remote sensing image change detection. *Remote Sensing*, 12(10), 1662.

LEVIR-CD is for academic use only. Follow each dataset's licence.

## Author

**Muhammad Shoaib Khalid**, [GitHub](https://github.com/Shoaibkhalid65) · [LinkedIn](https://www.linkedin.com/in/muhammad-shoaib-khalid)

Supervisor: **Mr. Muhammad Nabeel Sarwar**, Department of Software Engineering, IUB.

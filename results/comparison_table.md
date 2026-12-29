| run | task | model | loss_or_fusion | parameters_M | checkpoint_MB | cpu_ms | cpu_input | best_val_score | val_metric | threshold | test_accuracy | test_macro_f1 | test_kappa | test_precision | test_recall | test_f1 | test_iou |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | Change detection | early_fusion | early fusion + focal | 14.34 | 57.46 | 104.3 | 1 tile pair 256px | 0.8875 | F1 (changed class) | 0.56 | n/a | n/a | n/a | 0.8951 | 0.8696 | 0.8822 | 0.7892 |
| C2 | Change detection | siamese_diff | Siamese difference + focal | 14.33 | 57.43 | 120.2 | 1 tile pair 256px | 0.8955 | F1 (changed class) | 0.54 | n/a | n/a | n/a | 0.8916 | 0.8881 | 0.8899 | 0.8016 |
| C3 | Change detection | siamese_diff | Siamese difference + bce_dice | 14.33 | 57.43 | 111.9 | 1 tile pair 256px | 0.9049 | F1 (changed class) | 0.39 | n/a | n/a | n/a | 0.9050 | 0.8900 | 0.8974 | 0.8139 |
| L1 | LULC classification | resnet50 | cross-entropy | 23.53 | 94.33 | 70.9 | 1 image 224px | 0.9893 | macro-F1 | n/a | 0.9899 | 0.9896 | 0.9887 | n/a | n/a | n/a | n/a |
| L2 | LULC classification | efficientnet_b3 | cross-entropy | 10.71 | 43.20 | 70.6 | 1 image 224px | 0.9877 | macro-F1 | n/a | 0.9899 | 0.9895 | 0.9887 | n/a | n/a | n/a | n/a |

- best_val_score: LULC = validation macro-F1; change = validation F1 at the chosen threshold.
- checkpoint_MB: LULC = size of the model weights; change = size of the saved file.
- cpu_ms: inputs differ between tasks, so do not compare times across tasks.

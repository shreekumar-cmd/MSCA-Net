# MSCA-Net: code, data splits, notebooks and results

Companion material for the manuscript "MSCA-Net: A Compact Multi-Scale Context-Attention Network for Rice Variety Classification" (T. Shreekumar, Rashmi K M, Sreeja Rajesh).

MSCA-Net is a convolutional network with 2,174,725 parameters (5 classes) and 5.14 GMACs. It combines multi-scale convolution with context attention for rice variety classification. "Compact" in the title refers to the parameter count only.

All files are in the top level of this repository.

## Contents

### Five-variety collection (main study)

| Files | Contents |
|---|---|
| `train.csv`, `validation.csv`, `test.csv` | Train / validation / test lists of the curated subset: 3,500 / 750 / 750 images (700 / 150 / 150 per class). Paths are the Kaggle paths used for training; the file names are those of the public collection. |
| `MSCA_Ablation_*.ipynb`, `MSCA_NoGPU_Analysis_Colab_v2.ipynb` | Colab and Kaggle notebooks: module study (ablations), independent runs and the analyses that do not need a GPU. |
| `accuracy_ci_*.csv`, `tests_holm_*.csv`, `per_class_*.csv`, `confusion_*.png` | Accuracy with Wilson intervals, Holm-adjusted tests, class-wise results and confusion matrices, for all 75,000 images, for the images outside the 5,000-image pool and for the images without a copy in the pool. |
| `selection_check.csv`, `curated_test_near_duplicates.csv`, `runs_found.csv` | The selection check, the near-duplicate check of the curated test split and the list of runs used. |
| `grain_morphology.py`, `morph.py`, `grain_morphology_75000.csv`, `morph_pair_overlap.csv` | Grain-shape measurement and separability of class pairs (Section IV-G and Table XIV of the manuscript). |

### Second dataset (Aruzz22.5K, `Rice_Dataset_REAL`, 20 varieties)

Duplicate-checked split: 2,917 training, 512 validation and 1,000 test images. The near-duplicate check uses 32 x 32 grey-level thumbnails, an RMS difference below 2.0 and all eight rotations and flips. It found 22,009 pairs (44 between training and test images, 5 within the test images, 21,960 within the training images), so 10,571 training images were removed and 3,429 were kept. The supplied test set is not changed.

- `predictions_test_1000_images.csv`: true label (`y_true`) and predicted label of every saved run on the 1,000 test images. Columns `*_kaggle_s*` are the Kaggle runs (Table XV of the manuscript); columns `*_colab_s*` are the Colab runs (Table XV-B). EfficientNetV2B0 (frozen) and the BatchNorm CNN have no saved predictions (accuracy only).
- `test_accuracy_by_run_kaggle.csv`, `test_accuracy_by_run_colab.csv`: test accuracy (%) of each run, with the mean and SD over seeds 42, 43 and 44.
- Notebooks: `Colab_Aruzz_REAL_v2.ipynb`, `MSCA_Aruzz_REAL_Colab_v3.ipynb`, `Colab_MSCANet_seeds43_44.ipynb`, `Colab_EfficientNetB0_3seeds.ipynb`, `Colab_MobileNetV2_s44.ipynb`, `Kaggle_EfficientNetB0_MobileNetV2_3seeds.ipynb`. The split and the duplicate list are produced by the notebooks.

### INT8 quantisation, size and CPU latency

- `model_s42_int8.tflite`, `model_s43_int8.tflite`, `model_s44_int8.tflite`: post-training full-integer INT8 models (TensorFlow Lite) of the three MSCA-Net seeds.
- `int8_by_seed.csv`, `efficiency_table.csv`, `efficiency_raw.csv`, `environment_efficiency.json`, `Colab_Efficiency_INT8_CPU.ipynb`.

## Software versions

- `environment_kaggle.json`: Kaggle runs of the second dataset: Python 3.12.13, TensorFlow 2.20.0, Keras 3.13.2, NumPy 2.0.2, pandas 2.3.3, scikit-learn 1.6.1, CUDA 12.5.1, cuDNN 9, NVIDIA driver 580.178.04, Tesla T4.
- The Colab runs used TensorFlow 2.21.0 and Python 3.13.18 (one Tesla T4). The CPU profile and timing session used TensorFlow 2.21 without XLA.
- `requirements.txt`: packages for the analysis scripts.

Seeds were set with `tf.keras.utils.set_random_seed`. Deterministic GPU operations were not enabled, so bit-exact reproducibility is not claimed; the same seed gave different results on Colab and Kaggle (see Tables XV-B and XVI of the manuscript).

## Data (not redistributed)

- Five-variety rice image collection (75,000 images, 15,000 per variety; Koklu et al.). Public; obtain it from its original source and use the file names in the split lists. Milled Rice Grain dataset, Mendeley Data, doi:10.17632/c5y6gjwdzh.1.
- Aruzz22.5K (second dataset, 20 rice varieties; Islam et al., Data in Brief, doi:10.1016/j.dib.2024.110442), Mendeley Data, doi:10.17632/3mn9843tz2.4, licence CC BY 4.0. The `Rice_Dataset_REAL` partition is used.

The datasets keep their own licences and are not part of this repository.

## How to reproduce

1. `pip install -r requirements.txt`
2. Obtain the datasets from the sources above.
3. Open a notebook in Colab or Kaggle (GPU runtime) and set the dataset path in the first cell.
4. Run the cells in order. The notebooks print the numbers to check (for example, 2,174,725 parameters for MSCA-Net with 5 classes).
5. The analysis scripts and tables can be re-run on the lists in `train.csv`, `validation.csv` and `test.csv`.

## Limits of this archive

- The Keras weights of the five-class runs are not included; the INT8 TensorFlow Lite models of the three MSCA-Net seeds are.
- Per-image predictions are included for the second dataset. For the five-class study they are available in the result tables and notebooks above.
- Test images of the second dataset come from the same acquisition as its training images; it is not an independent test set.

## Citation

If you use this material, please cite the manuscript and the Zenodo archive of this repository:

T. Shreekumar, Rashmi K M and Sreeja Rajesh, "MSCA-Net: code, data splits and results" (software), Zenodo, 2026, doi:10.5281/zenodo.25121371 (all versions; always resolves to the latest release).

## License

MIT, see `LICENSE`.

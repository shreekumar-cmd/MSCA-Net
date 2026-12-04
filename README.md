# MSCA-Net: code, data splits, notebooks and results

Companion material for the manuscript **"MSCA-Net: A Compact Multi-Scale Context-Attention Network for Rice Variety Classification"** (T. Shreekumar, Rashmi K M, Sreeja Rajesh).

MSCA-Net is a compact convolutional network (2,174,725 parameters with 5 classes, 5.14 GMACs) that combines multi-scale convolution with context attention for rice variety classification.

> **Status:** archive version for the revised manuscript. Items still to be added are listed under "Not yet included". Results on the second dataset (Aruzz22.5K) are being produced and will be added when the runs are complete.

## Repository layout

| Folder | Contents |
|---|---|
| `splits/` | Train / validation / test lists for the five-variety collection: 3,500 / 750 / 750 images (700 / 150 / 150 per class). Paths are the Kaggle paths used for training; the file names are those of the public collection. |
| `notebooks/` | Colab and Kaggle notebooks: module study (ablations), independent runs, no-GPU analyses (v2), and the second-dataset runs (see below). |
| `analysis/` | `grain_morphology.py` and `morph.py`: grain-shape measurement and class-pair separability (Appendix E of the manuscript). |
| `results/` | Class-wise results, Wilson intervals, Holm-adjusted tests, the selection check, the near-duplicate check and the grain morphology of the 75,000 images, plus confusion-matrix figures. |

## Data (not redistributed)

- **Five-variety rice image collection** (75,000 images, 15,000 per variety; Koklu et al.). Public; obtain it from its original source and use the file names in `splits/`.
- **Milled Rice Grain dataset**, Mendeley Data, doi:10.17632/c5y6gjwdzh.1.
- **Aruzz22.5K** (second dataset, 20 rice varieties), Mendeley Data, doi:10.17632/3mn9843tz2.3. The `Rice_Dataset_REAL` partition is used. Check the dataset licence before reuse. The archive used here is a re-packaged copy; the origin of its partition was not independently verified.

The datasets keep their own licences and are not part of this archive.

## Second dataset (Aruzz22.5K, `Rice_Dataset_REAL`)

The notebooks `MSCA_Aruzz_REAL_Colab_v3.ipynb` and `MSCA_Aruzz_REAL_MSCANet_seeds43_44_Colab.ipynb` do the following:

1. Use the supplied partition (14,000 train and 1,000 test images, 20 classes).
2. Run a near-duplicate check (32 x 32 thumbnails, RMS difference < 2.0, all 8 rotations and flips). It found 22,009 pairs, so 10,571 training images were removed and 3,429 were kept. The test set is kept as supplied. 44 train-test pairs were resolved by removing the training copy; 5 test-test pairs remain. The check works on thumbnails, so heavily cropped or recoloured copies could be missed.
3. Split the kept training images 85 / 15 (stratified, fixed seed) into 2,917 training and 512 validation images. The test set has 1,000 images (one error is 0.1 percentage point).
4. Train with seeds 42, 43 and 44. Recipe for MSCA-Net: Adam, up to 50 epochs, model selection on validation accuracy with early stopping (patience 10, best weights restored), learning rate halved after 4 epochs without validation-loss improvement.
5. Evaluate every finished run in full (accuracy, macro precision / recall / F1, MCC, log loss, Brier score, ECE, per-class metrics, confusion matrix) and save it to `eval/`.

Each finished run is saved, and the notebooks skip finished runs after a disconnect.

## How to reproduce

```
pip install -r requirements.txt
```

1. Obtain the datasets from the sources above.
2. Open a notebook from `notebooks/` in Colab or Kaggle (GPU runtime) and set the dataset path in the first cell.
3. Run the cells in order. The notebooks print the numbers to check (for example, 2,174,725 parameters for MSCA-Net with 5 classes).
4. The analysis scripts in `analysis/` and the tables in `results/` can be re-run on the lists in `splits/`.

Training ran on Colab and Kaggle GPUs. TensorFlow 2.21 was used for the profiler and CPU-timing session reported in the manuscript.

## Not yet included (to be added before release)

- Trained weights of MSCA-Net for seeds 42, 43 and 44.
- Per-image predictions (`<Model>_s<seed>_milled.npy`) of every reported run.
- Exact software versions (Python, TensorFlow/Keras, CUDA, cuDNN) on Colab and Kaggle, and the seed and determinism settings.
- Second-dataset result tables and split files (after the runs are complete).
- Licence and archive DOI (Zenodo).

## Citation

If you use this material, please cite the manuscript (full reference to be added on acceptance) and the archive:

> T. Shreekumar, Rashmi K M, Sreeja Rajesh. *MSCA-Net: code, data splits and results for rice variety classification.* Zenodo. doi: **[to be added]**

## Licence

**[to be added: licence of the code, for example MIT]**. The datasets keep their own licences.

## Contact

Corresponding author: Rashmi K M.

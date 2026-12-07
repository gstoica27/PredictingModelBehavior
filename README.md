<h1 align="center"> [arXiv 2026] Predicting Final Model Behavior with Function Coordinates <em>is Feasible</em></h1>

<div align="center">
  <a href="https://gstoica27.github.io" target="_blank">George&nbsp;Stoica</a><sup>1,2</sup> &ensp; <b>&middot;</b> &ensp;
   <a href="https://www.linkedin.com/in/yashassamaga" target="_blank">Yashas&nbsp;Samaga</a><sup>2</sup>
  <br>
  <a href="https://homes.cs.washington.edu/~ali/" target="_blank">Ali&nbsp;Farhadi</a><sup>2</sup> &ensp; <b>&middot;</b> &ensp;
  <a href="https://www.ranjaykrishna.com" target="_blank">Ranjay&nbsp;Krishna</a><sup>2</sup>&ensp; <b>&middot;</b> &ensp;
  <a href="https://www.cc.gatech.edu/~judy/" target="_blank">Judy&nbsp;Hoffman</a><sup>1,3</sup><br>
  <sup>1</sup> Georgia Tech &emsp; <sup>2</sup>University of Washington &emsp; <sup>3</sup>UC Irvine &emsp;<br>
</div>


<b>Summary</b>: We introduce and study <em>function-space endpoint forecasting</em>: estimating a model's final predictive behavior, the class distribution it assigns to every benchmark evaluation example, from its partial training trajectory.


### Reproducing our results
Every experiment in our work is built from public resources.
All model checkpoints are downloaded from those available on Hugging Face from the [Scaling Laws for Robust Comparison](https://github.com/LAION-AI/scaling-laws-for-comparison) project, and our linear probes are trained and evaluated on ImageNet-1K.
The full logits for every ImageNet-1K validation example across every checkpoint from the over 15.5K total used in our work take up several terabytes; we describe how to generate them and release our probing code.
Additionally, we release the estimators used in our work, in an associated notebook.
Together, the files and instructions in this repository enable the reproduction of our analyses and support additional function-space estimation experiments over other tasks.


### Downloading the checkpoints
The checkpoints used in our work can be downloaded by following the instructions in [Scaling Laws for Robust Comparison](https://github.com/LAION-AI/scaling-laws-for-comparison) model suite, hosted on [Hugging Face](https://huggingface.co/laion/scaling-laws-for-comparison/tree/main). 
While it is now possible to download additional runs and checkpoints via the registration process described in their repository, all experiments we conducted used the public Hugging Face runs whose full set of checkpoints was available at the time of download (we skipped runs with only a subset of checkpoints).
We additionally restricted ourselves to the CLIP-based vision transformers.
This left a total of 1,062 runs available for download, yet one [ViT-S run pretrained on Re-LAION]( https://huggingface.co/laion/scaling-laws-for-comparison/tree/main/clip_ViT-S-16_s1.28B_relaion2b-en_globalbs65536_lr0.002_b1_0.9_b2_0.95_sched_cosine_warmup6000_gpus128) exhibited divergent behavior in its checkpoints (all weights from epoch 9 onward were NaN) and thus did not have a usable endpoint.
Thus, we excluded this run from our experiments, and downloaded the remainder. 
All the runs we used can be found in [runs_list.txt](runs_list.txt).


### Probing the models
We linearly probe every checkpoint of the 1,061 CLIP runs used in our work (over 15.5K checkpoints). 
For this, we freeze the vision encoder, remove the text encoder, and linearly probe the unnormalized output image encodings using the probe in [linear_probe_setup.py](linear_probe_setup.py).
We preprocess images with the evaluation transform returned by OpenCLIP's create_model_and_transforms, as in the model suite's usage instructions.
The probe training set is 100 images per class from the ImageNet-1K training set, drawn randomly with a seed of 42.
Class indices follow torchvision's ImageFolder order.


### Prediction experiments
We provide a demonstration of our estimators on synthetic data in [estimators_demo.ipynb](estimators_demo.ipynb).
The synthetic data is only meant to illustrate how the estimators can be used.
The notebook estimates final model behavior across all metrics in our work, using small randomized MLPs on synthetic data. 
The notebook provides the structure for all estimators used in our work, and can be used as a starting point for any future function-space predictive experiments.


### Errata to be fixed in updated arXiv release.
Typos in the current arXiv release:
- In the "Evaluation metrics" paragraph of Page 5 (Sec. 4.1), we state that the confusion matrix total variation is computed over row-normalized matrices. Instead, we normalize the full matrix to sum to 1. The reported arXiv numbers on this metric are unaffected, as they were computed with the code's normalization. Because the ImageNet-1K validation set has the same number of examples per class, the code's result is the row-wise total variation described in the arXiv averaged over the ImageNet classes.


### Acknowledgements
We thank LAION and the authors of Scaling Laws for Robust Comparison of Open Foundation Language-Vision Models and Datasets (Nezhurina and Cherti et al., NeurIPS 2025) for publicly releasing their models together with all intermediate training checkpoints, which made this work possible.

### License
The code in this repository is listed under the [MIT License](LICENSE). 
The model checkpoints are released by LAION and not covered by this license, and ImageNet-1K is subject to its own terms of use.

### Bibtex
```bibtex
@misc{stoica2026predicting,
      title={Predicting Final Model Behavior with Function Coordinates is Feasible}, 
      author={George Stoica and Yashas Samaga and Ali Farhadi and Ranjay Krishna and Judy Hoffman},
      year={2026},
      archivePrefix={arXiv},
      url={https://arxiv.org/abs/2612.07984}, 
}
```

# Multimodal AI Notes

![Type: study notes](https://img.shields.io/badge/type-study%20notes-blue.svg) ![Examples: pure Python](https://img.shields.io/badge/examples-pure%20Python-3776AB.svg) [![Last commit](https://img.shields.io/github/last-commit/Siamkhan121/multimodal-ai-notes)](https://github.com/Siamkhan121/multimodal-ai-notes/commits/main)

Study notes and small, dependency-free examples on multimodal machine
learning: models that combine inputs such as images, text, audio, and
structured data.

## Topics covered

- **Modality alignment** - learning a shared embedding space where a
  matching image and caption are close together.
- **Fusion strategies** - early, late, and cross-attention fusion, and
  what each one can and cannot capture.
- **Retrieval** - ranking candidates by embedding similarity, and why
  recall at k matters more than a single accuracy number.
- **Evaluation pitfalls** - modality shortcuts, dataset bias, and
  benchmarks that can be solved from one modality alone.

## Structure

- `notes/` - concept notes written in my own words.
- `examples/` - small pure-Python examples that illustrate one idea
  at a time. They use toy vectors for illustration only and make no
  claims about real model performance.

## Why this repo

I work on medical vision-language evaluation, where a model may answer
from language priors instead of the image. Understanding alignment and
fusion in general multimodal systems helps design better tests for
that failure mode.

## Related repositories

- [medical-vqa-evaluation-toolkit](https://github.com/Siamkhan121/medical-vqa-evaluation-toolkit) — evaluating vision-language models on medical VQA.
- [llm-evaluation-notes](https://github.com/Siamkhan121/llm-evaluation-notes) — benchmarks, rubrics, contamination, and judge bias.
- [computer-vision-basics](https://github.com/Siamkhan121/computer-vision-basics) — classification, detection, and evaluation metrics.

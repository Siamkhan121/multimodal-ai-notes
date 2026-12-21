# Multimodal AI Notes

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

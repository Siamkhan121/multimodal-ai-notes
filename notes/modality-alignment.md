# Modality Alignment

Alignment means learning representations so that related items from
different modalities end up near each other in a shared embedding
space: for example, an image and a caption describing it.

## Contrastive alignment

A common recipe trains two encoders (one per modality) with a
contrastive objective:

1. Encode a batch of paired items, e.g. images and their captions.
2. Increase the similarity of each true pair.
3. Decrease the similarity of mismatched pairs in the same batch.

Cosine similarity is usually the similarity measure, so embeddings
are compared by direction rather than magnitude.

## What alignment does not guarantee

- **Fine-grained grounding.** A caption embedding can match an image
  overall while the model still misses small objects or counts.
- **Negation.** "No pleural effusion" and "pleural effusion" are
  textually similar, so naive alignment can place them close together.
- **Compositionality.** Swapping attributes between two objects may
  barely change a global embedding.

## Evaluation ideas

- Report retrieval recall at k in both directions (image-to-text and
  text-to-image), not just top-1 accuracy.
- Include hard negatives: captions with one word changed, such as a
  flipped negation or a swapped left/right.
- Check whether performance survives removing one modality. If it
  does, the benchmark may not be testing alignment at all.

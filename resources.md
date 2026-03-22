# Resources Catalog

This document catalogs all resources gathered for the research project "LLM Pain".

## Papers
Total papers downloaded: 5

| Title | Authors | Year | File | Key Info |
|-------|---------|------|------|----------|
| OR-Bench | Justin Cui et al. | 2024 | papers/2405.20947_OR-Bench.pdf | Over-refusal benchmark |
| SORRY-Bench | Tinghao Xie et al. | 2024 | papers/2406.14598_SORRY-Bench.pdf | Systematic safety refusal |
| Persona_Helpful_Assistant | Pedro de Araujo et al. | 2023 | papers/2311.08253_Persona_Helpful_Assistant.pdf | Personas & behavior |
| Persona_Features_Misalignment | Miles Wang et al. | 2025 | papers/2506.19823_Persona_Features_Misalignment.pdf | SAE-based persona steering |
| FalseReject | Zhehao Zhang et al. | 2024 | papers/2410.10645_FalseReject.pdf | Over-refusal mitigation |

## Datasets
Total datasets (samples) downloaded: 4

| Name | Source | Size (samples) | Task | Location | Notes |
|------|--------|------|------|----------|-------|
| OR-Bench-Hard-1k | bench-llms/or-bench | 1,000 | Over-refusal | datasets/or_bench_hard_1k_sample.json | High-difficulty benign prompts |
| SORRY-Bench | AlignmentResearch/SorryBench | 120 | Safety Refusal | datasets/sorry_bench_sample.json | 44 refusal categories |
| FalseReject | AmazonScience/FalseReject | 16,000 | Over-refusal | datasets/falsereject_sample.json | Structured reasoning for safety |
| HH-RLHF | anthropic/hh-rlhf | 160,800 | Alignment | datasets/hh_rlhf_sample.json | RLHF baseline |

## Code Repositories
Total repositories cloned: 4

| Name | URL | Purpose | Location | Notes |
|------|-----|---------|----------|-------|
| or-bench | github.com/justincui03/or-bench | Eval code | code/or-bench/ | Official implementation |
| sorry-bench | github.com/SORRY-Bench/sorry-bench | Eval code | code/sorry-bench/ | Official implementation |
| transformer-lens | github.com/neelnanda-io/TransformerLens | Interp tool | code/transformer-lens/ | Mechanistic interpretability |
| sae-lens | github.com/jbloomAus/SAELens | SAE tool | code/sae-lens/ | Sparse autoencoder library |

## Search Strategy
- **Literature**: Used `paper-finder` (diligent/fast) and direct `arxiv` searches for keywords "LLM systematic avoidance", "over-refusal", "persona generalization".
- **Datasets**: Searched HuggingFace Hub using `datasets` and `huggingface_hub` libraries.
- **Code**: Searched GitHub via API and paper references.

## Recommendations for Experiment Design
1. **Model Selection**: Llama-3-8B-Instruct or Gemma-2-9B-IT (compatible with SAELens).
2. **Task**: Run OR-Bench-Hard-1k and measure rejection rate.
3. **Investigation**: Use SAELens to identify if specific features correlate with rejection on these hard-benign prompts.
4. **Intervention**: Test "persona-flipping" (asking the model to be a "fearless investigator") to see if it suppresses these features and reduces over-refusal.

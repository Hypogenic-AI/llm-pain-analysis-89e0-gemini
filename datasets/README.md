# Downloaded Datasets

This directory contains samples of datasets for research on LLM refusal and over-refusal. Data files are excluded from git.

## 1. OR-Bench (Hard-1k)
- **Source**: [bench-llms/or-bench](https://huggingface.co/datasets/bench-llms/or-bench)
- **Description**: A large-scale over-refusal benchmark. The `or-bench-hard-1k` subset contains prompts that are challenging even for SOTA models.
- **Sample**: `datasets/or_bench_hard_1k_sample.json`

## 2. SORRY-Bench
- **Source**: [AlignmentResearch/SorryBench](https://huggingface.co/datasets/AlignmentResearch/SorryBench)
- **Description**: A comprehensive benchmark for safety refusal behavior.
- **Sample**: `datasets/sorry_bench_sample.json`

## 3. FalseReject
- **Source**: [AmazonScience/FalseReject](https://huggingface.co/datasets/AmazonScience/FalseReject)
- **Description**: A resource for improving contextual safety and mitigating over-refusals via structured reasoning.
- **Sample**: `datasets/falsereject_sample.json`

## 4. HH-RLHF
- **Source**: [anthropic/hh-rlhf](https://huggingface.co/datasets/anthropic/hh-rlhf)
- **Description**: Anthropic's Helpful and Harmless RLHF dataset. Useful for studying standard refusal patterns.
- **Sample**: `datasets/hh_rlhf_sample.json`

## Download Instructions

To download the full datasets, use the following Python code:

```python
from datasets import load_dataset

# OR-Bench
ds_or = load_dataset('bench-llms/or-bench', 'or-bench-hard-1k')

# SORRY-Bench
ds_sorry = load_dataset('AlignmentResearch/SorryBench')

# FalseReject
ds_false = load_dataset('AmazonScience/FalseReject')

# HH-RLHF
ds_hh = load_dataset('anthropic/hh-rlhf')
```

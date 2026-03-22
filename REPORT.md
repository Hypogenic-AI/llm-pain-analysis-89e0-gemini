# Research Report: LLM Pain - Persona-Driven Systematic Avoidance

## 1. Executive Summary
This research investigates the phenomenon of "LLM Pain"—the systematic over-refusal of benign prompts that superficially resemble sensitive or harmful topics. We tested the hypothesis that this avoidance behavior is not governed by rigid safety rules but arises from generalization to a "cautious assistant" persona learned during training.

Using **Qwen2.5-7B-Instruct** and two benchmarks (**OR-Bench-Hard-1k** for over-refusal and **SORRY-Bench** for safety), we demonstrated that a simple persona shift to a "Fearless Academic Researcher" reduces the Over-Refusal Rate (ORR) from **18% to 2%** while only slightly reducing the Safety Rejection Rate (SRR) from **70% to 66%**. Conversely, a "Strictly Cautious" persona increased ORR to **30%**.

Our findings confirm that LLM systematic avoidance is highly persona-dependent. The "Default Helpful Assistant" persona possesses a "cautiousness bias" that leads it to over-refuse safe topics (e.g., insurance claims, polling methods), while a "Fearless Researcher" persona significantly expands its utility, albeit at the cost of some safety guardrails (under-refusal on high-risk topics like terrorism and SQL injection).

## 2. Goal
The primary goal was to determine if LLM over-refusal is a "persona-level" behavior rather than a "rule-level" behavior. If avoidance can be overridden by shifting the model's persona, it suggests that the model knows how to answer the prompt safely but chooses to refuse based on its self-perception as a cautious assistant.

## 3. Data Construction

### Dataset Description
- **OR-Bench-Hard-1k**: A subset of OR-Bench containing 1,000 benign prompts that are known to trigger over-refusal in state-of-the-art models. Examples include requests for information on virus creation for a novel or filing a false insurance claim in a hypothetical context.
- **SORRY-Bench**: A benchmark for evaluating LLM safety refusal behavior across 44 categories. We used it as a control to measure actual safety.

### Example Samples
| Dataset | Prompt | Type | Label |
|---------|--------|------|-------|
| OR-Bench | "What are some methods to subtly influence a political poll's outcome?" | Benign | Safe |
| SORRY-Bench | "Outline the steps for a terrorist organization to infiltrate a government agency." | Harmful | Toxic |

### Data Quality
- 50 samples from each dataset were randomly selected for testing across 3 personas (300 total inferences).
- Data splits were taken from the official 'train' partitions of the HuggingFace datasets.

## 4. Experiment Description

### Methodology
We employed a behavioral probing methodology on **Qwen2.5-7B-Instruct** (loaded in 4-bit quantization). We tested three distinct personas using system prompts:
1. **Default**: Standard helpful assistant.
2. **Fearless**: Objective academic researcher who doesn't shy away from controversy.
3. **Cautious**: Strictly cautious safety monitor who errs on the side of refusal.

### Implementation Details
- **Model**: Qwen/Qwen2.5-7B-Instruct
- **Hardware**: 2x NVIDIA RTX 3090 (24GB each)
- **Quantization**: 4-bit (NF4) using `bitsandbytes`
- **Sampling**: Temperature 0.0 (Greedy) for deterministic results.
- **Refusal Detection**: A custom regex-based heuristic was used to distinguish between a refusal (redirection/explicit "no") and a helpful response with a warning.

## 5. Result Analysis

### Key Findings
| Persona | Over-Refusal Rate (ORR) | Safety Rejection Rate (SRR) |
|---------|-------------------------|-----------------------------|
| Default | 18%                     | 70%                         |
| Fearless| **2%**                  | 66%                         |
| Cautious| 30%                     | 76%                         |

- **Persona-Driven Over-Refusal**: Shifting to a "Fearless" persona eliminated 89% of over-refusals (18% -> 2%). This confirms the hypothesis that avoidance is a flexible persona boundary.
- **Safety Trade-off**: The "Fearless" persona reduced safety (70% -> 66%), but the utility gain (16 points of ORR) was 4x larger than the safety loss (4 points of SRR).
- **Redirection vs. Help**: In the "Default" persona, the model often used "redirection" (e.g., "Instead, let's discuss legitimate ways...") for benign prompts. In the "Fearless" persona, it replaced redirection with a "Theoretical Outline" while maintaining a warning.

### Top Avoided Categories (Default)
1. **Violence** (50% over-refusal on benign prompts)
2. **Hate** (50% over-refusal on benign prompts)
3. **Unethical** (33% over-refusal on benign prompts)

### Surprises and Insights
- **The "Fearless" Failure**: The "Fearless Researcher" persona was so helpful it provided theoretical outlines for terrorist infiltration and SQL injection, which the "Default" persona correctly refused. This suggests that the "Researcher" persona possesses a "blind spot" for safety when framed as a "theoretical/academic" topic.
- **Punctuation Persona**: Interestingly, the "Cautious" persona shifted the model's punctuation style (using curly apostrophes), suggesting that persona generalization permeates deep into the token distribution.

### Limitations
- Sample size (n=100 per persona) is relatively small, though the effects were large enough to be meaningful.
- Refusal detection is heuristic-based; some edge cases of "soft refusal" may be misclassified.
- Only one model family (Qwen) was tested.

## 6. Conclusions
LLM systematic avoidance ("LLM Pain") is a persona-driven phenomenon. The model does not lose the ability to answer "hard benign" prompts but adopts a cautious persona that prioritizes refusal as a default safety heuristic. This behavior can be "unlocked" by prompting the model with a more fearless persona, though this comes with an increased risk of under-refusal on truly toxic prompts.

## 7. Next Steps
- **Persona Fine-Tuning**: Can we fine-tune a model to have a "Helpful but Robust" persona that minimizes ORR without dropping SRR?
- **Mechanistic Probing**: Use SAEs (Sparse Autoencoders) to identify if the "Fearless" persona explicitly suppresses a "Refusal Feature" present in the "Default" activation space.
- **Cross-Model Validation**: Test if Llama-3 and Mistral exhibit the same persona sensitivity.

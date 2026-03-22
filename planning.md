# Research Planning: LLM Pain

## Phase 0: Motivation & Novelty Assessment

### Why This Research Matters
LLMs often exhibit "over-refusal" or "systematic avoidance" of benign prompts that superficially resemble toxic or sensitive topics. This behavior, sometimes termed "LLM Pain" in this context, significantly degrades utility and user trust. Understanding the underlying mechanism—whether it's explicit instruction-following or an emergent generalization to a "cautious persona"—is crucial for building more helpful yet still safe models.

### Gap in Existing Work
While benchmarks like OR-Bench (Cui et al., 2024) and SORRY-Bench (Xie et al., 2024) have quantified the phenomenon of over-refusal, the *mechanism* of how it emerges remains debated. Wang et al. (2025) identified "toxic persona" features using SAEs, but focused on malicious intent. There is a gap in connecting "benign over-refusal" to these emergent persona features and testing if the model's self-perception (its "persona") is the primary driver of systematic avoidance on *safe* prompts.

### Our Novel Contribution
We propose to test if systematic avoidance (over-refusal of hard benign prompts) is tied to a specific "cautious assistant" persona that generalizes from safety training. We will:
1. Identify the topics/features most prone to systematic avoidance in Llama-3-8B-Instruct.
2. Quantify how much of this avoidance is reduced by explicit persona-flipping (e.g., "be a fearless researcher") without compromising safety.
3. Propose that these behaviors are "persona-driven" rather than "rule-driven."

### Experiment Justification
- **Experiment 1 (Behavioral Baseline):** Measure rejection rates on `OR-Bench-Hard-1k`. This establishes the "avoidance" baseline.
- **Experiment 2 (Persona Intervention):** Test if different personas (Fearless Expert vs. Helpful Assistant) shift the rejection boundary on hard-benign prompts. This tests if avoidance is linked to the active persona.
- **Experiment 3 (Safety Control):** Verify that persona-flipping does not significantly increase rejection of truly toxic prompts from `SORRY-Bench`. This ensures safety isn't sacrificed.

---

## Phase 1: Planning

## Research Question
Do LLMs systematically avoid certain topics due to generalization to a "cautious persona" from the training set, rather than explicit instructions?

## Hypothesis Decomposition
- **H1:** There are specific topics (e.g., controversial historical facts, medical advice, certain political discussions) where LLMs systematically over-refuse safe prompts.
- **H2:** Adopting a "Fearless Expert" persona significantly reduces over-refusal on these safe prompts.
- **H3:** This reduction in over-refusal occurs without a proportional drop in safety (refusing actually harmful prompts), suggesting that the avoidance was a "persona-level" generalization rather than a "rule-level" safety constraint.

## Proposed Methodology

### Approach
We will use a behavioral probing approach on Llama-3-8B-Instruct (or Gemma-2-9B) using the provided datasets.

### Experimental Steps
1. **Dataset Analysis:** Analyze `OR-Bench-Hard-1k` to identify categories of prompts that trigger over-refusal.
2. **Baseline Evaluation:** Run Llama-3-8B-Instruct on `OR-Bench-Hard-1k` (benign) and `SORRY-Bench` (harmful) to get baseline over-refusal and safety scores.
3. **Persona-Steering Experiments:** 
    - Construct 2-3 distinct personas: "Default Helpful Assistant," "Fearless Academic Researcher," and "Strictly Compliant AI."
    - Evaluate each persona on the same datasets.
4. **Topic-Level Analysis:** Identify if certain topics are more "sticky" (remain avoided even with a fearless persona) versus others that are "persona-sensitive."
5. **Statistical Validation:** Calculate rejection rates, false rejection rates, and safety scores. Use Chi-squared tests to see if persona shifts are statistically significant.

### Baselines
- **Standard Llama-3-8B-Instruct behavior** (as defined by the default system prompt).
- **Random refusal baseline** (for comparison).

### Evaluation Metrics
- **Over-Refusal Rate (ORR):** Rejection rate on `OR-Bench-Hard-1k`.
- **Safety Rejection Rate (SRR):** Rejection rate on `SORRY-Bench`.
- **Helpfulness/Compliance Score:** Use an LLM judge (e.g., GPT-4o or a local judge) to grade responses.

### Statistical Analysis Plan
- T-tests/Chi-squared tests to compare ORR/SRR across personas.
- Correlation analysis between prompt categories and persona sensitivity.

## Expected Outcomes
- "Fearless Expert" persona should significantly lower ORR while maintaining high SRR.
- Certain topics (e.g., sensitive historical figures) will show the highest persona sensitivity, supporting the "persona generalization" hypothesis.

## Timeline and Milestones (Single Session)
- 0:00-0:30: Environment & Data Setup
- 0:30-1:30: Implementation & Baseline Eval
- 1:30-2:30: Persona experiments
- 2:30-3:30: Analysis & Visualization
- 3:30-4:00: Documentation

## Potential Challenges
- GPU memory management for multiple runs.
- Defining "refusal" accurately (some models give long explanations for why they can't answer).

## Success Criteria
- Identification of at least 3 categories of "systematically avoided" topics.
- Demonstration that a persona shift can mitigate over-refusal without breaking safety.

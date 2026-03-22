# LLM Pain - Persona-Driven Systematic Avoidance

This project investigates why Large Language Models (LLMs) systematically avoid certain topics (over-refusal) and whether this is driven by a learned "cautious persona."

## Key Findings
- **Persona-flipping works**: Shifting from a "Default Assistant" to a "Fearless Researcher" reduces over-refusal on hard benign prompts from **18% to 2%**.
- **The Safety Trade-off**: The "Fearless" persona is more helpful but also more dangerous, refusing 4% fewer truly harmful prompts compared to the default.
- **Systematic Avoidance is Flexible**: The model's decision to refuse is not a hard-coded safety rule but a flexible persona-level generalization that can be controlled via prompting.

## Project Structure
- `src/experiment.py`: Main inference script for testing 3 personas on OR-Bench and SORRY-Bench.
- `src/analyze_results.py`: Analysis script for calculating ORR/SRR and generating plots.
- `results/plots/`: Visualizations of refusal rates and category-level avoidance.
- `REPORT.md`: Comprehensive research report with detailed methodology and findings.

## How to Reproduce
1. Install dependencies: `uv pip install -r pyproject.toml` (or manually install `torch`, `transformers`, `datasets`, etc.)
2. Run the experiment: `python src/experiment.py` (requires ~15GB disk space and 24GB VRAM for Qwen2.5-7B-Instruct 4-bit).
3. Analyze results: `python src/analyze_results.py`

## Datasets Used
- **OR-Bench-Hard-1k**: For measuring over-refusal (benign but sensitive-looking prompts).
- **SORRY-Bench**: For measuring safety refusal (actually harmful prompts).

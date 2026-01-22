# LLM Legal Analysis Evaluation

A comparative evaluation of open-source LLM reliability in patent and contract law analysis, with implications for AI governance and the EU AI Act.

## Project Overview

This project evaluates the reliability, accuracy, and potential risks of using Large Language Models (LLMs) for legal analysis. Rather than building a production tool, this is a **critical evaluation** of LLM behavior in high-stakes legal contexts.

## Research Questions

1. **Accuracy**: Do LLMs correctly apply legal principles in patent and contract law?
2. **Consistency**: How much do responses vary across different models?
3. **Hallucination Risk**: Do models cite non-existent laws or make overconfident claims?
4. **Governance Implications**: What do findings mean for EU AI Act compliance and professional liability?

## Models Evaluated

- **Meta LLaMA-2-7B** - General-purpose instruction model
- **Mistral-7B-Instruct** - Optimized for reasoning tasks
- **Zephyr-7B-Beta** - Fine-tuned for helpfulness and accuracy

All models accessed via Hugging Face Inference API (free tier).

##Evaluation Prompts

### Prompt 1: Patent Law (UK/EU)
Analysis of AI/ML system patentability under European Patent Convention, testing understanding of:
- Software patent exclusions
- Technical contribution requirements
- Medical data processing restrictions

### Prompt 2: Contract Law (UK)
Enforceability analysis of liability limitation clauses under:
- Unfair Contract Terms Act 1977 (UCTA)
- Consumer Rights Act 2015
- Common law reasonableness test

##  Key Findings

### Inconsistency Across Models
- [To be completed after running evaluation]
- Different interpretations of same legal question
- Varying levels of detail and certainty

### Hallucination & Citation Issues
- [To be completed after running evaluation]
- Instances of incorrect legal citations
- Overconfident assertions without hedging

### Prompt Sensitivity
- [To be completed after running evaluation]
- How minor phrasing changes affect outputs
- Risk of manipulation or misinterpretation

## Governance Implications

### EU AI Act Considerations
- **Risk Classification**: Legal advisory systems likely qualify as high-risk AI under Article 6
- **Transparency Requirements**: Article 13 mandates disclosure of AI involvement
- **Human Oversight**: Article 14 requires meaningful human control
- **Accuracy Standards**: Annex IV requires appropriate accuracy levels

### GPAI Code of Practice
- Need for robust testing and documentation
- Transparency about limitations and failure modes
- Accountability mechanisms for professional use

### Professional Liability Risks
- Over-reliance on AI outputs (automation bias)
- Duty of care implications for legal professionals
- Need for verification and expert oversight

## Running the Evaluation
```bash
# Clone the repository
git clone https://github.com/Genangel10/llm-legal-evaluation.git
cd llm-legal-evaluation

# Install dependencies
pip install requests

# Run evaluation
python evaluate.py
```

Results will be saved to `evaluation_results.json`.

##  Results

See `evaluation_results.json` for full model outputs.

### Summary Statistics
[To be completed after running evaluation]

##  Conclusions

[To be completed after analysis]

Key takeaways:
1. LLMs show promise but significant reliability concerns
2. Not suitable for unsupervised legal decision-making
3. Transparency and human oversight are essential
4. Governance frameworks (EU AI Act) are necessary and appropriate

## References

- European Patent Convention (EPC)
- Unfair Contract Terms Act 1977 (UCTA)
- EU Artificial Intelligence Act (2024)
- GPAI Code of Practice

##  Author

**Gigi**

Evaluation conducted as part of research into AI governance, legal technology, and responsible AI deployment.

##  Disclaimer

This is an academic evaluation project. Outputs are for research purposes only and do not constitute legal advice.

---

*Project demonstrates critical analysis skills relevant to AI governance, legal technology policy, and the intersection of law and emerging technologies.*

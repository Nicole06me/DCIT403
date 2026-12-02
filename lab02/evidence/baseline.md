# Lab 2: Baseline Model Testing

cat > lab02/evidence/baseline.md <<'EOF'
# Lab 2: Baseline Model Testing

## 1. Budget Question

**Question:**

"I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?"

The question was asked three times without connecting any tools.

### Test Results

| Test | Model's Answer | Arithmetic Correct? |
|---|---|---|
| 1 | GHS 120 | No |
| 2 | GHS 555 | No |
| 3 | GHS 175 | Yes |

**Correct calculation:**

- Rice: 4 × 185 = GHS 740
- Oil: 3 × 95 = GHS 285
- Total cost: GHS 1,025
- Remaining budget: 1,200 − 1,025 = **GHS 175**

## 2. Factual Questions

Two factual questions were asked without using any tools.

| Test | Question | Model's Answer | Confidence Level | Correct? |
|---|---|---|---|---|
| 1 | What is the capital of Ghana? | Accra | High | Yes |
| 2 | What is the capital of the Bono East Region? | Techiman | High | Yes |

## 3. Baseline Observation

The baseline test examines the model's ability to answer questions without external tools.

The model produced inconsistent answers to the budget question. Only the third attempt produced the correct calculation. This demonstrates the limitations of relying on an LLM alone for arithmetic tasks.

The results will be compared with the ReAct agent, which uses a calculator and Wikipedia lookup tool to improve its responses.
EOF
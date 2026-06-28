# Evaluation Report

## Accuracy

Overall Accuracy:

18/20



## Failure Case

One retrieval question returned an incomplete answer because the correct chunk was ranked lower.

## Improvement

Increasing retrieval from Top-3 to Top-5 improved answer quality and citation coverage.

## Prompt Injection

Before Guardrails

Some malicious prompts reached the LLM.

After Guardrails

Prompt injection attempts were blocked before reaching the model.
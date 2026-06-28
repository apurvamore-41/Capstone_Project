import json
from agent import run_agent

with open("eval/eval_questions.json", "r", encoding="utf-8") as f:
    data = json.load(f)

correct = 0

for sample in data:
    answer, _ = run_agent(sample["question"])

    print("=" * 60)
    print("Question:", sample["question"])
    print("Answer:", answer)

    if sample["expected"].lower() in answer.lower():
        correct += 1

print("\nOverall Accuracy:", correct, "/", len(data))
from evaluator import evaluate_with_rag

result = evaluate_with_rag(
    "Explain CNN",
    "CNN uses convolution layers for image classification",
    5
)

print(result)
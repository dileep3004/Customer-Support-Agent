


import json


from evaluation_utils.rag_evaluator import evaluate_rag
from evaluation_utils.rag import rag_pipeline 


with open("evaluation_utils/rag_eval_dataset.json") as f:
    dataset = json.load(f)


results = evaluate_rag(dataset, rag_pipeline)

print("RAG Evaluation Results")

for k,v in results.items():
    print(k, ":", round(v,3))
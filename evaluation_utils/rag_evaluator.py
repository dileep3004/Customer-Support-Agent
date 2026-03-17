import json
import numpy as np

from .retrieval_metrics import (
    precision_at_k,
    recall_at_k,
    reciprocal_rank,
    hit_rate
)

from .generation_metrics import (
    exact_match,
    f1_score,
    semantic_similarity
)


def evaluate_rag(dataset, rag_pipeline):

    precision_scores = []
    recall_scores = []
    mrr_scores = []
    hit_scores = []

    em_scores = []
    f1_scores = []
    sim_scores = []

    for sample in dataset:

        query = sample["query"]
        ground_truth = sample["ground_truth_answer"]
        relevant_docs = sample["relevant_docs"]

        result = rag_pipeline(query)

        retrieved_docs = result["docs"]
        generated_answer = result["answer"]
        print("\nQUERY:", query)
        print("Retrieved Docs:", retrieved_docs)
        print("Relevant Docs:", relevant_docs)
        precision_scores.append(
            precision_at_k(retrieved_docs, relevant_docs)
        )

        recall_scores.append(
            recall_at_k(retrieved_docs, relevant_docs)
        )

        mrr_scores.append(
            reciprocal_rank(retrieved_docs, relevant_docs)
        )

        hit_scores.append(
            hit_rate(retrieved_docs, relevant_docs)
        )

        em_scores.append(
            exact_match(generated_answer, ground_truth)
        )

        f1_scores.append(
            f1_score(generated_answer, ground_truth)
        )

        sim_scores.append(
            semantic_similarity(generated_answer, ground_truth)
        )

    results = {

        "Precision@K": np.mean(precision_scores),
        "Recall@K": np.mean(recall_scores),
        "MRR": np.mean(mrr_scores),
        "HitRate@K": np.mean(hit_scores),

        "ExactMatch": np.mean(em_scores),
        "F1": np.mean(f1_scores),
        "SemanticSimilarity": np.mean(sim_scores)
    }

    return results
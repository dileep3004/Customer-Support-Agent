
import os
import warnings
import logging

# silence warnings
warnings.filterwarnings("ignore")

# disable tokenizer parallel warnings
os.environ["TOKENIZERS_PARALLELISM"] = "false"

# disable HF progress bars
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"

# disable HF telemetry
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"

# silence sentence-transformers logs
logging.getLogger("sentence_transformers").setLevel(logging.ERROR)

# silence transformers logs
from transformers import logging as hf_logging
hf_logging.set_verbosity_error()

import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from app.graph import build_graph

# embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

graph = build_graph()


def similarity(a, b):
    emb1 = model.encode([a])
    emb2 = model.encode([b])

    return cosine_similarity(emb1, emb2)[0][0]


def keyword_score(answer, keywords):

    answer = answer.lower()

    hits = sum(1 for k in keywords if k in answer)

    return hits / len(keywords)


def evaluate_agent(dataset):

    route_correct = []
    similarity_scores = []
    keyword_scores = []

    for sample in dataset:

        query = sample["query"]

        result = graph.invoke({"query": query})

        answer = result["response"]
        route = result["route"]

        # route accuracy
        route_correct.append(route == sample["expected_route"])

        # semantic similarity
        similarity_scores.append(
            similarity(answer, sample["ground_truth"])
        )

        # keyword coverage
        keyword_scores.append(
            keyword_score(answer, sample["expected_keywords"])
        )

        print("\nQuery:", query)
        print("Route:", route)
        print("Answer:", answer)

    results = {
        "RouteAccuracy": np.mean(route_correct),
        "AnswerSimilarity": np.mean(similarity_scores),
        "KeywordCoverage": np.mean(keyword_scores),
    }

    return results


if __name__ == "__main__":

    with open("agent_test_dataset.json") as f:
        dataset = json.load(f)

    results = evaluate_agent(dataset)

    print("\n===== Agent Evaluation =====")

    for k, v in results.items():
        print(f"{k}: {round(v,3)}")
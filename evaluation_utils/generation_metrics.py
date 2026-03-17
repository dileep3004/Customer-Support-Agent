from collections import Counter
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer


def exact_match(pred, truth):
    return int(pred.strip().lower() == truth.strip().lower())


def f1_score(pred, truth):

    pred_tokens = pred.lower().split()
    truth_tokens = truth.lower().split()

    common = Counter(pred_tokens) & Counter(truth_tokens)
    num_same = sum(common.values())

    if num_same == 0:
        return 0

    precision = num_same / len(pred_tokens)
    recall = num_same / len(truth_tokens)

    return 2 * precision * recall / (precision + recall)


model = SentenceTransformer("all-MiniLM-L6-v2")

def semantic_similarity(pred, truth):

    emb1 = model.encode([pred])
    emb2 = model.encode([truth])

    return cosine_similarity(emb1, emb2)[0][0]
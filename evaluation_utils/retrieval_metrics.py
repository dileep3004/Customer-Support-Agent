from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")


def is_relevant(doc, relevant_docs, threshold=0.7):

    doc_emb = model.encode([doc])

    for rel_doc in relevant_docs:
        rel_emb = model.encode([rel_doc])
        score = cosine_similarity(doc_emb, rel_emb)[0][0]

        if score > threshold:
            return True

    return False


def precision_at_k(retrieved_docs, relevant_docs, k=3):

    retrieved_k = retrieved_docs[:k]

    relevant_count = sum(
        is_relevant(doc, relevant_docs) for doc in retrieved_k
    )

    return relevant_count / k


def recall_at_k(retrieved_docs, relevant_docs, k=3):

    retrieved_k = retrieved_docs[:k]

    relevant_found = sum(
        is_relevant(doc, relevant_docs) for doc in retrieved_k
    )

    return relevant_found / len(relevant_docs)


def reciprocal_rank(retrieved_docs, relevant_docs):

    for i, doc in enumerate(retrieved_docs):
        if is_relevant(doc, relevant_docs):
            return 1 / (i + 1)

    return 0


def hit_rate(retrieved_docs, relevant_docs, k=3):

    retrieved_k = retrieved_docs[:k]

    for doc in retrieved_k:
        if is_relevant(doc, relevant_docs):
            return 1

    return 0
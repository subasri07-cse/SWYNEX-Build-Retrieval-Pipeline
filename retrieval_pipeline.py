import csv
import re
import math
from collections import Counter

def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def load_documents(filename):
    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required = {
            "document_id", "section", "text",
            "question", "expected_answer"
        }

        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Required columns are missing")

        documents = list(reader)

    return documents

def build_index(documents):
    index = []

    for doc in documents:
        text = doc["text"].strip()

        if text:
            index.append({
                "document_id": doc["document_id"],
                "section": doc["section"],
                "text": text,
                "tokens": tokenize(text)
            })

    return index

def retrieve(query, index, top_k=3):
    query_tokens = tokenize(query)

    if not query_tokens:
        return []

    document_frequency = Counter()

    for doc in index:
        document_frequency.update(set(doc["tokens"]))

    total_docs = len(index)

    def vector(tokens):
        counts = Counter(tokens)
        result = {}

        for word, count in counts.items():
            if word in document_frequency:
                idf = math.log(
                    (1 + total_docs) /
                    (1 + document_frequency[word])
                ) + 1

                result[word] = (1 + math.log(count)) * idf

        return result

    query_vector = vector(query_tokens)
    query_norm = math.sqrt(
        sum(value ** 2 for value in query_vector.values())
    )

    if query_norm == 0:
        return []

    results = []

    for doc in index:
        doc_vector = vector(doc["tokens"])

        doc_norm = math.sqrt(
            sum(value ** 2 for value in doc_vector.values())
        )

        dot_product = sum(
            query_vector.get(word, 0) * value
            for word, value in doc_vector.items()
        )

        score = (
            dot_product / (query_norm * doc_norm)
            if doc_norm else 0
        )

        if score > 0:
            results.append({
                "document_id": doc["document_id"],
                "section": doc["section"],
                "excerpt": doc["text"],
                "score": round(score, 4)
            })

    results.sort(
        key=lambda x: (-x["score"], x["document_id"])
    )

    return results[:top_k]


if __name__ == "__main__":
    documents = load_documents("practice-data.csv")

    index = build_index(documents)

    query = input("Enter your question: ")

    results = retrieve(query, index)

    print("\nRetrieved Results:")

    for result in results:
        print(result)

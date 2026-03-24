import json
import sys
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import normalize
from rapidfuzz import process, fuzz

# -------------------------
# CONFIGURATION
# -------------------------
SEMANTIC_MODEL = "multi-qa-mpnet-base-dot-v1"
THRESHOLD = 0.65
SEMANTIC_WEIGHT = 0.7
FUZZY_WEIGHT = 0.3

# -------------------------
# LOAD MODEL
# -------------------------
model = SentenceTransformer(SEMANTIC_MODEL)


# -------------------------
# TEXT CLEANING
# -------------------------
def clean_text_list(text_list):
    return [
        str(text).lower().strip().replace('"', '')
        for text in text_list
    ]


# -------------------------
# JSON INPUT
# -------------------------
def get_json_list(prompt):
    try:
        user_input = input(prompt)
        parsed = json.loads(user_input)

        if not isinstance(parsed, list):
            raise ValueError("Input must be a JSON list.")

        return parsed

    except Exception as e:
        print("Invalid JSON input.")
        sys.exit(1)


# -------------------------
# EMBEDDING FUNCTION
# -------------------------
def get_embeddings(text_list):
    embeddings = model.encode(text_list, convert_to_numpy=True)
    return normalize(embeddings)


# -------------------------
# MAIN
# -------------------------
if __name__ == "__main__":

    source = get_json_list("Enter source list (JSON format):\n")
    target = get_json_list("\nEnter target list (JSON format):\n")

    source = clean_text_list(source)
    target = clean_text_list(target)

    # Semantic embeddings
    source_embeddings = get_embeddings(source)
    target_embeddings = get_embeddings(target)

    semantic_matrix = cosine_similarity(
        target_embeddings,
        source_embeddings
    )

    results = []

    for i, target_text in enumerate(target):

        best_score = 0
        best_match = None

        for j, source_text in enumerate(source):

            # Semantic score
            semantic_score = semantic_matrix[i][j]

            # Fuzzy score (0–1 scale)
            fuzzy_score = fuzz.token_set_ratio(
                target_text,
                source_text
            ) / 100

            # Hybrid score
            final_score = (
                SEMANTIC_WEIGHT * semantic_score +
                FUZZY_WEIGHT * fuzzy_score
            )

            if final_score > best_score:
                best_score = final_score
                best_match = source_text

        matched = best_match if best_score >= THRESHOLD else None

        results.append({
            "target": target_text,
            "matched": matched,
            "score": round(float(best_score), 4)
        })

    print("\nFinal Hybrid Matching Results:\n")
    print(json.dumps(results))


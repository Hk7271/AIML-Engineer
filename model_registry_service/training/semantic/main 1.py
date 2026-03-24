import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class DocumentClassifier:
    def __init__(self):
        # Load model once
        self.model = SentenceTransformer("all-mpnet-base-v2")

        # Thresholds
        self.similarity_threshold = 0.15
        self.margin_threshold = 0.05

    def classify(self, tags, documents):
        """
        Main method that returns clustered documents
        """

        # Step 1: Prepare tag descriptions
        tag_texts = [
            f"This document discusses {tag} and related topics."
            for tag in tags
        ]

        # Step 2: Extract document texts
        doc_texts = [doc["content"] for doc in documents]

        # Step 3: Generate embeddings
        doc_embeddings = self.model.encode(doc_texts, normalize_embeddings=True)
        tag_embeddings = self.model.encode(tag_texts, normalize_embeddings=True)

        # Step 4: Compute similarity
        similarity_matrix = cosine_similarity(doc_embeddings, tag_embeddings)

        # Step 5: Assign tags
        cluster_dict = {}

        for i, doc in enumerate(documents):

            similarities = similarity_matrix[i]

            max_similarity = np.max(similarities)
            best_index = np.argmax(similarities)

            # Calculate margin
            if len(similarities) > 1:
                sorted_scores = np.sort(similarities)
                margin = sorted_scores[-1] - sorted_scores[-2]
            else:
                margin = max_similarity

            # Decision rule
            if max_similarity < self.similarity_threshold or margin < self.margin_threshold:
                best_tag = "other documents"
            else:
                best_tag = tags[best_index]

            # Store result
            if best_tag not in cluster_dict:
                cluster_dict[best_tag] = []

            cluster_dict[best_tag].append({
                "id": doc["id"],
                "tag": [best_tag]
            })

        # Step 6: Keep tag order consistent
        output = [cluster_dict[tag] for tag in tags if tag in cluster_dict]

        if "other documents" in cluster_dict:
            output.append(cluster_dict["other documents"])

        return output, similarity_matrix

if __name__ == "__main__":

    # -----------------------------
    # 1. Take Tags from User
    # -----------------------------
    user_input = input("Enter tags (comma separated): ")
    tags = [tag.strip() for tag in user_input.split(",")]

    # -----------------------------
    # 2. Take Documents from User
    # -----------------------------
    documents = []
    id_set = set()

    num_docs = int(input("Enter number of documents: "))

    for _ in range(num_docs):
        doc_id = int(input("Enter document id: "))

        if doc_id in id_set:
            raise ValueError("Repeated ID not allowed")

        id_set.add(doc_id)

        content = input("Enter document content: ")

        documents.append({
            "id": doc_id,
            "content": content
        })

    # -----------------------------
    # 3. Run Classifier
    # -----------------------------
    classifier = DocumentClassifier()
    output, similarity_matrix = classifier.classify(tags, documents)

    print("\nFinal Output:")
    print(output)

    print("\nSimilarity Matrix:")
    print(similarity_matrix)
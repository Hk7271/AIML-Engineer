from .base_executor import BaseExecutor
from sentence_transformers import SentenceTransformer, util
import torch

class SemanticExecutor(BaseExecutor):
    def __init__(self, config: dict):

        self.base_model = config.get("base_model","all-MiniLM-l6-v2")
        self.similarity_threshold = config.get("similarity_threshold",0.15)
        self.margin_threshold = config.get("margin_threshold",0.05)
        self.model = SentenceTransformer(self.base_model)
    
    def predict(self, input_data: dict) -> dict:

        tags = input_data.get("tags", [])
        documents = input_data.get("documents", [])

        if not tags or not documents:
            raise ValueError("Both 'tags' and 'documents' are required")

        tag_embeddings = self.model.encode(tags, convert_to_tensor=True)

        doc_texts = [doc["content"] for doc in documents]
        doc_ids = [doc["id"] for doc in documents]

        doc_embeddings = self.model.encode(doc_texts, convert_to_tensor=True)

        similarity_matrix = util.cos_sim(doc_embeddings, tag_embeddings)

        clusters = {tag: [] for tag in tags}
        clusters["uncategorized"] = []

        for doc_index, doc_id in enumerate(doc_ids):

            similarities = similarity_matrix[doc_index]

            best_tag_index = torch.argmax(similarities).item()
            best_score = similarities[best_tag_index].item()

            sorted_scores = torch.sort(similarities, descending=True).values
            second_score = sorted_scores[1].item() if len(sorted_scores) > 1 else 0

            if (
                best_score >= self.similarity_threshold and
                (best_score - second_score) >= self.margin_threshold
            ):
                clusters[tags[best_tag_index]].append({
                    "id": doc_id,
                    "content": documents[doc_index]["content"]
                })
            else:
                clusters["uncategorized"].append({
                    "id": doc_id,
                    "content": documents[doc_index]["content"]
                })

        return {
            "clusters": clusters
        }
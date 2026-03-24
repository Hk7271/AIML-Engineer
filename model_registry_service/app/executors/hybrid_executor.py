from .base_executor import BaseExecutor
from sentence_transformers import SentenceTransformer, util
from rapidfuzz import fuzz
import torch

class HybridExecutor(BaseExecutor):

    def __init__(self, config: dict):

        self.base_model = config.get("base_model", "all-MiniLM-L6-v2")
        self.semantic_weight = config.get("semantic_weight", 0.7)
        self.fuzzy_weight = config.get("fuzzy_weight", 0.3)
        self.similarity_threshold = config.get("similarity_threshold", 0.5)

        self.model = SentenceTransformer(self.base_model)
    
    def predict(self, input_data: dict) -> dict:
        source_docs = input_data.get("source_documents", [])
        target_docs = input_data.get("target_documents", [])

        if not source_docs or not target_docs:
            raise ValueError("Both 'source_documents' and 'target_documents' are required")

        source_texts = [doc["content"] for doc in source_docs]
        target_texts = [doc["content"] for doc in target_docs]

        source_ids = [doc["id"] for doc in source_docs]
        target_ids = [doc["id"] for doc in target_docs]

       
        source_embeddings = self.model.encode(source_texts, convert_to_tensor=True)
        target_embeddings = self.model.encode(target_texts, convert_to_tensor=True)
        
        semantic_matrix = util.cos_sim(source_embeddings, target_embeddings)

        matches = []

        for i, source_id in enumerate(source_ids):

            best_score = 0
            best_target_index = None

            for j, target_id in enumerate(target_ids):

                semantic_score = semantic_matrix[i][j].item()

                fuzzy_score = fuzz.token_set_ratio(
                    source_texts[i],
                    target_texts[j]
                ) / 100.0

                combined_score = (
                    self.semantic_weight * semantic_score +
                    self.fuzzy_weight * fuzzy_score
                )

                if combined_score > best_score:
                    best_score = combined_score
                    best_target_index = j

            if best_target_index is not None and best_score >= self.similarity_threshold:
                matches.append({
                    "source_id": source_id,
                    "matched_target_id": target_ids[best_target_index],
                    "score": round(best_score, 4)
                })
            else:
                matches.append({
                    "source_id": source_id,
                    "matched_target_id": None,
                    "score": round(best_score, 4)
                })

        return {
            "matches": matches
        }

        
        
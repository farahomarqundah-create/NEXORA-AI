
from transformers import pipeline
import torch
import re

class NERAgent:

    def __init__(self):
        self.device = 0 if torch.cuda.is_available() else -1

        self.ner = pipeline(
            "token-classification",
            model="dslim/bert-base-NER",
            aggregation_strategy="simple",
            device=self.device
        )

        self.scientific_terms = [
            "artificial intelligence",
            "machine learning",
            "deep learning",
            "computer vision",
            "natural language processing",
            "large language models",
            "generative AI",
            "neural networks",
            "convolutional neural networks",
            "transformers",
            "retrieval augmented generation",
            "reinforcement learning",
            "data science",
            "robotics",
            "image classification",
            "object detection",
            "semantic search"
        ]

    def extract(self, text):
        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")

        entities = self.ner(text)

        named_entities = [
            {
                "entity": item["word"],
                "type": item["entity_group"],
                "confidence": float(item["score"])
            }
            for item in entities
            if item["score"] >= 0.70
        ]

        lower_text = text.lower()

        terms = [
            term for term in self.scientific_terms
            if re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", lower_text)
        ]

        return {
            "named_entities": named_entities,
            "scientific_terms": terms
        }

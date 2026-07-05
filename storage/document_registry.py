import json
import os
from typing import List, Dict


class DocumentRegistry:
    def __init__(self, registry_path: str = "data/documents.json"):
        self.registry_path = registry_path
        self._create_registry()

    def _create_registry(self):
        os.makedirs(os.path.dirname(self.registry_path), exist_ok=True)
        
        if not os.path.exists(self.registry_path):
            with open(self.registry_path, "w") as f:
                json.dump([], f)

    def get_all(self) -> List[Dict]:
        with open(self.registry_path, "r") as f:
            return json.load(f)

    def save(self, documents: List[Dict]):
        with open(self.registry_path, "w") as f:
            json.dump(
                documents,
                f,
                indent=4
            )

    def add(self, document: Dict):
        documents = self.get_all()
        documents.append(document)
        self.save(documents)

    def exists(self, filename: str) -> bool:
        documents = self.get_all()
        return any(
            doc["name"] == filename
            for doc in documents
        )

    def find_by_name(self, filename: str):
        documents = self.get_all()
        for document in documents:
            if document["name"] == filename:
                return document
        return None

    def remove(self, document_id: str):
        documents = self.get_all()
        documents = [
            doc
            for doc in documents
            if doc["id"] != document_id
        ]
        self.save(documents)

    def count(self):
        return len(
            self.get_all()
        )
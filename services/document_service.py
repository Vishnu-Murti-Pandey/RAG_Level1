import uuid
from datetime import datetime, timezone

from storage.document_registry import DocumentRegistry


class DocumentService:
    def __init__(self):
        self.registry = DocumentRegistry()

    def register_document(
        self,
        filename: str,
        pages: int,
        chunks: int,
        file_size: int,
    ):

        document = {
            "id": str(uuid.uuid4()),
            "name": filename,
            "pages": pages,
            "chunks": chunks,
            "size": file_size,
            "uploaded_at": datetime.now(timezone.utc).isoformat()
        }

        self.registry.add(document)
        return document

    def get_documents(self):
        return self.registry.get_all()

    def document_exists(self, filename):
        return self.registry.exists(filename)

    def delete_document(self, document_id):
        self.registry.remove(document_id)

    def count_documents(self):
        return self.registry.count()
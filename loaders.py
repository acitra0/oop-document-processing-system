from document import Document
from abc import ABC, abstractmethod
import json

class DocumentLoader(ABC):

    @abstractmethod
    def load(self, path):
        pass

class TextLoader(DocumentLoader):
    
    def load(self, path: Path) -> Document:
        content = path.read_text(encoding="utf-8")
        title = path.stem
        file_type = path.suffix

        if not content.strip():
            raise ValueError("File cannot be empty.")

        return Document(title, path, file_type, content)

class JSONLoader(DocumentLoader):

    def load(self, path):
        raw_data = path.read_text(encoding="utf-8")
        data = json.loads(raw_data)
        file_type = path.suffix


        if not isinstance(data, dict):
            raise ValueError("Not a dictionary.")

        if "title" not in data or "content" not in data:
            raise ValueError("JSON must contain both title and content.")

        title = data["title"]
        content = data["content"]

        if not isinstance(title, str) or not isinstance(content, str):
            raise ValueError("Title and content must be strings.")

        if not title.strip() or not content.strip():
            raise ValueError("Title and content cannot be empty. ")

        return Document(title, path, file_type, content)
"""
Base class for source connectors
"""
from abc import ABC, abstractmethod
from typing import List
from core.models import Document


class BaseSourceConnector(ABC):
    """Base connector interface"""
    
    @abstractmethod
    async def fetch(self, query: str, **kwargs) -> List[Document]:
        """Fetch documents from source"""
        pass
    
    def _create_document(self, id: str, source: str, source_url: str, 
                        title: str, content: str, **kwargs) -> Document:
        """Helper to create document"""
        return Document(
            id=id,
            source=source,
            source_url=source_url,
            title=title,
            content=content,
            company_name=kwargs.get("company_name"),
            location=kwargs.get("location"),
            published_at=kwargs.get("published_at"),
            metadata=kwargs.get("metadata", {})
        )

from pydantic import BaseModel


class FileType(BaseModel):
    name: str
    title: str
    description: str | None

class FileTypeRequest(BaseModel):
    mask: str
    name: str
    description: str | None

class CollectionInfo(BaseModel):
    collection_id: int
    collection_name: str
    title: str
    description: str | None
    file_types: list[FileTypeRequest] = []
    tags: list[str] = []

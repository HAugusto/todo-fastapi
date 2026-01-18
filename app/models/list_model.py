from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
from pydantic import field_serializer
import uuid

class ListBase(SQLModel):
    title: str = Field(max_length=64, index=True)
    items: int = Field(default=0, nullable=False, index=True)

class List(ListBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True, nullable=False, index=True)
    createdAt: datetime = Field(default_factory=datetime.now, nullable=False)
    updatedAt: Optional[datetime] = Field(default=None, nullable=True)

class ListCreate(ListBase):
    pass

class ListUpdate(SQLModel):
    pass

class ListRead(ListBase):
    id: uuid.UUID
    createdAt: datetime
    updatedAt: Optional[datetime]

    @field_serializer('id')
    def serialize(self, id: uuid.UUID, _info):
        return str(id)
    
    model_config = {
        "from_attributes": True  # ainda necessário para converter de SQLModel/ORM
    }
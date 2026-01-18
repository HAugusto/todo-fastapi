from fastapi import APIRouter, HTTPException
from typing import List as ListType
from app.models.list_model import *
import uuid

router = APIRouter(
    prefix='/lists',
    tags=['lists'],
    responses={404: {"description": "List not found"}}
)

fake_lists: ListType[dict] = []

@router.post('/', response_model=ListRead, status_code=201)
async def createList(list: ListCreate):
    newList = List(**list.model_dump())

    if(newList.id is None):
        newList.id = uuid.uuid4()

    fake_lists.append(newList)
    return newList.model_dump(mode='json')

@router.get('/', response_model=ListType[ListRead], status_code=201)
async def readLists():
    return [ListRead(**lst) for lst in fake_lists]

@router.get('/{id}', response_model=ListRead)
async def readList(id: uuid.UUID):
    print({id})
    for lst in fake_lists:
        if lst.id == id:
            return lst.model_dump(mode='json')
    raise HTTPException(status_code=404, detail='List not found')
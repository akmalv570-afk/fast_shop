from fastapi import Path, APIRouter
from typing import Annotated

router = APIRouter(prefix="/items", tags=["items"])

@router.get("")
def get_items():
    return [
        "Item 1",
        "Item 2",
        "Item 3",
        "Item 4",
        "Item 5",

    ]

@router.get("/lates")
def get_lates():
    return {
        "items": {
            "id" : "0",
            "name" : "lates"
        }
    }

@router.get("/{item_id}")
def get_item_id(item_id:  Annotated[int, Path(..., gt=0, lt=1_000_000)]):
    return {"item_id": {
        "id": item_id,
    }}

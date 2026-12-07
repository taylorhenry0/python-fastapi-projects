from fastapi import APIRouter
from .models import Item
router = APIRouter()
@router.post("/items")
def create_item(item: Item):
    return {"item": item, "status": "created"}

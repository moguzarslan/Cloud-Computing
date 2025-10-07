from fastapi import APIRouter, HTTPException
from dynatrace import Dynatrace
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

router = APIRouter()
dt = Dynatrace(
    environment_url=os.getenv("DT_ENVIRONMENT_URL"),
    api_token=os.getenv("DT_API_TOKEN")
)

@router.get("/items")
async def get_items():
    # Send custom event for items list
    dt.events.create(
        event_type="CUSTOM_INFO",
        title="Items List Retrieved",
        description="The complete list of items was requested",
        properties={
            "operation": "list"
        }
    )
    
    # Simulate some processing time
    items = [
        {"id": 1, "name": "Item 1"},
        {"id": 2, "name": "Item 2"},
        {"id": 3, "name": "Item 3"}
    ]
    return items

@router.get("/items/{item_id}")
async def get_item(item_id: int):
    # Send custom event for single item
    dt.events.create(
        event_type="CUSTOM_INFO",
        title="Single Item Retrieved",
        description=f"Item with ID {item_id} was requested",
        properties={
            "operation": "get",
            "item_id": item_id
        }
    )
    
    if item_id < 1 or item_id > 3:
        # Send error event
        dt.events.create(
            event_type="CUSTOM_ERROR",
            title="Item Not Found",
            description=f"Item with ID {item_id} was not found",
            properties={
                "operation": "get",
                "item_id": item_id
            }
        )
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, "name": f"Item {item_id}"} 
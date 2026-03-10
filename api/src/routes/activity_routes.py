from fastapi import APIRouter, HTTPException, Request
from src.controllers.activity_controller import publish_activity
router = APIRouter()

@router.post("/activities")
async def create_activity(request: Request):

    data = await request.json()

    try:
        publish_activity(data)
        return {"message": "Event received and queued"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
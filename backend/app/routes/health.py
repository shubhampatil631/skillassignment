from fastapi import APIRouter, Request

router = APIRouter()

@router.get('/health')
async def health():
    return {"status": "ok"}

@router.get('/health/database')
async def health_db(request: Request):
    db = getattr(request.app.state, 'db', None)
    if db:
        try:
            # simple list_collection_names call as a lightweight check
            await db.list_collection_names(limit=1)
            return {"database": "ok"}
        except Exception as e:
            return {"database": "error", "detail": str(e)}
    return {"database": "not_connected"}

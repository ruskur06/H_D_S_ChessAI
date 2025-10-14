from fastapi import APIRouter


router = APIRouter(prefix="/videos", tags=["videos"])


@router.get(":health", summary="Videos subsystem health")
def videos_health() -> dict:
    return {"status": "Ok"}
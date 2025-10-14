from fastapi import APIRouter


router = APIRouter(prefix="", tags=["health"])

@router.get("/health", summary="Service Healthcheck")
def healthcheck() -> dict:
    return {"status": "Ok"}
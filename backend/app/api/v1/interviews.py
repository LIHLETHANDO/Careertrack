from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_interviews():
    """List interviews. Implement query params for filtering/pagination."""
    raise NotImplementedError

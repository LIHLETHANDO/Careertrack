from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_analytics():
    """List analytics. Implement query params for filtering/pagination."""
    raise NotImplementedError

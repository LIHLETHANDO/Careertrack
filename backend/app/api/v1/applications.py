from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_applications():
    """List applications. Implement query params for filtering/pagination."""
    raise NotImplementedError

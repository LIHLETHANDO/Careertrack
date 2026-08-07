from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_ai():
    """List ai. Implement query params for filtering/pagination."""
    raise NotImplementedError

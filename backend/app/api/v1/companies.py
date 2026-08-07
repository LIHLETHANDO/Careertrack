from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_companies():
    """List companies. Implement query params for filtering/pagination."""
    raise NotImplementedError

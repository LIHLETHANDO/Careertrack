from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_skills():
    """List skills. Implement query params for filtering/pagination."""
    raise NotImplementedError

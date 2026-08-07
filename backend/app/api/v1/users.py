from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_users():
    """List users. Implement query params for filtering/pagination."""
    raise NotImplementedError

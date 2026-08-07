from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_assessments():
    """List assessments. Implement query params for filtering/pagination."""
    raise NotImplementedError

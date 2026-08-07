from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def list_documents():
    """List documents. Implement query params for filtering/pagination."""
    raise NotImplementedError

from fastapi import APIRouter

router = APIRouter()


@router.post("/register")
def register():
    """Register a new user."""
    raise NotImplementedError


@router.post("/login")
def login():
    """Authenticate a user and issue JWT tokens."""
    raise NotImplementedError


@router.post("/logout")
def logout():
    """Invalidate the current session/refresh token."""
    raise NotImplementedError


@router.post("/refresh")
def refresh():
    """Issue a new access token from a refresh token."""
    raise NotImplementedError


@router.get("/me")
def get_current_user():
    """Return the currently authenticated user's profile."""
    raise NotImplementedError

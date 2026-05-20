from fastapi import APIRouter
from users.schema import CreateUser
from users.servis import create_user

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/create")
def create(user: CreateUser):
    return create_user(user_in=user)



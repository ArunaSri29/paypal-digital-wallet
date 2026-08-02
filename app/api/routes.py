from fastapi import APIRouter
from app.schemas.user import UserCreate

router = APIRouter()
users = []


@router.get("/")
def home():
    return {
        "message": "Welcome to VaultPay API"
    }

@router.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@router.get("/about")
def about():
    return {
        "project": "VaultPay",
        "version": "1.0.0"
    }

@router.post("/users")
def create_user(user: UserCreate):

    user_data = {
        "name": user.name,
        "email": user.email
    }

    users.append(user_data)

    return {
        "message": "User created successfully",
        "user": user_data
    }

@router.get("/users")
def get_users():
    return users
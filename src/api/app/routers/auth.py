from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from dependencies import get_auth_service
from services.auth_service import(
    AuthService,
    InvalidCredentialsError
)

router = APIRouter(
    prefix="/api/auth",
    tags=["auth"]
)


class LoginRequest(BaseModel):
    email: str 
    password: str


@router.post("/login")
def login(
    data: LoginRequest,
    auth_service: AuthService = Depends(get_auth_service)
):
    try:
        customer = auth_service.login(data.email, data.password)

    except InvalidCredentialsError:
        raise HTTPException(status_code=401, detail="E-Mail oder Passwort falsch") 
        
    return {
        "message": "Login erfolgreich",
        "customer_id": customer.customer_id,
        "customer_name": customer.customer_name,
        "email": customer.email
    }
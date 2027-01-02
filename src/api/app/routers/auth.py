from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr, Field
from dependencies import get_auth_service
from services.auth_service import(
    AuthService,
    InvalidCredentialsError,
    EmailAlreadyRegisteredError
)

router = APIRouter(
    prefix="/api/auth",
    tags=["auth"]
)


class UserRegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    customer_name: str = Field(min_length=1)

class RegisterResponse(BaseModel):
    message : str
    customer_id: int
    customer_name: str
    email: str


class LoginRequest(BaseModel):
    email: str 
    password: str

@router.post("/register")
def create_user_via_register(
    data: UserRegisterRequest,
    auth_service: AuthService = Depends(get_auth_service)
) -> RegisterResponse:

    try:
        customer = auth_service.register(data.email, data.password, data.customer_name)

    except EmailAlreadyRegisteredError: 
        raise HTTPException(status_code=400, detail="E-Mail ist bereits registriert")

    return RegisterResponse(
        message="Registrierung erfolgreich",
        customer_id=customer.customer_id,
        customer_name=customer.customer_name,
        email=customer.email,
    )
    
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
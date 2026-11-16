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


class UserRegisterRequest(BaseModel):
    email: str
    password: str
    customer_name: str


class LoginRequest(BaseModel):
    email: str 
    password: str

#TODO: Responsemodell verwenden, da passwort noch mit übergeben wird, überprüfen, dass email richtig übergeben wird. 
@router.post("/register")
def create_user_via_register(
    data: UserRegisterRequest,
    session: Session = Depends(get_session)
) -> Customer:
    
    customer = session.exec(
        select(Customer).where(Customer.email == data.email)
    ).first()

    if customer:
        raise HTTPException(
        status_code=400,
        detail="E-Mail ist bereits registriert"
        )

    db_customer = Customer.model_validate(data)
    session.add(db_customer)    
    session.commit()
    session.refresh(db_customer)
    return db_customer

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
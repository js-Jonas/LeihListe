from sqlmodel import Session, select
from models import Customer
from security import verify_password

class InvalidCredentialsError(Exception): ...

class AuthService:
    def __init__(self, session: Session):
        self.session = session

    def login(self, email: str, password: str) -> Customer:

        customer = self.session.exec(
        select(Customer).where(Customer.email == email)
        ).first()

        if not customer: 
            raise InvalidCredentialsError()
        
        if not verify_password(password, customer.password_hash):
            raise InvalidCredentialsError()

        return customer

        


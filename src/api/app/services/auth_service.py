from sqlmodel import Session, select
from models import Customer
from security import verify_password, hash_password


class InvalidCredentialsError(Exception): ...

class EmailAlreadyRegisteredError(Exception): ...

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

    def register(self, email: str, password: str, customer_name: str) -> Customer:

        customer = self.session.exec(
            select(Customer).where(Customer.email == email)
        ).first()

        if customer: 
            raise EmailAlreadyRegisteredError()

        customer = Customer(
        customer_name=customer_name,
        email=email,
        password_hash=hash_password(password),
        )

        self.session.add(customer)    
        self.session.commit()
        self.session.refresh(customer)
        return customer
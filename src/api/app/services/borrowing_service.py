from datetime import date, timedelta
from sqlmodel import Session, select
from models import Borrowing, Item 

LOAN_PERIOD = timedelta(days=7)

class ItemNotFoundError(Exception): ...
class ItemAlreadyBorrowedError(Exception): ...
class ItemNotBorrowedError(Exception): ...

class BorrowingService: 
    def __init__(self, session: Session):
        self.session = session
    
    def borrow_item(self, item_id: int) -> Item:
        item = self._get_item(item_id)
        if item.isBorrowed: 
            raise ItemAlreadyBorrowedError()
        
        today = date.today()
        item.isBorrowed = True 
        self.session.add(Borrowing(
            item_id=item.id,
            borrowing_date=today,
            due_date= today + LOAN_PERIOD,
            return_date=None,
        ))
        self.session.commit()
        self.session.refresh(item)
        return item

    def return_item(self, item_id: int) -> Item:
        item = self._get_item(item_id)
        if not item.isBorrowed:
            raise ItemNotBorrowedError()
        
        borrowing = self._get_open_borrowing(item_id)
        item.isBorrowed = False
        borrowing.return_date = date.today()
        self.session.commit()
        self.session.refresh(item)
        return item 
    
    def _get_item(self, item_id: int) -> Item:
        item = self.session.get(Item, item_id)
        if item is None:
            raise ItemNotFoundError()
        return item 

    def _get_open_borrowing(self, item_id: int) -> Borrowing:
        return self.session.exec(
            select(Borrowing).where(
                Borrowing.item_id == item_id,
                Borrowing.return_date.is_(None),
            )
        ).all()[0]
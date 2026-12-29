import sys
from pathlib import Path

API_DIR = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(API_DIR))
sys.path.insert(0, str(API_DIR / "app"))

import pytest
from unittest.mock import MagicMock
from fastapi import HTTPException

from app.routers.items import delete_item
from models import Item


def test_delete_borrowed_items():

    item = Item(
        id=20,
        name="Lastenfahrrad",
        description="Ein Fahrrad zum Fahrrad fahren",
        state="beschädigt",
        isBorrowed=True,
        category="Fahrrad"
    )

    session = MagicMock()
    session.get.return_value = item

    delete_item(20, session)
    assert session.delete.call_count == 0
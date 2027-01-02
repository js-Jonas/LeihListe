import sys
from pathlib import Path

API_DIR = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(API_DIR))
sys.path.insert(0, str(API_DIR / "app"))

import pytest
from unittest.mock import MagicMock
from fastapi import HTTPException

from app.routers.items import delete_item, update_item
from models import Item, ItemBase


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


def test_update_borrowed_item():

    item = Item(
        id=20,
        name="Lastenfahrrad",
        description="Alte Beschreibung",
        state="gut",
        isBorrowed=True,
        category="Fahrrad"
    )

    updated_data = ItemBase(
        name="Lastenfahrrad",
        description="Neue Beschreibung",
        state="beschädigt",
        isBorrowed=True,
        category="Fahrrad"
    )

    session = MagicMock()
    session.get.return_value = item

    with pytest.raises(HTTPException) as exc:
        update_item(20, updated_data, session)

    assert exc.value.status_code == 409
    assert item.description == "Alte Beschreibung"
    assert item.state == "gut"
    session.commit.assert_not_called()
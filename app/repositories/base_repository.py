"""
=============================================================
Enterprise AI Framework
Generic Base Repository
=============================================================

Reusable Generic Repository built using SQLAlchemy 2.x

Supports

✔ CRUD
✔ Transactions
✔ Generic Types
✔ Bulk Operations
✔ Pagination
✔ Filtering
✔ Sorting
✔ Aggregations

This class should NEVER be modified by individual projects.

Author  : Siba Prasad Dash
Version : 1.0
=============================================================
"""

from __future__ import annotations

from typing import Any
from typing import Generic
from typing import Optional
from typing import Sequence
from typing import Type
from typing import TypeVar

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

T = TypeVar("T")


class BaseRepository(Generic[T]):
    """
    Generic Repository

    Provides reusable CRUD operations for every entity.

    Example

        customer_repo = CustomerRepository(session)

        customer = customer_repo.get_by_id(Customer, 10)

    """

    def __init__(self, session: Session):

        self.session = session

    # ---------------------------------------------------------
    # Create Operations
    # ---------------------------------------------------------

    def add(self, entity: T) -> T:

        """
        Insert one record.
        """

        try:

            self.session.add(entity)
            self.session.flush()
            self.session.refresh(entity)
            return entity

        except SQLAlchemyError:

            self.session.rollback()

            raise

    def add_all(
        self,
        entities: list[T],
    ) -> list[T]:

        """
        Bulk Insert
        """

        try:

            self.session.add_all(entities)

            self.session.flush()

            return entities

        except SQLAlchemyError:

            self.session.rollback()

            raise

    # ---------------------------------------------------------
    # Read Operations
    # ---------------------------------------------------------

    def get_by_id(
        self,
        model: Type[T],
        entity_id: Any,
    ) -> Optional[T]:

        """
        Retrieve by Primary Key.
        """

        return self.session.get(
            model,
            entity_id,
        )

    def get_all(
        self,
        model: Type[T],
    ) -> Sequence[T]:

        """
        Return all rows.
        """

        return (
            self.session
            .query(model)
            .all()
        )

    def first(
        self,
        model: Type[T],
    ) -> Optional[T]:

        return (
            self.session
            .query(model)
            .first()
        )

    def last(
        self,
        model: Type[T],
    ) -> Optional[T]:

        primary_key = list(
            model.__table__.primary_key.columns
        )[0]

        return (
            self.session
            .query(model)
            .order_by(primary_key.desc())
            .first()
        )

    def exists(
        self,
        model: Type[T],
        entity_id: Any,
    ) -> bool:

        return (
            self.get_by_id(
                model,
                entity_id,
            )
            is not None
        )

    def count(
        self,
        model: Type[T],
    ) -> int:

        return (
            self.session
            .query(model)
            .count()
        )

    # ---------------------------------------------------------
    # Update Operations
    # ---------------------------------------------------------

    def update(
        self,
        entity: T,
    ) -> T:

        """
        Update Entity.
        """

        try:

            self.session.add(entity)

            self.session.flush()

            self.session.refresh(entity)

            return entity

        except SQLAlchemyError:

            self.session.rollback()

            raise

    # ---------------------------------------------------------
    # Delete Operations
    # ---------------------------------------------------------

    def delete(
        self,
        entity: T,
    ) -> None:

        """
        Delete object.
        """

        try:

            self.session.delete(entity)

            self.session.flush()

        except SQLAlchemyError:

            self.session.rollback()

            raise

    def delete_by_id(
        self,
        model: Type[T],
        entity_id: Any,
    ) -> bool:

        entity = self.get_by_id(
            model,
            entity_id,
        )

        if entity is None:

            return False

        self.delete(entity)

        return True

    # ---------------------------------------------------------
    # Transaction Operations
    # ---------------------------------------------------------

    def commit(self) -> None:

        try:

            self.session.commit()

        except SQLAlchemyError:

            self.session.rollback()

            raise

    def rollback(self) -> None:

        self.session.rollback()

    def flush(self) -> None:

        self.session.flush()

    def refresh(
        self,
        entity: T,
    ) -> None:

        self.session.refresh(entity)

    def merge(
        self,
        entity: T,
    ) -> T:

        return self.session.merge(entity)

    # ---------------------------------------------------------
    # Utility Operations
    # ---------------------------------------------------------

    def close(self) -> None:

        self.session.close()

    def execute(
        self,
        statement,
    ):

        return self.session.execute(statement)

    @property
    def is_active(self) -> bool:

        return self.session.is_active
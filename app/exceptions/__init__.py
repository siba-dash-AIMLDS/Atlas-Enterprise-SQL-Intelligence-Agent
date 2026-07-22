"""
=========================================================
Enterprise AI Framework

Exceptions Package

Author : Siba Prasad Dash
Version : 1.0
=========================================================
"""

from .base_exception import AtlasException

from .customer_exception import (
    CustomerAlreadyExistsException,
    CustomerNotFoundException,
)

from .employee_exception import (
    EmployeeAlreadyExistsException,
    EmployeeNotFoundException,
)

from .inventory_exception import (
    InsufficientInventoryException,
    InventoryNotFoundException,
)

from .order_exception import (
    InvalidOrderException,
    OrderNotFoundException,
)

from .payment_exception import (
    PaymentFailedException,
    PaymentNotFoundException,
)

from .repository_exception import (
    DatabaseException,
    RepositoryException,
)

from .validation_exception import (
    BusinessValidationException,
)
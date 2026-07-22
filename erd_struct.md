                    Regions
                       │
         ┌─────────────┴─────────────┐
         │                           │
    Employees                  Customers
         │                           │
         └─────────────┬─────────────┘
                       │
                     Orders
                       │
                ┌──────┴──────┐
                │             │
           OrderItems     Payments
                │
                │
            Products
          ┌─────┴─────┐
          │           │
     Categories   Suppliers
          │
      Inventory

 ========================================================================XXXXXXXXXXXXXX======
python -m tests.test_relationships                              
============================================================                                      
Foreign Keys
============================================================

categories

customers

employees
  -> ['region_id'] -> regions

inventory
  -> ['product_id'] -> products

order_items
  -> ['order_id'] -> orders
  -> ['product_id'] -> products

orders
  -> ['customer_id'] -> customers
  -> ['employee_id'] -> employees

payments
  -> ['order_id'] -> orders

products
  -> ['category_id'] -> categories
  -> ['supplier_id'] -> suppliers

regions

suppliers
(.venv) PS \Atlas-Enterprise SQL Intelligence Agent> 
=================================================================XXXXXXXXXXXXXX======

 MASTER TABLES
--------xxxx-------

regions
--------
id
region_name
country
created_at
updated_at
is_active

categories
-----------
id
category_name
description
created_at
updated_at
is_active

suppliers
----------
id
supplier_name
contact_name
email
phone
city
country
created_at
updated_at
is_active

Business TABLES
--------xxxx-------

employees
----------
id
employee_code
first_name
last_name
email
phone
designation
hire_date
region_id
created_at
updated_at
is_active

customers
----------
id
customer_code
first_name
last_name
email
phone
address
city
state
country
postal_code
region_id
created_at
updated_at
is_active

products
---------
id
product_code
product_name
description
category_id
supplier_id
unit_price
cost_price
created_at
updated_at
is_active

Inventory TABLES
--------xxxx-------

inventory
----------
id
product_id
stock_quantity
reorder_level
warehouse_location
last_stock_update
created_at
updated_at
is_active

Transaction TABLES
--------xxxx-------

orders
-------
id
order_number
customer_id
employee_id
order_date
status
total_amount
created_at
updated_at
is_active

order_items
------------
id
order_id
product_id
quantity
unit_price
discount
line_total
created_at
updated_at
is_active

payments
---------
id
payment_reference
order_id
payment_method
payment_status
amount
payment_date
created_at
updated_at
is_active

RELATIONSHIPS
--------xxxx-------

Region
│
├── Employees
└── Customers

Category
│
└── Products

Supplier
│
└── Products

Product
├── Inventory
└── OrderItems

Customer
└── Orders

Employee
└── Orders

Order
├── OrderItems
└── Payment
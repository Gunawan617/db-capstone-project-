Little Lemon Database & Analytics Project
This project covers designing a normalized relational database (LittleLemonDB), connecting and interacting with it via Python using mysql-connector-python, modeling an Entity-Relationship (ER) diagram, and creating visual analytics in Tableau.

Repository Contents

LittleLemonDB.sql

Complete SQL script creating the normalized database and core tables (Customers, Staff, Bookings, MenuItems, Menus, Orders, OrderDeliveryStatus).

Sample data for testing tables, relationships, and queries.

Implementation of the five required stored procedures:

GetMaxQuantity() — returns the maximum order quantity from Orders.

ManageBooking(BookingDate, TableNumber) — checks table availability for a given date and table number.

AddBooking(BookingID, CustomerID, BookingDate, TableNumber) — inserts a new booking record.

UpdateBooking(BookingID, BookingDate) — updates the booking date for an existing BookingID.

CancelBooking(BookingID) — cancels or deletes a booking record by BookingID.

little_lemon_client.py

Python client using mysql-connector-python to connect to MySQL or MariaDB, run queries, and execute the stored procedures.

LittleLemon_ER_Diagram.png

Entity-Relationship (ER) diagram showing all tables, primary keys (PK), foreign keys (FK), and relationship cardinalities.

Tableau_Analysis_Charts.png

Screenshot of the charts and interactive dashboard built in Tableau from LittleLemon_data.xlsx.



How to Run

1. Set Up the MySQL Database

Start your local MySQL or MariaDB service (for example, via XAMPP or MySQL Server).

Open MySQL Workbench or the MySQL client and run LittleLemonDB.sql to create the database, tables, sample records, and stored procedures.

2. Run the Python Client

Install the MySQL connector package if needed:


Bash
pip install mysql-connector-python
Update the database connection credentials in little_lemon_client.py to match your local MySQL or MariaDB setup, then run the script:


Bash
python little_lemon_client.py

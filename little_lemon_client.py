"""
Little Lemon Database Client - Python MySQL Connector
Menghubungkan ke database LittleLemonDB, menginisialisasi stored procedure,
menjalankan query promosi, serta menguji prosedur booking.
"""

import mysql.connector as connector
from mysql.connector import Error


DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",  # Sesuaikan dengan password MySQL / XAMPP lokalmu
    "database": "littlelemondb",
}


def create_connection(config: dict = DB_CONFIG):
    try:
        connection = connector.connect(**config)
        if connection.is_connected():
            print("Koneksi ke LittleLemonDB berhasil.")
            return connection
    except Error as e:
        print(f"Gagal terhubung ke MySQL: {e}")
    return None


def setup_procedures(cursor):
    """Memastikan seluruh stored procedure Little Lemon tersedia di database."""
    procedures = [
        "DROP PROCEDURE IF EXISTS GetMaxQuantity;",
        """
        CREATE PROCEDURE GetMaxQuantity()
        BEGIN
            SELECT MAX(Quantity) AS `Max Quantity in Order` FROM Orders;
        END
        """,
        "DROP PROCEDURE IF EXISTS ManageBooking;",
        """
        CREATE PROCEDURE ManageBooking(IN p_BookingDate DATE, IN p_TableNumber INT)
        BEGIN
            DECLARE v_Count INT DEFAULT 0;
            SELECT COUNT(*) INTO v_Count FROM Bookings
            WHERE BookingDate = p_BookingDate AND TableNumber = p_TableNumber;
            IF v_Count > 0 THEN
                SELECT CONCAT('Table ', p_TableNumber, ' is already booked') AS `Booking Status`;
            ELSE
                SELECT CONCAT('Table ', p_TableNumber, ' is available') AS `Booking Status`;
            END IF;
        END
        """,
        "DROP PROCEDURE IF EXISTS AddBooking;",
        """
        CREATE PROCEDURE AddBooking(IN p_BookingID INT, IN p_CustomerID INT, IN p_BookingDate DATE, IN p_TableNumber INT)
        BEGIN
            INSERT INTO Bookings (BookingID, CustomerID, BookingDate, TableNumber)
            VALUES (p_BookingID, p_CustomerID, p_BookingDate, p_TableNumber);
            SELECT 'New booking added' AS Confirmation;
        END
        """,
        "DROP PROCEDURE IF EXISTS UpdateBooking;",
        """
        CREATE PROCEDURE UpdateBooking(IN p_BookingID INT, IN p_BookingDate DATE)
        BEGIN
            UPDATE Bookings SET BookingDate = p_BookingDate WHERE BookingID = p_BookingID;
            SELECT CONCAT('Booking ', p_BookingID, ' updated') AS Confirmation;
        END
        """,
        "DROP PROCEDURE IF EXISTS CancelBooking;",
        """
        CREATE PROCEDURE CancelBooking(IN p_BookingID INT)
        BEGIN
            DELETE FROM Bookings WHERE BookingID = p_BookingID;
            SELECT CONCAT('Booking ', p_BookingID, ' cancelled') AS Confirmation;
        END
        """,
    ]
    for stmt in procedures:
        cursor.execute(stmt)


def print_stored_results(cursor):
    for res in cursor.stored_results():
        rows = res.fetchall()
        for row in rows:
            print(row)


def run_demo():
    conn = create_connection()
    if not conn:
        return

    cursor = conn.cursor()
    test_booking_id = 99

    try:
        # 1. Pasang / perbarui stored procedures
        setup_procedures(cursor)
        conn.commit()

        # 2. Tampilkan daftar tabel
        cursor.execute("SHOW TABLES;")
        tables = [t[0] for t in cursor.fetchall()]
        print("Tabel di database:", tables)

        # 3. Query pelanggan dengan order > $60
        # Catatan: sesuaikan nama kolom (misal TotalCost / Cost) jika skema tabelmu berbeda
        promo_query = """
        SELECT c.FullName, c.ContactNumber, c.Email, o.TotalCost
        FROM Customers c
        INNER JOIN Orders o ON c.CustomerID = o.CustomerID
        WHERE o.TotalCost > 60;
        """
        try:
            cursor.execute(promo_query)
            print("\nPelanggan dengan nilai order > $60:")
            for row in cursor.fetchall():
                print(row)
        except Error as e:
            print(f"\nQuery promosi dilewati/gagal (cek nama kolom): {e}")

        # 4. Bersihkan ID uji coba jika sempat tertinggal dari run sebelumnya
        cursor.execute("DELETE FROM Bookings WHERE BookingID = %s;", (test_booking_id,))
        conn.commit()

        # 5. Jalankan stored procedures
        print("\n--- GetMaxQuantity() ---")
        cursor.callproc("GetMaxQuantity")
        print_stored_results(cursor)

        print("\n--- ManageBooking('2022-10-10', 5) ---")
        cursor.callproc("ManageBooking", ("2022-10-10", 5))
        print_stored_results(cursor)

        print(f"\n--- AddBooking({test_booking_id}, 1, '2022-12-25', 6) ---")
        cursor.callproc("AddBooking", (test_booking_id, 1, "2022-12-25", 6))
        conn.commit()
        print_stored_results(cursor)

        print(f"\n--- UpdateBooking({test_booking_id}, '2022-12-26') ---")
        cursor.callproc("UpdateBooking", (test_booking_id, "2022-12-26"))
        conn.commit()
        print_stored_results(cursor)

        print(f"\n--- CancelBooking({test_booking_id}) ---")
        cursor.callproc("CancelBooking", (test_booking_id,))
        conn.commit()
        print_stored_results(cursor)

    except Error as e:
        conn.rollback()
        print(f"\nTerjadi kesalahan saat eksekusi SQL: {e}")
    finally:
        cursor.close()
        conn.close()
        print("\nKoneksi ditutup.")


if __name__ == "__main__":
    run_demo()

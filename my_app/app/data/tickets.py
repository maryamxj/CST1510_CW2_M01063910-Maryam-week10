import sqlite3
from app.data.db import connect_database
import pandas as pd

def insert_ticket(conn, ticket_id, priority, status, category, subject, description, created_date, resolved_date=None, assigned_to=None):
    """
    Insert a new ticket into the tickets table.
    Args:
        conn: Database connection
        ticket_id: Unique ticket identifier
        priority: Ticket priority level
        status: Current status of the ticket
        category: Category of the issue
        subject: Ticket subject line
        description: Ticket description
        created_date: Creation date (YYYY-MM-DD)
        resolved_date: Resolution date
        assigned_to: User assigned
    Returns:
        int: ID of the inserted ticket
    """
    #get cursor
    cursor = conn.cursor()
    insert_sql = """
        INSERT INTO it_tickets
        (ticket_id, priority, status, category, subject, description,
         created_date, resolved_date, assigned_to)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """
    # Execute and commit
    cursor.execute(insert_sql,(
        ticket_id, priority, status, category, subject, description,
        created_date, resolved_date, assigned_to))

    conn.commit()
    # Return cursor.lastrowid
    return cursor.lastrowid

def get_all_tickets(conn):
    """
    Retrieve all tickets from the database.
    Implement using pandas.read_sql_query()
    Returns:
        pandas.DataFrame: All tickets
    """
    #Use pd.read_sql_query("SELECT * FROM it_tickets", conn)
    dataframe = pd.read_sql_query("SELECT * FROM it_tickets", conn)
    return dataframe

def update_ticket_status(conn, ticket_id, new_status):
    """
    Update the status of a ticket.
    Implement UPDATE operation.
    """
    cursor = conn.cursor()
    update_sql = """
        UPDATE it_tickets
        SET status = ?
        WHERE ticket_id = ?
    """
    cursor.execute(update_sql, (new_status, ticket_id))
    conn.commit()
    return cursor.rowcount

def delete_ticket(conn, ticket_id):
    """
    Delete a ticket from the database.
    Implement DELETE operation.
    """
    cursor = conn.cursor()
    delete_sql = "DELETE FROM it_tickets WHERE ticket_id = ?"
    cursor.execute(delete_sql, (ticket_id,))
    conn.commit()
    return cursor.rowcount

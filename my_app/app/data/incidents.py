def insert_incident(conn, date, incident_type, severity, status, description, reported_by=None):
    """
    Insert a new cyber incident into the database.
    
    TODO: Implement this function following the register_user() pattern.
    
    Args:
        conn: Database connection
        date: Incident date (YYYY-MM-DD)
        incident_type: Type of incident
        severity: Severity level
        status: Current status
        description: Incident description
        reported_by: Username of reporter (optional)
        
    Returns:
        int: ID of the inserted incident
    """
    # Get cursor
    cursor=conn.cursor()
    # Write INSERT SQL with parameterized query
    insert_sql="""
    INSERT INTO cyber_incidents
    (date, incident_type, severity, status, description, reported_by)
    VALUES(?,?,?,?,?,?)
    """
    # Execute and commit
    cursor.execute(insert_sql,(date, incident_type, severity, status, description, reported_by))
    conn.commit()
    # Return cursor.lastrowid
    return cursor.lastrowid
    
import pandas as pd
def get_all_incidents(conn):
    """
    Retrieve all incidents from the database.
    
    Implement using pandas.read_sql_query()
    
    Returns:
        pandas.DataFrame: All incidents
    """
    # Use pd.read_sql_query("SELECT * FROM cyber_incidents", conn)
    dataframe=pd.read_sql_query(
        "SELECT * FROM cyber_incidents", conn
    )
    return dataframe

def update_incident_status(conn, incident_id, new_status):
    """
    Update the status of an incident.
    
    Implement UPDATE operation.
    """
    cursor= conn.cursor()
    # Write UPDATE SQL: UPDATE cyber_incidents SET status = ? WHERE id = ?
    update_sql="UPDATE cyber_incidents SET status = ? WHERE id = ?"
    # Execute and commit
    cursor.execute(update_sql,(new_status, incident_id))
    conn.commit()
    # Return cursor.rowcount
    return cursor.rowcount

def delete_incident(conn, incident_id):
    """
    Delete an incident from the database.
    
    Implement DELETE operation.
    """
    cursor=conn.cursor()
    # Write DELETE SQL: DELETE FROM cyber_incidents WHERE id = ?
    delete_sql="DELETE FROM cyber_incidents WHERE id = ?"
    # Execute and commit
    cursor.execute(delete_sql,(incident_id,))
    conn.commit()
    #Return cursor.rowcount
    return cursor.rowcount

#analytical queries
import pandas as pd
def get_incidents_by_type_count(conn):
    """
    Count incidents by type.
    Uses: SELECT, FROM, GROUP BY, ORDER BY
    """
    query = """
    SELECT incident_type, COUNT(*) as count
    FROM cyber_incidents
    GROUP BY incident_type
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn)
    return df

def get_high_severity_by_status(conn):
    """
    Count high severity incidents by status.
    Uses: SELECT, FROM, WHERE, GROUP BY, ORDER BY
    """
    query = """
    SELECT status, COUNT(*) as count
    FROM cyber_incidents
    WHERE severity = 'High'
    GROUP BY status
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn)
    return df

def get_incident_types_with_many_cases(conn, min_count=5):
    """
    Find incident types with more than min_count cases.
    Uses: SELECT, FROM, GROUP BY, HAVING, ORDER BY
    """
    query = """
    SELECT incident_type, COUNT(*) as count
    FROM cyber_incidents
    GROUP BY incident_type
    HAVING COUNT(*) > ?
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn, params=(min_count,))
    return df

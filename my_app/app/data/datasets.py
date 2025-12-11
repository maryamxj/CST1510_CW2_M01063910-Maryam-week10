import pandas as pd
from pathlib import Path
def load_csv_to_table(conn, csv_path, table_name):
    """
    Load a CSV file into a database table using pandas.
    
    TODO: Implement this function.
    
    Args:
        conn: Database connection
        csv_path: Path to CSV file
        table_name: Name of the target table
        
    Returns:
        int: Number of rows loaded
    """
    #check if the csv file exists
    csv_path=Path(csv_path)
    if not csv_path.exists():
        print(f"CSV file not found: {csv_path}")
        return 0
    #read csv file using pandas
    dataframe=pd.read_csv(csv_path)
    #insert data 
    dataframe.to_sql(
    name=table_name,
    con=conn,
    if_exists='append',
    index=False
    )
    #print success message and return count 
    print(f" {len(dataframe)} rows into {table_name} from {csv_path.name}")
    return len(dataframe)

#CVS loader function 
def load_all_csv_data(conn):
    total = 0
    total += load_csv_to_table(conn, "DATA/cyber_incidents.csv", "cyber_incidents")
    total += load_csv_to_table(conn, "DATA/datasets_metadata.csv", "datasets_metadata")
    total += load_csv_to_table(conn, "DATA/it_tickets.csv", "it_tickets")
    return total

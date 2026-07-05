"""
database.py
Purpose: Functions to load the cleaned dataset into a SQLite database
         and run SQL queries against it using SQLAlchemy.
"""

import pandas as pd
from sqlalchemy import create_engine, text


def create_database(csv_path='../data/processed/Superstore_Cleaned.csv',
                     db_path='../data/processed/superstore.db',
                     table_name='orders'):
    """
    Loads the cleaned CSV data into a SQLite database table.

    Parameters:
        csv_path (str): Path to the cleaned CSV file.
        db_path (str): Path where the SQLite database file will be created.
        table_name (str): Name of the table to create inside the database.

    Returns:
        sqlalchemy.Engine: The database engine (connection) for further use.
    """
    # Load the cleaned dataset
    df = pd.read_csv(csv_path)

    # Create a SQLite engine (this creates the .db file if it doesn't exist)
    engine = create_engine(f'sqlite:///{db_path}')

    # Write the DataFrame into the database as a table
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)

    print(f"Database created successfully at {db_path}")
    print(f"Table '{table_name}' contains {len(df)} rows.")

    return engine


def run_query(engine, query):
    """
    Runs a SQL query against the database and returns the result as a DataFrame.

    Parameters:
        engine (sqlalchemy.Engine): The database engine/connection.
        query (str): SQL query string to execute.

    Returns:
        pd.DataFrame: Query result.
    """
    with engine.connect() as connection:
        result = pd.read_sql(text(query), con=connection)
    return result
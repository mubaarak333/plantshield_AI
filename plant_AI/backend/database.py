import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

def dict_factory(cursor, row):
    d = {}
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d

def get_db_connection():
    conn = sqlite3.connect('gridmind.db')
    conn.row_factory = dict_factory
    return conn
 
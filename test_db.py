import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def test_psycopg2():
    # Credentials
    user = "postgres"
    password = "AcademyRootPassword"
    host = "localhost"
    port = "5432"
    dbname = "LocalEats"
    
    print(f"Testing psycopg2 connection to {host}:{port} as {user}...")
    try:
        conn = psycopg2.connect(
            dbname=dbname,
            user=user,
            password=password,
            host=host,
            port=port,
            connect_timeout=10,
            sslmode='prefer'
        )
        print("SUCCESS! Connected via psycopg2.")
        
        cur = conn.cursor()
        cur.execute("SELECT 1")
        print("Query check: SUCCESS")
        
        cur.close()
        conn.close()
        return True
    except Exception as e:
        print(f"FAILED: {e}")
        return False

if __name__ == "__main__":
    test_psycopg2()

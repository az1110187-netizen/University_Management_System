import sqlite3  
from backend.database import connect_db  

import secrets 
import hashlib 


def hash_password(password):  
    salt = secrets.token_bytes(16)  
    hashed = hashlib.pbkdf2_hmac( 
        "sha256", password.encode("utf-8"), salt, 600000
    )
    return f"{salt.hex()}:{hashed.hex()}"  


def create_admin(username, password):  
    password_hash = hash_password(password) 
    connection = connect_db()  

    try:
        connection.execute(  
            """
            INSERT INTO Admins (username, password_hash)
            VALUES (?, ?)
            """,
            (username, password_hash)
        )
        connection.commit()  

    except sqlite3.IntegrityError:  
        connection.rollback()  
        raise

    finally:
        connection.close()  
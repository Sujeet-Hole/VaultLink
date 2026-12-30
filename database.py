import random
import string
import config
import sqlite3
import hashlib
import os

# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
#                 this are all operations helps reduces code redundancy and play major role in business logic 
# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
def DB_Connection():
    connection = sqlite3.connect(config.DATABASE_NAME)
    return connection


def create_tables():
    conn = DB_Connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            username TEXT UNIQUE, 
            password_hash TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS links (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            original_url TEXT,
            short_code TEXT UNIQUE,
            clicks INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close() 
    print("✅ Tables created successfully!")

def hash_password(password):
    salt = os.urandom(16)                                        # urrandom genrate random charachter string
    password_bytes = password.encode("utf-8")

    hash_pwd = hashlib.pbkdf2_hmac(
        "sha256",        #algorithm 
        password_bytes,
        salt,
        100000
    )

    return salt.hex()+ ":" + hash_pwd.hex()                        

def register_user(username ,password):

    conn = DB_Connection()
    cursor = conn.cursor()
    try :
        if username and password :
            username = username
            hashed_pwd = hash_password(password)
            cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, hashed_pwd))
            conn.commit()
        return "200 OK REGISTRATION SUCCESSFUL"
    except :
        return "400 BAD REQUEST"

def verify_user(username , password) :                                     
    conn = DB_Connection()                                               
    cursor = conn.cursor()
    try : 
        cursor.execute("SELECT id, password_hash FROM users WHERE username = ?", (username,))
        row = cursor.fetchone()
        if not row :
            return False

        user_id = row[0]       

        salt_str , stored_hash = row[1].split(":")
        salt_bytes = bytes.fromhex(salt_str)

        new_hash = hashlib.pbkdf2_hmac("sha256" , password.encode("utf-8") , salt_bytes , 100000).hex()
                                                             #                               |
                                                                                        # PBKDF2 applies the HMAC-SHA256 function 100,000 times in a loop over the password + salt.

        if stored_hash == new_hash:
            return user_id 
        else :
            return None      
        
    except Exception as e:
        print(f"Error: {e}")
        return False
    
    finally:
            conn.close()



def generate_fast_code(length=6):
    characters = string.ascii_uppercase + string.digits
    return "".join(random.choices(characters, k=length))


def create_short_link(user_id, original_url):

    conn = DB_Connection()
    cursor = conn.cursor()
    try:
        db_short_code = generate_fast_code(6)

        cursor.execute("INSERT INTO links (user_id, original_url, short_code) VALUES (?, ?, ?)", (user_id, original_url, db_short_code))
        conn.commit()

        return db_short_code
    
    except Exception as e:
        print(f"Error: {e}")
        return False    

def get_original_url(db_short_code):

    conn = DB_Connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT original_url FROM links WHERE short_code = ?",(db_short_code,))
        row = cursor.fetchone()
        if row :
            return row[0]

        else:
            None
    except Exception as e:
        print(f"Error: {e}")
        return False

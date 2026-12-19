from db_manager import get_db
from utils import hash_password, check_password

USER_PUBLIC_ATB=["username", "first_name", "last_name", "date_of_birth", "email"]

# *[a,b,c] = a,b,c  ---> "unpacks" the array
USER_SELECT = ','.join(["id", *USER_PUBLIC_ATB])
# resulted string: "id,username,..."

USER_INSERT = ','.join([*USER_PUBLIC_ATB, "password"])
USER_AUTH_SELECT = ','.join(["id", "password", *USER_PUBLIC_ATB])

def get_users():
    db = get_db()
    rows = db.execute(
        f"SELECT {USER_SELECT} FROM users"
    ).fetchall()

    # list comprehension
    # [i*2 for i in range(1,5)] --> [2,4,6,8]
    userDicts = [dict(row) for row in rows]
    return userDicts

def get_user_by_id(id: int):
    db = get_db()
    row = db.execute(
        f"SELECT {USER_SELECT} FROM users WHERE id = ?", (id,)
    ).fetchone()

    return dict(row) if row else None

def add_user(username, firstName, lastName, dob, email, pas):
    db = get_db()

    encrypted_pas = hash_password(pas)
    
    cursor = db.execute(
        f"INSERT INTO users ({USER_INSERT}) VALUES (?,?,?,?,?,?)", 
        (username,firstName,lastName,dob,email,encrypted_pas)
    )
    db.commit()

    createdId = cursor.lastrowid
    return get_user_by_id(createdId)

def login(username, pas):
    db = get_db()
    row = db.execute(
        f"SELECT {USER_AUTH_SELECT} FROM users WHERE username = ?", (username,)
    ).fetchone()

    if not row:
        return None

    user = dict(row)

    if check_password(pas, user["password"]):
        return user.pop("password", None)

    return None
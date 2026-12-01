from db_manager import get_db

USER_ATB=["username", "first_name", "last_name", "date_of_birth", "email", "password"]

# *[a,b,c] = a,b,c  ---> "unpacks" the array
USER_SELECT = ','.join(["id", *USER_ATB])
# resulted string: "id,username,..."

USER_INSERT = ','.join(USER_ATB)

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
    cursor = db.execute(
        f"INSERT INTO users ({USER_INSERT}) VALUES (?,?,?,?,?,?)", (username,firstName,lastName,dob,email,pas)
    )
    db.commit()

    createdId = cursor.lastrowid
    return get_user_by_id(createdId)
import sqlite3
import bcrypt

DATABASE_NAME = "database/skillvista.db"


def register_user(
    fullname,
    email,
    phone,
    college,
    branch,
    current_year,
    cgpa,
    password
):

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    try:
        cursor.execute("""
            INSERT INTO users(
                fullname,
                email,
                phone,
                college,
                branch,
                current_year,
                cgpa,
                password
            )
            VALUES(?,?,?,?,?,?,?,?)
        """,
        (
            fullname,
            email,
            phone,
            college,
            branch,
            current_year,
            cgpa,
            hashed_password
        ))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def login_user(email, password):

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    )

    user = cursor.fetchone()

    conn.close()

    if user is None:
        return None

    if bcrypt.checkpw(
        password.encode(),
        user[8]
    ):
        return user

    return None
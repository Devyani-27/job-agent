from db.mysql import get_db

def save_application(user_id, job_id, score, cover_letter):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        INSERT INTO applications (user_id, job_id, score, status, cover_letter)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (user_id, job_id, score, "APPLIED", cover_letter)
    )
    db.commit()
    cursor.close()
    db.close()

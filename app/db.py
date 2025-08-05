from sqlalchemy import create_engine,text
from config import DATABASE_URL

engine = create_engine(DATABASE_URL)

def insert_job_application(company,role,applied_data,website,status,notes):
    with engine.connect() as conn:
        query = text("""
            INSERT INTO job_applications (company_name,job_role,applied_date,website,status,notes)
            VALUES (:company,:role,:applied_date,:website,:status,:notes)
        """)
        conn.execute(query, {
            "company": company,
            "role": role,
            "applied_date": applied_data,
            "website": website,
            "status": status,
            "notes": notes
        })
        conn.commit()
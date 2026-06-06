from sqlalchemy import Sessionmaker
from sqlalchemy import Declarative_base


database_url = "sqlite:///./contact_form"

session_manager = Sessionmaker(db=database_url)

Base = Declarative_base()

def get_db():
    db=session_manager()
    try:
        yield db()
    finally:
        db.close()
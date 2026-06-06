from sqlalchecmy import Integer, String
from sqlalchemy.orm import Base


class Contact(Base):
    '__tablename__' = 'contact_form'
    id : Integer 
    name : String
    Email : String
    message : String

        
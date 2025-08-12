from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

#Estandar es un string connection se define - motor://user:password@localhost:5432/nombre.db
SQLALCHEMY_DATABASE_URL = "sqlite:///./data.db"

engine = create_engine(#Gestiona las conexiones o instancias - Una instancia es una conexión a una base de datos
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False},echo=True
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) #Sesion de la instancia

Base = declarative_base() #Es heredado por los modelos

# Dependency
def get_db():
    db = SessionLocal() #Crea la sesión de la instancia
    try:
        yield db
    finally:
        db.close()

from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine



db_url =  "mysql+pymysql://root:Sk2002js%40@localhost:3306/users"
engine = create_engine(db_url)
session = sessionmaker(autocommit = False,autoflush = False,bind = engine)

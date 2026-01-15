class Config:
    
    DB_HOST = 'localhost'  

    DB_NAME = 'new_schema'  
    
    DB_USER = 'root'  
    DB_PASSWORD = 'Prashant'  
    SQLALCHEMY_DATABASE_URI = f'mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:3306/{DB_NAME}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'your_secret_key'
    hello =  "hell"
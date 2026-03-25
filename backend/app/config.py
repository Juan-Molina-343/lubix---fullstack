from dotenv import load_dotenv
import os
load_dotenv()

class config():
    URL_DATABASE = "postgresql://zerit:1234@localhost:5432/lubix"
    SECRET_KEY= "super_clave_secreta"
    ALGORITHM= "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES=30
    GMAIL_USERNAME = "lubixcompany@gmail.com"
    GMAIL_APP_PASSWORD = "kvaw pbml jaai idtz"
config = config()

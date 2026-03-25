from pydantic import BaseModel

class createUser(BaseModel):
    fullName: str
    email: str
    hashed_password: str
    role: str   # acepta cualquier texto, por defecto tu frontend manda "Usuario"
    tell: str
    isActive: bool = True
    verified: bool = False

class userLogin(BaseModel):
    email: str
    password: str

class verifyEmail(BaseModel):
    email: str
    code: str

class forgotPassword(BaseModel):
    email: str

class ResetPassword(BaseModel):
    email: str
    code: str
    new_password: str

class resendCode(BaseModel):
    email: str
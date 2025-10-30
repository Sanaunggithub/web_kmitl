from fastapi import FastAPI, Body, Request, HTTPException, Depends, Header
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from random import randint
import bcrypt
from pydantic import BaseModel

class Student(BaseModel):
    id : str
    name : str
    password : str

class Enroll(BaseModel):
    id : str
    name : str
    grade : str
    

app = FastAPI()

def hash_password(password: str):
    password = password.encode('utf-8')
    return bcrypt.hashpw(password, bcrypt.gensalt())

def verify_password(plain_password: str, hashed_password):
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password)

users_db = {
    "1" : {
        "id" : 1,
        "name" : "Alice",
        "enroll" : [],
        "hashed_password" : hash_password("KleeMother")
    },
    "2" : {
        "id" : 2,
        "name" : "Barbara",
        "enroll" : [],
        "hashed_password" : hash_password("Ilovemysis")
    }
}

# OAuth2 Scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
token_user = {}

# Generate Token
def gen_token(id: str):
    for token in token_user:
        if token_user[token] == id:
            return token
        
    token = "%020x" %(randint(0,0xffffffffffffffffffff))
    while token in token_user:
        token = "%020x" %(randint(0,0xffffffffffffffffffff))
    token_user[token] = id
    return token


# Verify Token
def verify_token(token: str):
    token = token.lower()
    if token in token_user:
        return token_user[token]

    return None

async def get_current_user(authorization: str = Header(...)):
    if not authorization.startswith("token "):
        raise HTTPException(status_code=401, detail="Invalid authorzation header")
    token = authorization[len("token "):].strip()
    id = str(verify_token(token))
    
    if not id:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    user_record = users_db.get(id)
    if not user_record:
        raise HTTPException(status_code=401, detail="User not found")
    return user_record


@app.get("/")
async def root():
    return{"Message":"Hello World"}


@app.post("/login")
async def login(id:str = Body(), password : str = Body()):
    user_record = users_db.get(id)
    if not user_record:
        raise HTTPException(status_code=400, detail="Invalid Username or Password")
    if not verify_password(password, user_record["hashed_password"]):
        raise HTTPException(status_code=400, detail="Invalid Username or Password")
    
    token = gen_token(user_record["id"])
    return {"access_token" : token, "token_type" : "token"}

@app.get("/userinfo")
async def userinfo(current_user: dict = Depends(get_current_user)):
    return {"message" : f"Hello, {current_user['name']}! You are authenicate."}

@app.post("/logout")
def logout(current_user : dict = Depends(get_current_user)):
    id = current_user["id"]
    for token in token_user:
        if token_user[token] == id:
            del token_user[token]
            break
    return {"Message":f"See you, {current_user['name']}. You are logged out."}

@app.get("/student/all")
def get_student():
    result = {}
    for key, data in users_db.items():
        user_id = data.get("id")
        user_name = data.get("name")
        user_enroll = data.get("enroll")
        result.update({key : {
            "id" : user_id,
            "name" : user_name,
            "enroll" : user_enroll
            }
        })
    return result

@app.post("/student/new")
async def create_student(student: Student):
    new_student = student.dict()
    
    plain_password = new_student["password"]
    hashed_password = hash_password(plain_password)
    del new_student["password"]

    new_student["hashed_password"] = hashed_password
    

    if str(new_student["id"]) in users_db:
        return {"Detail" : "Student already exists!"}
    
    users_db[str(new_student["id"])] = new_student

    return student
    
@app.post("/student/login")
async def login(id:str = Body(), password : str = Body()):
    user_record = users_db.get(id)
    if not user_record:
        raise HTTPException(status_code=400, detail="Invalid Username or Password")
    if not verify_password(password, user_record["hashed_password"]):
        raise HTTPException(status_code=400, detail="Invalid Username or Password")
    
    token = gen_token(user_record["id"])
    return {"access_token" : token, "token_type" : "token"}


@app.post("/student/enroll")
async def enroll(enroll: Enroll,current_user: dict = Depends(get_current_user)):
    current_user["enroll"].append(enroll.dict())
    print(users_db)
    return enroll


@app.get("/student/enrollinfo")
async def userinfo(current_user: dict = Depends(get_current_user)):
    return current_user["enroll"]

@app.post("/student/logout")
def logout(current_user : dict = Depends(get_current_user)):
    id = current_user["id"]
    for token in token_user:
        if token_user[token] == id:
            del token_user[token]
            break
    return {"Message":f"See you, {current_user['name']}. You are logged out."}
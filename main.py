from fastapi import FastAPI
import uvicorn
from check_email import is_valid_email

app = FastAPI()

user_data = [
    {"name": "Shihab", "E-mail": "sh@gmail.com", "Phone.No": "12345678", "id": "111111"},
    {"name": "Ahmed", "E-mail": "ah@gmail.com", "Phone.No": "12345671", "id": "222222"},
    {"name": "Salim", "E-mail": "sa@gmail.com", "Phone.No": "12345672", "id": "333333"},
    {"name": "Osama", "E-mail": "os@gmail.com", "Phone.No": "12345673", "id": "444444"},
    {"name": "Khlied", "E-mail": "kh@gmail.com", "Phone.No": "12345674", "id": "555555"}
]


@app.get("/userinfo")
def get_all_data():
    return user_data

@app.get(path="/userinfo/{id}")
def get_specific_user(id: str):
    for id_no in user_data:
        if id_no["id"] == id:
            return id_no

    return {"error": "User not found"}


@app.put(path="/userinfo/{id}")
def update_user(id: str, up_name: str= None, up_email: str = None, up_phone_no: str = None):
    if up_email is not None and not is_valid_email(up_email):
        return {"error": "Invalid email format"}
    
    for id_no in user_data:
        if id_no["id"] == id:
            if up_name:
                id_no["name"] = up_name
            if up_email:
                id_no["E-mail"] = up_email
            if up_phone_no:
                id_no["Phone.No"] = up_phone_no
            return {"Message: The user has been updated successfully": id_no}
    return {"error": "User not found"}

@app.post("/userinfo")
def creat_user(name: str , email: str, phone_no: str, id: str):
    if not is_valid_email(email):
        return {"error": "Invalid email format"}
    
    for id_no in user_data:
        if id_no["id"] == id:
            return {"error": "User with this ID already exists"}
    
    new_user = {"name": name, "E-mail": email, "Phone.No": phone_no, "id": id}
    user_data.append(new_user)
    return {"message": "User created successfully", "user": new_user}


@app.delete("/userinfo/{id}")
def delete_user(id: str):
    for id_no in user_data:
        if id_no["id"]== id:
            user_data.remove(id_no)
            return {"message": "User deleted", "user": id_no}

    return {"error": "User not found"}


    

if __name__ == "__main__":
    uvicorn.run(app, host="", port=8000)
from fastapi import FastAPI
import uvicorn

app = FastAPI()

user_data = [
    {"name": "Shihab", "E-mail": "sh@gmail.com", "Phone.No": "12345678"},
    {"name": "Ahmed", "E-mail": "ah@gmail.com", "Phone.No": "12345671"},
    {"name": "Salim", "E-mail": "sa@gmail.com", "Phone.No": "12345672"},
    {"name": "Osama", "E-mail": "os@gmail.com", "Phone.No": "12345673"},
    {"name": "Khlied", "E-mail": "kh@gmail.com", "Phone.No": "12345674"}

]


@app.get("/userinfo")
def get_all_data():
    return user_data

@app.get(path="/userinfo/{name}")
def get_specific_user(name: str):
    for user in user_data:
        if user["name"].lower() == name.lower():
            return user
        
    return {"error": "User not found"}


@app.put(path="/userinfo/{name}")
def update_user(name: str, up_email: str = None, up_phone_no: str = None):
    for user in user_data:
        if user["name"].lower() == name.lower():
            if up_email:
                user["E-mail"] = up_email
            if up_phone_no:
                user["Phone.No"] = up_phone_no
            return {"Message: The user has been updated successfully": user}
    return {"error": "User not found"}

@app.delete("/userinfo/{name}")
def delete_user(name: str):
    for user in user_data:
        if user["name"].lower() == name.lower():
            user_data.remove(user)
            return {"message": "User deleted", "user": user}

    return {"error": "User not found"}


    

if __name__ == "__main__":
    uvicorn.run(app, host="", port=8000)
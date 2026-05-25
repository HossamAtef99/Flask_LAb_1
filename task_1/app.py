from flask import Flask ,render_template ,request ,redirect ,url_for


app = Flask(__name__)




@app.route("/")
def home():
    return render_template("index.html" , title="home")


@app.route("/about")
def about():
    return render_template("about.html")



@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/user/<username>")

def   get_username(username):
       print(type(username))
       return render_template("username.html" , name=username)


@app.route("/age/<int:age>")
def get_age(age):
     return render_template("age.html" , age = age)

users = [
    {
        "id": 1,
        "name": "Ahmed Ali",
        "email": "ahmed@example.com",
        "age": 22
    },
    {
        "id": 2,
        "name": "Sara Mohamed",
        "email": "sara@example.com",
        "age": 25
    },
    {
        "id": 3,
        "name": "Omar Hassan",
        "email": "omar@example.com",
        "age": 28
    }
]

@app.route("/users")
def get_users():
     print(type(users))
     return render_template("users.html" , users=users)


@app.route("/add-user",methods=["GET","POST"])
def add_user():
     if request.method == "POST":
          data =  request.form
          name = data["name"]
          email = data["email"]
          age = data["age"]
          users.append({"name":name , "age":age , "email":email})
          return redirect(url_for("get_users"))
     return render_template("add-user.html")




@app.route("/delete-user" , methods=["POST","GET"])
def delete_user():
    isUserFound = True
    if request.method == "POST":
           id = int(request.form["id"]) 
           print(id)
           print(type(id))
           for user in users:
            if user["id"] == id:
               users.remove(user)
               return redirect(url_for("get_users"))
            
    isUserFound = False
          

          
    return render_template("delete-user.html", isUserFound=isUserFound)




# /update-user/<int:id>/edit/<name>

@app.route("/update-user/<int:id>", methods=["GET" , "POST" , "PUT"])
def update_user(id):


    if request.method == "POST":
      name = request.form["name"]
      for user in users:
        if id == user["id"]:
            user["name"] = name
            return redirect(url_for("get_users"))
        
    
    for user in users :
        if id == user["id"]:
            name = user["name"]
        
    return render_template("update-user.html" , name=name , id=id)
    
    





     
    



if  __name__ == "__main__":
    app.run(debug=True,port=5001)
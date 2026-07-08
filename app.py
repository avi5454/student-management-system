from flask import Flask,render_template,request,redirect,url_for
import sqlite3
app=Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/add",methods=["GET","POST"])
def add_student():
    
    if request.method=="POST":
        name=request.form["name"]
        age=int(request.form["age"])
        #Connect to database
        connection=sqlite3.connect("student_app/database/students.db")
        #create cursor
        cursor=connection.cursor()
        #Execute SQL query
        cursor.execute("INSERT INTO students(name,age) VALUES(?,?)",(name,age))
        #save changes
        connection.commit()
        #connection close
        connection.close()
        
        return f"{name} added successfully!"
    return render_template("add_student.html")

@app.route("/students")
def students():
    #Connect to database
    connection=sqlite3.connect("student_app/database/students.db")
    #Create cursor
    cursor=connection.cursor()
    #Execute SQL query
    cursor.execute("SELECT * FROM students")
    students=cursor.fetchall()
    #connection close
    connection.close()
    
    return render_template("students.html",students=students)

@app.route("/edit/<int:id>",methods=["GET","POST"])
def edit(id):
    print(id)
    if request.method=="GET":
        connection=sqlite3.connect("student_app/database/students.db")
        cursor=connection.cursor()
        #Execute SQL query
        cursor.execute("SELECT * FROM students WHERE id=?",(id,))
        
        student=cursor.fetchone()
        connection.close()
        
        return render_template("edit_students.html",student=student)
    
    if request.method=="POST":
        name=request.form["name"]
        age=int(request.form["age"])
        
        connection=sqlite3.connect("student_app/database/students.db")
        cursor=connection.cursor()
        #Execute SQL query
        cursor.execute("UPDATE students SET name=?, age=? WHERE id=?",(name,age,id))
        
        connection.commit()
        connection.close()
        
        return redirect(url_for("students"))
    
@app.route("/delete/<int:id>",methods=["POST"])
def delete(id):
    connection=sqlite3.connect("student_app/database/students.db")
    cursor=connection.cursor()
    #Execute SQL query
    cursor.execute("DELETE FROM students WHERE id=?",(id,))
    
    connection.commit()
    connection.close()
    
    return redirect(url_for("students"))


if __name__=="__main__":
    app.run(debug=True)

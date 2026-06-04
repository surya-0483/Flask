'''
Notes Management - ad note & view all notes
--------------------------------------------
---> Here the route used to allow a logged-in user to create a new note and store in the database
'''
from flask import Flask, render_template, request, redirect, session, flash
import mysql.connector
app=Flask(__name__)
app.secret_key='your_secret_key'
@app.route('/login')
def login():
    session['user_id']=1
    return redirect('/add_note')
@app.route('/add_note',methods=['GET','POST'])
def add_note():
    if 'user_id' not in session:
        flash('Please login first')
        return redirect('/login')
    if request.method=='POST':
        title=request.form['title']
        content=request.form['content']
        conn=mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="notes_db"
            )
        cursor=conn.cursor()
        query="""
INSERT INTO notes(user_id,title,content) VALUES(%s,%s,%s)"""
        cursor.execute(query,(session['user_id'],title,content))
        conn.commit()
        cursor.close()
        conn.close()
        flash("Note added successfully!")
        return redirect('/view_notes')
    return render_template('add_note.html')
@app.route('/view_notes')
def view_notes():
    return "Note Saved Successfully"
if __name__ == "__main__":
    app.run(debug=True)
        

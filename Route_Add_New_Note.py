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
'''
1. View single note
-------------------
Route --> /viewnotes/note_id
'''
@app.route('/viewnotes/<int:note_id>')
def viewnotes(note_id):
    if 'user_id' not in session:
        return redirect(url_for('/login'))
    cursor=mysql.connector.connect()
    query="SELECT * FROM notes WHERE note_id=%s"
    cursor.execute(query,(note_id,))
    note=cursor.fetchone()
    return render_template('viewnotes.html', note=note)
'''
update a note
--------------
Route --> /updatenotes/<note_id>
'''
@app.route(/updatenotes/<note_id>,methods=['GET','POST'])
def update_note(note_id):
    if 'user_id' not in session:
        return redirect('/login')
    cursor=mysql.connector.connect()
    if request.method=='POST':
        title=request.form['title']
        content=request.form['content']
    query="""
UPDATE notes SET title=%s,content=%s WHERE note_id=%s"""
    cursor.execute(query,(title, content, note_id))
    mysql.connection.commit()
    flash("Note Updated Sucessfully")
    return redirect(url_for('view_notes',note_id=note_id))
query="SELECT * FROM notes WHERE note_id=%s"
cursor.execute(query,(note_id,))
note=cursor.fetchone()
return render_template('viewnotes.html',note=note)
'''
Delete a note
--------------
Route --> /deletenotes/<note_id>
'''
@app.route('/deletenotes/<int:note_id>')
def delete_note(note_id):
    if 'user_id' not in session:
        return redirect('/login')
    cursor=mysql.connector.connect()
    query="DELETE FROM notes WHERE note_id=%s"
    cursor.execute(query,(note_id,))
    mysql.connection.commit()
    flash("Note Deleted Sucessfully")
    return redirect(url_for('/view_notes'))

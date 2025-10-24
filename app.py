from flask import Flask, render_template, request, redirect, url_for
from db_connect import get_student_by_id
from read import fetch_students
from insert import insert_student
from delete import delete_student
from update import update_student

app = Flask(__name__)

# Home route - show all students
@app.route('/')
def index():
    students = fetch_students()   # from read.py
    return render_template('index.html', students=students)

# Add new student
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        course = request.form['course']
        insert_student(name, age, course)
        return redirect(url_for('index'))
    return render_template('add_user.html')

# Delete a student
@app.route('/delete/<int:id>', methods=['GET'])
def delete(id):
    delete_student(id)
    return redirect(url_for('index'))

# Update a student
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        course = request.form['course']
        update_student(id, name, age, course)
        return redirect(url_for('index'))
    else:
        # Fetch student data to pre-fill form
        student = get_student_by_id(id)
        return render_template('update.html', student=student, id=id)

if __name__ == '__main__':
    app.run(debug=True)

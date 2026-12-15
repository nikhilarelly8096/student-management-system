
from flask import Flask, render_template, request, redirect, url_for, flash

from database import (
    create_table,
    add_student_db,
    get_all_students,
    get_student,
    update_student_db,
    delete_student_db
)

app = Flask(__name__)

app.secret_key = "student_management_secret_key"

# Create database table
create_table()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Add student
@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        age = request.form.get("age", "").strip()
        gender = request.form.get("gender", "").strip()
        student_class = request.form.get("student_class", "").strip()
        year = request.form.get("year", "").strip()
        phone = request.form.get("phone", "").strip()

        if not all([
            first_name, last_name, age, gender,
            student_class, year, phone
        ]):
            flash("Please fill all fields.", "danger")
            return redirect(url_for("add_student"))

        try:
            age = int(age)

            if age <= 0:
                raise ValueError

            if not phone.isdigit() or len(phone) != 10:
                flash("Enter a valid 10-digit phone number.", "danger")
                return redirect(url_for("add_student"))

            add_student_db(
                first_name,
                last_name,
                age,
                gender,
                student_class,
                year,
                phone
            )

            flash("Student added successfully!", "success")
            return redirect(url_for("show_all"))

        except ValueError:
            flash("Enter a valid age.", "danger")
            return redirect(url_for("add_student"))

    return render_template("add_student.html")


# Show all students
@app.route("/showall")
def show_all():

    students = get_all_students()

    return render_template(
        "show_all.html",
        students=students
    )


# Search student
@app.route("/search", methods=["GET", "POST"])
def search_student():

    student = None

    if request.method == "POST":

        student_id = request.form.get("student_id", "").strip()

        if student_id.isdigit():
            student = get_student(int(student_id))

            if student is None:
                flash("Student not found.", "warning")
        else:
            flash("Enter a valid student ID.", "danger")

    return render_template(
        "search.html",
        student=student
    )


# Update student
@app.route("/update/<int:student_id>", methods=["GET", "POST"])
def update_student(student_id):

    student = get_student(student_id)

    if student is None:
        flash("Student not found.", "danger")
        return redirect(url_for("show_all"))

    if request.method == "POST":

        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        age = request.form.get("age", "").strip()
        gender = request.form.get("gender", "").strip()
        student_class = request.form.get("student_class", "").strip()
        year = request.form.get("year", "").strip()
        phone = request.form.get("phone", "").strip()

        if not all([
            first_name, last_name, age, gender,
            student_class, year, phone
        ]):
            flash("Please fill all fields.", "danger")
            return redirect(url_for("update_student", student_id=student_id))

        try:
            age = int(age)

            if age <= 0:
                raise ValueError

            if not phone.isdigit() or len(phone) != 10:
                flash("Enter a valid 10-digit phone number.", "danger")
                return redirect(url_for("update_student", student_id=student_id))

            update_student_db(
                student_id,
                first_name,
                last_name,
                age,
                gender,
                student_class,
                year,
                phone
            )

            flash("Student updated successfully!", "success")
            return redirect(url_for("show_all"))

        except ValueError:
            flash("Enter a valid age.", "danger")
            return redirect(url_for("update_student", student_id=student_id))

    return render_template(
        "update_student.html",
        student=student
    )


# Delete student
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    student = get_student(student_id)

    if student is not None:
        delete_student_db(student_id)
        flash("Student deleted successfully!", "success")
    else:
        flash("Student not found.", "warning")

    return redirect(url_for("show_all"))


# Run Flask
if __name__ == "__main__":
    app.run(debug=True)

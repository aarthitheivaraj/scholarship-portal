from flask import Flask, render_template, request, redirect, url_for, session
# import mysql.connector

app = Flask(__name__)
app.secret_key = "scholarship_secret_key"

# ==========================
# MySQL Connection Function
# ==========================
# def get_db_connection():
#     return mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="Aarthi@2007",
#         database="scholarship_portal"
#     )

# ==========================
# Login Page + Login Check
# ==========================
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        # db = get_db_connection()
        # cursor = db.cursor(dictionary=True)

        # cursor.execute(
        #     "SELECT * FROM users WHERE email=%s AND password=%s",
        #     (email, password)
        # )
        # user = cursor.fetchone()

        # cursor.close()
        # db.close()

        # Temporary dummy user for Vercel without MySQL
        user = {"email": email, "fullname": "Aarthi"}

        if user:
            session['user_email'] = user['email']
            session['user_name'] = user['fullname']
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Invalid email or password")

    return render_template('login.html')


# ==========================
# Register Page
# ==========================
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        fullname = request.form['fullname']
        email = request.form['email']
        password = request.form['password']

        # db = get_db_connection()
        # cursor = db.cursor()

        # cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        # existing_user = cursor.fetchone()

        # Temporary value for Vercel without MySQL
        existing_user = None

        if existing_user:
            # cursor.close()
            # db.close()
            return render_template('register.html', error="Email already registered")

        # cursor.execute(
        #     "INSERT INTO users (fullname, email, password) VALUES (%s, %s, %s)",
        #     (fullname, email, password)
        # )
        # db.commit()

        # cursor.close()
        # db.close()

        return redirect(url_for('login'))

    return render_template('register.html')


# ==========================
# Forgot Password Page
# ==========================
@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form['email']
        new_password = request.form['new_password']

        # db = get_db_connection()
        # cursor = db.cursor()

        # cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        # user = cursor.fetchone()

        # Temporary value for Vercel without MySQL
        user = True

        if user:
            return redirect(url_for('login'))
        else:
            return render_template('forgot_password.html', error="Email not found")

    return render_template('forgot_password.html')


# ==========================
# Home Page
# ==========================
@app.route('/home')
def home():
    if 'user_email' not in session:
        return redirect(url_for('login'))
    return render_template('home.html', user_name=session.get('user_name'))


# ==========================
# Scholarship Page
# ==========================
@app.route('/scholarships')
def scholarships():
    if 'user_email' not in session:
        return redirect(url_for('login'))
    return render_template('scholarships.html')


# ==========================
# Contact Page
# ==========================
@app.route('/contact')
def contact():
    if 'user_email' not in session:
        return redirect(url_for('login'))
    return render_template('contact.html')


# ==========================
# Apply Page
# ==========================
@app.route('/apply', methods=['GET', 'POST'])
def apply():
    if 'user_email' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        fullname = request.form['fullname']
        regno = request.form['regno']
        email = request.form['email']
        phone = request.form['phone']
        college = request.form['college']
        department = request.form['department']
        year = request.form['year']
        cgpa = request.form['cgpa']
        income = request.form['income']
        scholarship = request.form['scholarship']
        essay = request.form['essay']

        # db = get_db_connection()
        # cursor = db.cursor()

        # sql = """
        # INSERT INTO applications
        # (fullname, regno, email, phone, college, department, year, cgpa, income, scholarship, essay, status)
        # VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        # """

        values = (
            fullname, regno, email, phone, college,
            department, year, cgpa, income,
            scholarship, essay, "Pending"
        )

        # cursor.execute(sql, values)
        # db.commit()

        # cursor.close()
        # db.close()

        return render_template("success.html")

    return render_template("apply.html")


# ==========================
# Dashboard - Show all applications of logged in student
# ==========================
@app.route('/dashboard')
def dashboard():
    if 'user_email' not in session:
        return redirect(url_for('login'))

    # db = get_db_connection()
    # cursor = db.cursor(dictionary=True)

    # cursor.execute("SELECT * FROM applications ORDER BY id DESC")
    # students = cursor.fetchall()

    # cursor.close()
    # db.close()

    # Temporary empty list for Vercel without MySQL
    students = []

    return render_template("dashboard.html", students=students)


# ==========================
# Logout
# ==========================
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))
    app=app

# ==========================
# Run App
# ==========================
if __name__ == '__main__':
    app.run(debug=True)
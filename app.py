from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "scholarship_secret_key"

# Temporary list to store applications
students_data = []


# ==========================
# Login Page
# ==========================
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        # Temporary dummy login
        user = {
            "email": email,
            "fullname": "Aarthi"
        }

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

        # Temporary register without MySQL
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

        # Temporary forgot password without MySQL
        return redirect(url_for('login'))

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
        student = {
            "id": len(students_data) + 1,
            "fullname": request.form['fullname'],
            "regno": request.form['regno'],
            "email": request.form['email'],
            "phone": request.form['phone'],
            "college": request.form['college'],
            "department": request.form['department'],
            "year": request.form['year'],
            "cgpa": request.form['cgpa'],
            "income": request.form['income'],
            "scholarship": request.form['scholarship'],
            "essay": request.form['essay'],
            "status": "Pending"
        }

        students_data.append(student)

        return render_template("success.html")

    return render_template("apply.html")


# ==========================
# Dashboard Page
# ==========================
@app.route('/dashboard')
def dashboard():
    if 'user_email' not in session:
        return redirect(url_for('login'))

    return render_template("dashboard.html", students=students_data)


# ==========================
# Logout
# ==========================
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for, session
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required,
    get_jwt_identity
)

app = Flask(__name__)

# Secret Keys
app.secret_key = "scholarship_secret_key"
app.config["JWT_SECRET_KEY"] = "ScholarshipPortalJWTSecretKey2026Secure123456789"

jwt = JWTManager(app)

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

        # Temporary Dummy User
        user = {
            "email": email,
            "fullname": "Aarthi"
        }

        if user:

            print("Login Successful")

            # Generate JWT Token
            access_token = create_access_token(identity=user["email"])

            print("\n========== JWT TOKEN ==========")
            print(access_token)
            print("===============================\n")

            # Store JWT in Session
            session["jwt_token"] = access_token

            # Store User Details
            session["user_email"] = user["email"]
            session["user_name"] = user["fullname"]

            return redirect(url_for("home"))

        else:
            return render_template(
                "login.html",
                error="Invalid Email or Password"
            )

    return render_template("login.html")


# ==========================
# Register Page
# ==========================
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        fullname = request.form['fullname']
        email = request.form['email']
        password = request.form['password']

        # Temporary (Without MySQL)
        return redirect(url_for('login'))

    return render_template('register.html')


# ==========================
# Forgot Password
# ==========================
@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():

    if request.method == 'POST':

        email = request.form['email']
        new_password = request.form['new_password']

        # Temporary (Without MySQL)
        return redirect(url_for('login'))

    return render_template('forgot_password.html')


# ==========================
# Home Page
# ==========================
@app.route('/home')
def home():

    if "user_email" not in session:
        return redirect(url_for("login"))

    return render_template(
        "home.html",
        user_name=session.get("user_name")
    )


# ==========================
# Scholarship Page
# ==========================
@app.route('/scholarships')
def scholarships():

    if "user_email" not in session:
        return redirect(url_for("login"))

    return render_template("scholarships.html")


# ==========================
# Contact Page
# ==========================
@app.route('/contact')
def contact():

    if "user_email" not in session:
        return redirect(url_for("login"))

    return render_template("contact.html")


# ==========================
# Apply Page
# ==========================
@app.route('/apply', methods=['GET', 'POST'])
def apply():

    if "user_email" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        student = {
            "id": len(students_data) + 1,
            "fullname": request.form["fullname"],
            "regno": request.form["regno"],
            "email": request.form["email"],
            "phone": request.form["phone"],
            "college": request.form["college"],
            "department": request.form["department"],
            "year": request.form["year"],
            "cgpa": request.form["cgpa"],
            "income": request.form["income"],
            "scholarship": request.form["scholarship"],
            "essay": request.form["essay"],
            "status": "Pending"
        }

        students_data.append(student)

        return render_template("success.html")

    return render_template("apply.html")


# ==========================
# Dashboard
# ==========================
@app.route('/dashboard')
def dashboard():

    if "user_email" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        students=students_data
    )


# ==========================
# JWT Protected Route
# ==========================
@app.route('/profile')
@jwt_required()
def profile():

    current_user = get_jwt_identity()

    return {
        "message": "JWT Verified Successfully",
        "email": current_user
    }


# ==========================
# Logout
# ==========================
@app.route('/logout')
def logout():

    session.clear()

    return redirect(url_for("login"))


# ==========================
# Run Flask App
# ==========================
if __name__ == '__main__':
    app.run(debug=True)

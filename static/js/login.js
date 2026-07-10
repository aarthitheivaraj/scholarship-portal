console.log("login.js loaded successfully");

/* =========================
   GET ELEMENTS
========================= */
const loginForm = document.getElementById("loginForm");
const emailInput = document.getElementById("email");
const passwordInput = document.getElementById("password");
const toggleBtn = document.getElementById("toggleBtn");
const loginBtn = document.getElementById("loginBtn");
const emailError = document.getElementById("emailError");
const passwordError = document.getElementById("passwordError");

/* =========================
   EMAIL VALIDATION FUNCTION
========================= */
function isValidEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
}

/* =========================
   TOGGLE PASSWORD
========================= */
if (toggleBtn && passwordInput) {
    toggleBtn.addEventListener("click", function () {
        if (passwordInput.type === "password") {
            passwordInput.type = "text";
            toggleBtn.textContent = "🙈";
        } else {
            passwordInput.type = "password";
            toggleBtn.textContent = "👁";
        }
    });
}

/* =========================
   EMAIL INPUT
   - convert to lowercase
   - trim spaces
   - console before/after
========================= */
if (emailInput) {
    emailInput.addEventListener("input", function () {
        const before = emailInput.value;
        const after = before.trim().toLowerCase();

        console.log("EMAIL BEFORE:", before);
        console.log("EMAIL AFTER :", after);

        emailInput.value = after;

        if (after === "") {
            emailError.textContent = "Email is required";
        } else if (!isValidEmail(after)) {
            emailError.textContent = "Enter a valid email address";
        } else {
            emailError.textContent = "";
        }
    });
}

/* =========================
   PASSWORD INPUT
   - trim spaces
   - console before/after
========================= */
if (passwordInput) {
    passwordInput.addEventListener("input", function () {
        const before = passwordInput.value;
        const after = before.trim();

        console.log("PASSWORD BEFORE:", before);
        console.log("PASSWORD AFTER :", after);

        passwordInput.value = after;

        if (after === "") {
            passwordError.textContent = "Password is required";
        } else if (after.length < 4) {
            passwordError.textContent = "Password must be at least 4 characters";
        } else {
            passwordError.textContent = "";
        }
    });
}

/* =========================
   FORM SUBMIT
========================= */
if (loginForm) {
    loginForm.addEventListener("submit", function (event) {
        let valid = true;

        const emailBefore = emailInput.value;
        const emailAfter = emailBefore.trim().toLowerCase();

        const passwordBefore = passwordInput.value;
        const passwordAfter = passwordBefore.trim();

        console.log("===== LOGIN FORM SUBMIT =====");
        console.log("EMAIL BEFORE SUBMIT:", emailBefore);
        console.log("EMAIL AFTER SUBMIT :", emailAfter);
        console.log("PASSWORD BEFORE SUBMIT:", passwordBefore);
        console.log("PASSWORD AFTER SUBMIT :", passwordAfter);

        emailInput.value = emailAfter;
        passwordInput.value = passwordAfter;

        emailError.textContent = "";
        passwordError.textContent = "";

        if (emailAfter === "") {
            emailError.textContent = "Email is required";
            valid = false;
        } else if (!isValidEmail(emailAfter)) {
            emailError.textContent = "Enter a valid email address";
            valid = false;
        }

        if (passwordAfter === "") {
            passwordError.textContent = "Password is required";
            valid = false;
        } else if (passwordAfter.length < 4) {
            passwordError.textContent = "Password must be at least 4 characters";
            valid = false;
        }

        if (!valid) {
            event.preventDefault();
            return;
        }

        loginBtn.disabled = true;
        loginBtn.textContent = "Logging in...";
    });
}
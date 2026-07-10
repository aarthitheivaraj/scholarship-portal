console.log("apply.js loaded successfully");

/* =========================
   GET ELEMENTS
========================= */
const sections = document.querySelectorAll(".form-section");
const steps = document.querySelectorAll(".step");
const applyForm = document.getElementById("applyForm");

const fullname = document.getElementById("fullname");
const regno = document.getElementById("regno");
const email = document.getElementById("email");
const phone = document.getElementById("phone");
const college = document.getElementById("college");
const department = document.getElementById("department");
const cgpa = document.getElementById("cgpa");
const income = document.getElementById("income");
const essay = document.getElementById("essay");
const charCount = document.getElementById("charCount");

let currentStep = 1;

/* =========================
   COMMON LOG FUNCTION
========================= */
function logBeforeAfter(fieldName, before, after) {
    console.log(fieldName + " BEFORE:", before);
    console.log(fieldName + " AFTER :", after);
    console.log("-----------------------------------");
}

/* =========================
   CAPITALIZE EACH WORD
   Example:
   aARthi rAjA -> Aarthi Raja
   infoRMATION teCHNOLOGY -> Information Technology
========================= */
function capitalizeWords(value) {
    return value
        .toLowerCase()
        .replace(/\b\w/g, function (char) {
            return char.toUpperCase();
        });
}

/* =========================
   STEP NAVIGATION
========================= */
function goToStep(stepNum) {
    sections.forEach(section => {
        section.classList.toggle("active", Number(section.dataset.section) === stepNum);
    });

    steps.forEach(step => {
        const stepNumber = Number(step.dataset.step);
        step.classList.toggle("active", stepNumber === stepNum);
        step.classList.toggle("done", stepNumber < stepNum);
    });

    currentStep = stepNum;
    window.scrollTo({ top: 0, behavior: "smooth" });
}

/* =========================
   NEXT BUTTON VALIDATION
========================= */
document.querySelectorAll(".next-btn").forEach(button => {
    button.addEventListener("click", function () {
        const activeSection = document.querySelector(".form-section.active");
        const requiredFields = activeSection.querySelectorAll("[required]");

        for (let field of requiredFields) {
            if (!field.value.trim()) {
                field.reportValidity();
                return;
            }
        }

        // Step 1 phone validation
        if (activeSection.contains(phone)) {
            if (!/^\d{10}$/.test(phone.value)) {
                alert("Phone number must contain exactly 10 digits");
                phone.focus();
                return;
            }
        }

        // Step 2 CGPA validation
        if (activeSection.contains(cgpa)) {
            const cgpaValue = parseFloat(cgpa.value);
            if (isNaN(cgpaValue) || cgpaValue < 0 || cgpaValue > 10) {
                alert("CGPA must be between 0 and 10");
                cgpa.focus();
                return;
            }
        }

        if (currentStep < 3) {
            goToStep(currentStep + 1);
        }
    });
});

/* =========================
   BACK BUTTON
========================= */
document.querySelectorAll(".back-btn").forEach(button => {
    button.addEventListener("click", function () {
        if (currentStep > 1) {
            goToStep(currentStep - 1);
        }
    });
});

/* =========================
   FULL NAME -> Capitalize each word
========================= */
if (fullname) {
    fullname.addEventListener("input", function () {
        const before = this.value;
        const after = capitalizeWords(before);
        logBeforeAfter("Full Name", before, after);
        this.value = after;
    });
}

/* =========================
   REGISTER NUMBER -> UPPERCASE
   Example:
   23it001 -> 23IT001
========================= */
if (regno) {
    regno.addEventListener("input", function () {
        const before = this.value;
        const after = before.toUpperCase();
        logBeforeAfter("Register Number", before, after);
        this.value = after;
    });
}

/* =========================
   EMAIL -> LOWERCASE
========================= */
if (email) {
    email.addEventListener("input", function () {
        const before = this.value;
        const after = before.toLowerCase();
        logBeforeAfter("Email", before, after);
        this.value = after;
    });
}

/* =========================
   PHONE -> only digits, max 10
========================= */
if (phone) {
    phone.addEventListener("input", function () {
        const before = this.value;
        let after = before.replace(/\D/g, ""); // remove non-digits
        after = after.slice(0, 10);            // max 10 digits
        logBeforeAfter("Phone", before, after);
        this.value = after;
    });
}

/* =========================
   COLLEGE NAME -> Capitalize each word
   Example:
   k ramakrishnan college of engineering
   -> K Ramakrishnan College Of Engineering
========================= */
if (college) {
    college.addEventListener("input", function () {
        const before = this.value;
        const after = capitalizeWords(before);
        logBeforeAfter("College Name", before, after);
        this.value = after;
    });
}

/* =========================
   DEPARTMENT -> Capitalize each word
   Example:
   information technology
   -> Information Technology
========================= */
if (department) {
    department.addEventListener("input", function () {
        const before = this.value;
        const after = capitalizeWords(before);
        logBeforeAfter("Department", before, after);
        this.value = after;
    });
}

/* =========================
   CGPA -> FLOAT ALLOWED (0 to 10)
   Examples:
   8
   8.5
   9.25
========================= */
if (cgpa) {
    cgpa.addEventListener("input", function () {
        const before = this.value;
        let after = before;

        // allow only digits and dot
        after = after.replace(/[^0-9.]/g, "");

        // only one dot allowed
        const parts = after.split(".");
        if (parts.length > 2) {
            after = parts[0] + "." + parts.slice(1).join("");
        }

        // only 2 digits after decimal
        if (after.includes(".")) {
            let splitValue = after.split(".");
            splitValue[1] = splitValue[1].slice(0, 2);
            after = splitValue[0] + "." + splitValue[1];
        }

        // max 10
        if (parseFloat(after) > 10) {
            after = "10";
        }

        logBeforeAfter("CGPA", before, after);
        this.value = after;
    });
}

/* =========================
   INCOME -> INTEGER ONLY
========================= */
if (income) {
    income.addEventListener("input", function () {
        const before = this.value;
        const after = before.replace(/\D/g, "");
        logBeforeAfter("Income", before, after);
        this.value = after;
    });
}

/* =========================
   ESSAY CHARACTER COUNT
========================= */
if (essay && charCount) {
    essay.addEventListener("input", function () {
        charCount.textContent = this.value.length;
        console.log("Essay current length:", this.value.length);
        console.log("-----------------------------------");
    });
}

/* =========================
   FILE NAME DISPLAY
========================= */
document.querySelectorAll('input[type="file"]').forEach(input => {
    input.addEventListener("change", function () {
        const fileNameSpan = this.parentElement.querySelector(".file-name");

        if (this.files.length > 0) {
            fileNameSpan.textContent = this.files[0].name;
            fileNameSpan.classList.add("chosen");
            console.log(this.name + " selected:", this.files[0].name);
        } else {
            fileNameSpan.textContent = fileNameSpan.dataset.default;
            fileNameSpan.classList.remove("chosen");
        }
        console.log("-----------------------------------");
    });
});

/* =========================
   FORM SUBMIT
========================= */
if (applyForm) {
    applyForm.addEventListener("submit", function (event) {
        // phone validation
        if (!/^\d{10}$/.test(phone.value)) {
            alert("Phone number must contain exactly 10 digits");
            phone.focus();
            event.preventDefault();
            return;
        }

        // cgpa validation
        const cgpaValue = parseFloat(cgpa.value);
        if (isNaN(cgpaValue) || cgpaValue < 0 || cgpaValue > 10) {
            alert("CGPA must be between 0 and 10");
            cgpa.focus();
            event.preventDefault();
            return;
        }

        console.log("===== FORM SUBMISSION DATA =====");

        const formData = new FormData(applyForm);

        for (let [key, value] of formData.entries()) {
            if (value instanceof File) {
                console.log(key + ":", value.name);
            } else {
                console.log(key + ":", value);
            }
        }

        console.log("===== FORM SUBMITTED SUCCESSFULLY =====");

        const submitBtn = document.getElementById("submitBtn");
        if (submitBtn) {
            submitBtn.disabled = true;
            submitBtn.textContent = "Submitting...";
        }
    });
}
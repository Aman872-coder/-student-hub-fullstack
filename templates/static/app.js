```javascript
// StudentHub JavaScript

document.addEventListener("DOMContentLoaded", function () {

    // Show and hide password
    const passwordInputs = document.querySelectorAll(
        'input[type="password"]'
    );

    passwordInputs.forEach(function (input) {
        input.addEventListener("dblclick", function () {
            input.type = input.type === "password" ? "text" : "password";
        });
    });

    // Form validation
    const forms = document.querySelectorAll("form");

    forms.forEach(function (form) {
        form.addEventListener("submit", function (event) {

            const password = form.querySelector(
                'input[name="password"]'
            );

            if (password && password.value.length < 6) {
                event.preventDefault();
                alert("Password must contain at least 6 characters!");
                return;
            }

        });
    });

    // Confirm logout
    const logoutButtons = document.querySelectorAll(".logout");

    logoutButtons.forEach(function (button) {
        button.addEventListener("click", function (event) {
            const confirmLogout = confirm(
                "Are you sure you want to logout?"
            );

            if (!confirmLogout) {
                event.preventDefault();
            }
        });
    });

    // Welcome message
    console.log("Welcome to StudentHub!");

    // Current date
    const dateElement = document.getElementById("currentDate");

    if (dateElement) {
        dateElement.textContent = new Date().toLocaleDateString(
            "en-IN",
            {
                day: "numeric",
                month: "long",
                year: "numeric"
            }
        );
    }

});

// Dashboard greeting
function showWelcome(name) {
    alert("Welcome to StudentHub, " + name + "!");
}

// Delete confirmation
function confirmDelete() {
    return confirm("Are you sure you want to delete this record?");
}

// Search records
function searchRecords() {
    const input = document.getElementById("searchInput");

    if (!input) return;

    const filter = input.value.toLowerCase();
    const rows = document.querySelectorAll("#studentTable tbody tr");

    rows.forEach(function (row) {
        row.style.display = row.textContent.toLowerCase().includes(filter)
            ? ""
            : "none";
    });
}
```

const API = "http://127.0.0.1:5000";

// LOGIN
async function login() {
    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    let res = await fetch(API + "/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
        credentials: "include"  // <<< important
    });

    let data = await res.json();

    if (data.success) {
        localStorage.setItem("user", JSON.stringify(data.user));
        localStorage.setItem("role", data.user.role);
        window.location.href = "index.html";
    } else {
        alert(data.message);
    }
}

// REGISTER
async function register() {
    let name = document.getElementById("name").value;
    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    let res = await fetch(API + "/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email, password }),
        credentials: "include"
    });

    let data = await res.json();
    alert(data.message);

    if (data.success) {
        window.location.href = "login.html";
    }
}

// DASHBOARD LOGIC
let user = JSON.parse(localStorage.getItem("user"));

if (user) {
    document.getElementById("guestView").style.display = "none";
    document.getElementById("userView").style.display = "block";
    document.getElementById("username").innerText = user.name;
}

// LOGOUT
async function logout() {
    await fetch(API + "/logout", { method: "POST", credentials: "include" });
    localStorage.removeItem("user");
    localStorage.removeItem("role");
    location.reload();
}

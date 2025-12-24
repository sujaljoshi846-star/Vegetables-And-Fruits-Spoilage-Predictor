let currentUser = null;

/* =========================
   TOGGLE PASSWORD VISIBILITY
========================= */
function togglePassword() {
    const pwd = document.getElementById("password");
    pwd.type = pwd.type === "password" ? "text" : "password";
}

/* =========================
   LOGIN USER (FLASK + MYSQL)
========================= */
function loginUser() {
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    const errorBox = document.getElementById("loginError");
    errorBox.textContent = "";

    if (!email || !password) {
        errorBox.textContent = "Please enter email and password!";
        return;
    }

    fetch("http://localhost:5000/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
    })
    .then(res => res.json())
    .then(data => {
        if (data.error) {
            errorBox.textContent = data.error;
        } else {
            alert("Login successful!");
            currentUser = data.user;
            document.getElementById("loginModal").style.display = "none";
        }
    })
    .catch(() => {
        errorBox.textContent = "Server connection failed!";
    });
}

/* =========================
   IMAGE PREVIEW
========================= */
const imageUpload = document.getElementById("imageUpload");
const previewImage = document.getElementById("previewImage");

if (imageUpload) {
    imageUpload.addEventListener("change", () => {
        const file = imageUpload.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = () => {
                previewImage.src = reader.result;
                previewImage.classList.remove("d-none");
            };
            reader.readAsDataURL(file);
        }
    });
}

/* =========================
   PREDICT FRESHNESS
========================= */
function predictFreshness() {
    if (!currentUser) {
        alert("Please login first!");
        document.getElementById("loginModal").style.display = "block";
        return;
    }

    const temperature = document.getElementById("temperature").value;
    const humidity = document.getElementById("humidity").value;
    const storageDays = document.getElementById("storageDays").value;

    if (!temperature || !humidity || !storageDays) {
        alert("Please fill all fields!");
        return;
    }

    const results = [
        "Fresh 🍏 (5 days remaining)",
        "Spoiling ⚠️ (2 days remaining)",
        "Spoiled ❌ (Not safe to consume)"
    ];

    const freshnessScore = results[Math.floor(Math.random() * results.length)];
    document.getElementById("result").textContent = freshnessScore;

    fetch("http://localhost:5000/freshness", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            email: currentUser.email,
            temperature,
            humidity,
            storageDays,
            freshnessScore
        })
    })
    .catch(err => console.error("Freshness save error:", err));
}

/* =========================
   CONTACT FORM
========================= */
function submitContact() {
    const name = document.getElementById("contactName").value.trim();
    const email = document.getElementById("contactEmail").value.trim();
    const message = document.getElementById("contactMessage").value.trim();

    if (!name || !email || !message) {
        alert("Please fill all fields!");
        return;
    }

    fetch("http://localhost:5000/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email, message })
    })
    .then(() => {
        document.getElementById("contactResult").textContent = "Message sent successfully!";
    })
    .catch(() => {
        document.getElementById("contactResult").textContent = "Failed to send message!";
    });
}

/* =========================
   FORCE LOGIN ON PAGE LOAD
========================= */
window.onload = () => {
    document.getElementById("loginModal").style.display = "block";
};

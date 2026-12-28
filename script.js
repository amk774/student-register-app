const API_URL = "http://127.0.0.1:8000";

async function registerUser(event) {
  event?.preventDefault();

  const username = document.getElementById("registerUsername").value.trim();
  const password = document.getElementById("registerPassword").value;
  const grade = document.getElementById("registerGrade").value.trim();

  try {
    const response = await fetch(`${API_URL}/register`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password, grade }),
    });

    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
      alert(data.detail || "Registration failed");
      return;
    }

    alert("Account created successfully!");
  } catch {
    alert("تعذر الاتصال بالسيرفر");
  }
}

document.getElementById("registerForm")?.addEventListener("submit", registerUser);

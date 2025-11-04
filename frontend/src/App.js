import React, { useState } from "react";

function App() {
  const [email, setEmail] = useState("");
  const [oldPassword, setOldPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [message, setMessage] = useState("");

  const handleReset = async (e) => {
    e.preventDefault();
    try {
      const response = await fetch("http://127.0.0.1:8000/users/reset_password/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          email,
          old_password: oldPassword,
          new_password: newPassword,
        }),
      });

      const data = await response.json();

      if (response.ok) {
        setMessage("✅ Password successfully reset!");
      } else {
        setMessage(`❌ Error: ${data.detail || "Something went wrong."}`);
      }
    } catch (error) {
      setMessage("❌ Server bilan bog‘lanishda xato!");
    }
  };

  return (
    <div style={{ maxWidth: "400px", margin: "80px auto", fontFamily: "Arial" }}>
      <h2>Reset Password</h2>
      <form onSubmit={handleReset}>
        <label>Email:</label>
        <input
          type="email"
          placeholder="example@gmail.com"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
        />
        <br />

        <label>Old Password:</label>
        <input
          type="password"
          placeholder="Old password"
          value={oldPassword}
          onChange={(e) => setOldPassword(e.target.value)}
          required
        />
        <br />

        <label>New Password:</label>
        <input
          type="password"
          placeholder="New password"
          value={newPassword}
          onChange={(e) => setNewPassword(e.target.value)}
          required
        />
        <br />

        <button type="submit">Reset Password</button>
      </form>

      {message && (
        <p
          style={{
            marginTop: "20px",
            color: message.startsWith("✅") ? "green" : "red",
          }}
        >
          {message}
        </p>
      )}
    </div>
  );
}

export default App;

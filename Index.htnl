<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Login</title>
<style>
body {
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #1e3c72, #2a5298);
    height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
}
.login-box {
    background: white;
    padding: 30px;
    border-radius: 8px;
    width: 300px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.3);
}
input, button {
    width: 100%;
    padding: 10px;
    margin-top: 10px;
}
button {
    background: #1e3c72;
    color: white;
    border: none;
    cursor: pointer;
}
.error {
    color: red;
    text-align: center;
    margin-top: 10px;
}
</style>
</head>
<body>

<div class="login-box">
<h2>Login</h2>
<input type="text" id="username" placeholder="Username">
<input type="password" id="password" placeholder="Password">
<button onclick="login()">Login</button>
<div class="error" id="error"></div>
</div>

<script>
function login() {
    if (
        document.getElementById("username").value === "jangkar" &&
        document.getElementById("password").value === "mikail1"
    ) {
        alert("Login berhasil!");
    } else {
        document.getElementById("error").innerText = "Username atau password salah!";
    }
}
</script>

</body>
</html>

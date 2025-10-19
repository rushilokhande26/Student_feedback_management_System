<?php
session_start();
$servername = "localhost";
$username = "root";
$password = "";
$database = "feedback_system";

// Create Database Connection.................
$conn = new mysqli($servername, $username, $password, $database);
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

// Check if the Request is POST................
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $name = $_POST['name'];
    $email = $_POST['email'];
    $password = password_hash($_POST['password'], PASSWORD_DEFAULT);

    // Check if Email Already Exists.........................
    $checkEmail = "SELECT email FROM users WHERE email=?";
    $stmtCheck = $conn->prepare($checkEmail);
    $stmtCheck->bind_param("s", $email);
    $stmtCheck->execute();
    $stmtCheck->store_result();

    if ($stmtCheck->num_rows > 0) {
        echo "<script>alert('Email already exists! Try logging in.'); window.location.href='signup.html';</script>";
        exit();
    }
    $stmtCheck->close();

    // Insert New User................................
    $sql = "INSERT INTO users (name, email, password) VALUES (?, ?, ?)";
    $stmt = $conn->prepare($sql);
    $stmt->bind_param("sss", $name, $email, $password);

    if ($stmt->execute()) {
        $_SESSION['user_email'] = $email; // Store user email in session........................
        echo "<script>alert('Signup successful!'); window.location.href='select-year.html';</script>"; // Redirect to select-year.html
    } else {
        echo "<script>alert('Error: Unable to register. Try again.'); window.location.href='signup.html';</script>";
    }
    $stmt->close();
}
$conn->close();
?>

<?php
session_start();
$servername = "localhost";
$username = "root";
$password = "";
$database = "feedback_system";

 // Create Database Connection----------------
$conn = new mysqli($servername, $username, $password, $database);
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

// Check if the Request is POST------------------
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $email = $_POST['email'];
    $password = $_POST['password'];

    // Check if Email Exists-------------------------------
    $sql = "SELECT id, name, password FROM users WHERE email=?";
    $stmt = $conn->prepare($sql);
    $stmt->bind_param("s", $email);
    $stmt->execute();
    $stmt->store_result();
    
    if ($stmt->num_rows > 0) {
        $stmt->bind_result($id, $name, $hashed_password);
        $stmt->fetch();

        // Verify Password-------
        if (password_verify($password, $hashed_password)) {
            $_SESSION['user_id'] = $id;
            $_SESSION['user_name'] = $name;
            $_SESSION['user_email'] = $email;
            
            //  Redirect to the next page-----
            header("Location: select-year.html");
            exit();
        } else {
            echo "<script>alert('Incorrect password. Try again!'); window.location.href='login.html';</script>";
        }
    } else {
        echo "<script>alert('Email not found. Please sign up first.'); window.location.href='signup.html';</script>";
    }
    $stmt->close();
}
$conn->close();
?>

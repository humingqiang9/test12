<?php
// Check if the request method is POST
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Sanitize and retrieve form data
    $name = htmlspecialchars($_POST['name'] ?? '');
    $email = htmlspecialchars($_POST['email'] ?? '');
    $message = htmlspecialchars($_POST['message'] ?? '');

    // Basic validation
    if (empty($name) || empty($email) || empty($message)) {
        die("Error: All fields are required.");
    }

    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        die("Error: Invalid email format.");
    }

    // Example: Save data to a text file (ensure the file is writable)
    $data = "Name: $name\nEmail: $email\nMessage: $message\n" . str_repeat("-", 20) . "\n";
    $file = 'form_submissions.txt';
    if (file_put_contents($file, $data, FILE_APPEND | LOCK_EX)) {
        echo "Form data successfully saved.";
    } else {
        echo "Error saving data.";
    }
} else {
    echo "Invalid request method.";
}
?>
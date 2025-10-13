<?php
// Check if the request method is POST
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // Assume the form has fields named 'name' and 'email'
    $name = $_POST['name'] ?? '';
    $email = $_POST['email'] ?? '';

    // Basic validation
    if (!empty($name) && !empty($email)) {
        // In a real application, you would sanitize and validate the input here.
        // For example, using filter_var for the email.
        $email = filter_var($email, FILTER_SANITIZE_EMAIL);
        if (filter_var($email, FILTER_VALIDATE_EMAIL)) {
            // Process the data (e.g., save to database, send email, etc.)
            // Here we just print a success message
            echo "Form processed successfully! Name: " . htmlspecialchars($name) . ", Email: " . htmlspecialchars($email);
        } else {
            echo "Invalid email format.";
        }
    } else {
        echo "Please fill in all required fields.";
    }
} else {
    // If not a POST request, show a simple form for testing
    echo '
    <form method="post">
        Name: <input type="text" name="name" required><br>
        Email: <input type="email" name="email" required><br>
        <input type="submit" value="Submit">
    </form>
    ';
}
?>
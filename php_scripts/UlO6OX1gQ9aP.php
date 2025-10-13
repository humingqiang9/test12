<?php
// Проверяем, был ли запрос отправлен методом POST
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Инициализируем переменные для ошибок и данных
    $name = $email = "";
    $nameErr = $emailErr = "";

    // Проверяем иsanitize (для простоты в этом примере - просто обрезаем пробелы) данные
    if (empty($_POST["name"])) {
        $nameErr = "Имя обязательно.";
    } else {
        $name = trim($_POST["name"]);
        if (empty($name)) {
            $nameErr = "Имя не может быть пустым.";
        }
    }

    if (empty($_POST["email"])) {
        $emailErr = "Email обязателен.";
    } else {
        $email = trim($_POST["email"]);
        if (empty($email) || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
            $emailErr = "Некорректный email.";
        }
    }

    // Если нет ошибок, выводим данные
    if (empty($nameErr) && empty($emailErr)) {
        echo "Данные формы успешно получены!<br>";
        echo "Имя: " . htmlspecialchars($name) . "<br>";
        echo "Email: " . htmlspecialchars($email) . "<br>";
        // Здесь обычно данные сохраняются в базу данных или отправляются по email
    } else {
        // Выводим ошибки
        echo "Ошибка при обработке формы:<br>";
        echo $nameErr . "<br>";
        echo $emailErr . "<br>";
    }
} else {
    // Если запрос не POST, выводим сообщение
    echo "Данный файл предназначен для обработки форм методом POST.";
}
?>
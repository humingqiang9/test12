<?php
// Обработка формы после отправки
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Сбор данных из формы
    $name = $_POST["name"] ?? '';
    $email = $_POST["email"] ?? '';
    $message = $_POST["message"] ?? '';

    // Простая валидация (пример)
    if (empty($name) || empty($email) || empty($message)) {
        die("Все поля обязательны для заполнения!");
    }

    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        die("Неверный формат email!");
    }

    // Подготовка данных для сохранения
    $data = "Имя: " . $name . "\n";
    $data .= "Email: " . $email . "\n";
    $data .= "Сообщение: " . $message . "\n";
    $data .= "Время: " . date("Y-m-d H:i:s") . "\n";
    $data .= "--------------------------\n";

    // Имя файла для сохранения данных
    $filename = "form_data.txt";

    // Сохранение данных в файл
    if (file_put_contents($filename, $data, FILE_APPEND | LOCK_EX)) {
        echo "Данные успешно сохранены в $filename";
    } else {
        echo "Ошибка при сохранении данных.";
    }
} else {
    // Если форма не отправлена, отображаем HTML-форму
    ?>
    <!DOCTYPE html>
    <html>
    <head>
        <title>Форма обратной связи</title>
    </head>
    <body>
        <h2>Форма обратной связи</h2>
        <form method="post" action="<?php echo htmlspecialchars($_SERVER["PHP_SELF"]);?>">
            Имя: <input type="text" name="name" required><br><br>
            Email: <input type="email" name="email" required><br><br>
            Сообщение: <textarea name="message" required></textarea><br><br>
            <input type="submit" value="Отправить">
        </form>
    </body>
    </html>
    <?php
}
?>
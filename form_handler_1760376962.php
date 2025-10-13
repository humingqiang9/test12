<?php
// form_handler_1760376962.php
// Простой скрипт PHP для обработки данных формы

// Проверяем, был ли запрос методом POST
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // Собираем данные из формы
    $name = $_POST['name'] ?? '';
    $email = $_POST['email'] ?? '';

    // Простая валидация (в реальном приложении нужна более строгая проверка)
    if (!empty($name) && !empty($email)) {
        // Здесь можно добавить логику для сохранения в базу данных или отправки по email
        echo "<h1>Спасибо, $name!</h1>";
        echo "<p>Ваши данные:</p>";
        echo "<ul>";
        echo "<li>Имя: " . htmlspecialchars($name) . "</li>";
        echo "<li>Email: " . htmlspecialchars($email) . "</li>";
        echo "</ul>";

        // Пример логирования в файл
        $log_message = date('Y-m-d H:i:s') . " - Имя: $name, Email: $email\n";
        file_put_contents('form_submissions.log', $log_message, FILE_APPEND | LOCK_EX);
    } else {
        echo "<h1>Ошибка: Пожалуйста, заполните все поля.</h1>";
    }
} else {
    // Если запрос не POST, выводим форму
    ?>
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Форма обратной связи</title>
    </head>
    <body>
        <h1>Форма обратной связи</h1>
        <form method="post" action="">
            <label for="name">Имя:</label>
            <input type="text" id="name" name="name" required><br><br>

            <label for="email">Email:</label>
            <input type="email" id="email" name="email" required><br><br>

            <input type="submit" value="Отправить">
        </form>
    </body>
    </html>
    <?php
}
?>
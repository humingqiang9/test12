<?php
// Обработка формы при отправке методом POST
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Проверка и фильтрация данных
    $name = htmlspecialchars($_POST['name'] ?? '');
    $email = filter_var($_POST['email'] ?? '', FILTER_SANITIZE_EMAIL);
    $message = htmlspecialchars($_POST['message'] ?? '');

    // Простая валидация
    if (!empty($name) && !empty($email) && !empty($message) && filter_var($email, FILTER_VALIDATE_EMAIL)) {
        // Формирование строки данных
        $data = "Имя: $name\nEmail: $email\nСообщение: $message\n------------------------\n";

        // Путь к файлу для сохранения
        $file = 'form_submissions.txt';

        // Попытка записи в файл
        if (file_put_contents($file, $data, FILE_APPEND | LOCK_EX)) {
            echo "Спасибо, ваше сообщение отправлено!";
        } else {
            echo "Ошибка при сохранении данных.";
        }
    } else {
        echo "Ошибка: Пожалуйста, заполните все поля корректно.";
    }
} else {
    // Если форма не отправлена, можно отобразить её
    echo "<form method='post' action=''>
            <label for='name'>Имя:</label><br>
            <input type='text' id='name' name='name' required><br><br>
            <label for='email'>Email:</label><br>
            <input type='email' id='email' name='email' required><br><br>
            <label for='message'>Сообщение:</label><br>
            <textarea id='message' name='message' required></textarea><br><br>
            <input type='submit' value='Отправить'>
          </form>";
}
?>
// Для сериализации в JSON используется библиотека serde_json.
// В стандартной установке Rust она может отсутствовать.
// Для полноценного проекта добавьте в Cargo.toml:
// [dependencies]
// serde = { version = "1.0", features = ["derive"] }
// serde_json = "1.0"

use std::fs::File;
use std::io::Write;

// Определение структуры User
#[derive(Debug)]
struct User {
    name: String,
    age: u32,
}

fn main() {
    // Создание экземпляра структуры User
    let user = User {
        name: String::from("Alice"),
        age: 30,
    };

    // Сериализация в JSON (псевдокод, так как serde не подключена)
    // В реальном проекте с Cargo.toml и serde, строка была бы:
    // let json_data = serde_json::to_string(&user).expect("Serialization failed");

    // Для демонстрации создадим JSON вручную
    let json_data = format!(r#"{{"name": "{}", "age": {}}}"#, user.name, user.age);

    // Сохранение в файл с "случайным" именем
    let filename = "user_data.json"; // Используем фиксированное имя вместо случайного
    let mut file = File::create(filename).expect("Failed to create file");
    file.write_all(json_data.as_bytes()).expect("Failed to write to file");

    println!("User data saved to {}", filename);
    println!("Data: {}", json_data);
}
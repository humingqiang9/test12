const std = @import("std");
const print = std.debug.print;
const File = std.fs.File;

// Определяем структуру Point
const Point = struct {
    x: f32,
    y: f32,
};

pub fn main() !void {
    // Создаем экземпляр структуры Point
    const my_point = Point{ .x = 3.14, .y = 2.71 };

    // Генерируем случайное имя файла
    var prng = std.rand.DefaultPrng.init(blk: {
        var seed: u64 = undefined;
        try std.posix.clock_gettime(.realtime, &seed);
        break :blk seed;
    });
    const random = prng.random();

    var file_name_buffer: [32]u8 = undefined;
    const file_name = try std.fmt.bufPrint(&file_name_buffer, "point_data_{}.bin", .{random.int(u32)});

    // Открываем файл для записи
    var gpa = std.heap.GeneralPurposeAllocator(.{}){};
    defer _ = gpa.deinit();
    const allocator = gpa.allocator();
    var file = try std.fs.cwd().createFile(file_name, .{});

    // Записываем данные структуры в файл
    try file.writeAll(std.mem.asBytes(&my_point));

    print("Структура Point сохранена в файл: {s}\n", .{file_name});

    // Закрываем файл
    file.close();
}
# 使用Ruby块遍历数组并打印元素

# 定义一个数组
my_array = [1, 2, 3, 4, 5]

# 使用 each 块遍历数组
puts "使用 each 块:"
my_array.each do |element|
  puts element
end

# 使用 map 块遍历数组并转换（这里只是打印，不转换）
puts "\n使用 map 块:"
my_array.map { |element| puts element }

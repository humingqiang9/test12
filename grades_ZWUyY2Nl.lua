-- Lua script to store student grades and calculate average

-- Define a table to store student data
local student_grades = {
    { name = "Alice", score = 95 },
    { name = "Bob", score = 87 },
    { name = "Charlie", score = 92 },
    { name = "Diana", score = 88 },
    { name = "Eve", score = 90 }
}

-- Function to calculate the average score
local function calculate_average(grades_table)
    local total = 0
    local count = 0
    for i, student in ipairs(grades_table) do
        total = total + student.score
        count = count + 1
    end
    if count == 0 then
        return 0
    else
        return total / count
    end
end

-- Calculate and print the average
local average_score = calculate_average(student_grades)
print("Student Grades:")
for i, student in ipairs(student_grades) do
    print("  " .. student.name .. ": " .. student.score)
end
print("Average Score: " .. average_score)

-- Return the table and average for potential external use
return {
    grades = student_grades,
    average = average_score
}
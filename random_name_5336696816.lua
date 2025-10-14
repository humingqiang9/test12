-- Lua script to store student scores and calculate average

-- Define a table to store student data
local students = {
    { name = "Alice", score = 95 },
    { name = "Bob", score = 87 },
    { name = "Charlie", score = 92 },
    { name = "Diana", score = 88 },
    { name = "Eve", score = 90 }
}

-- Calculate the total and average score
local total_score = 0
for i, student in ipairs(students) do
    total_score = total_score + student.score
end

local average_score = total_score / #students

-- Print the results
print("Student Scores:")
for i, student in ipairs(students) do
    print("  " .. student.name .. ": " .. student.score)
end

print("\nTotal Score: " .. total_score)
print("Average Score: " .. average_score)

-- Return the data if needed by another script (optional)
return {
    students = students,
    total = total_score,
    average = average_score
}
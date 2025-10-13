proc printMultiplicationTable() =
  for i in 1..9:
    for j in 1..9:
      stdout.write($i & " * " & $j & " = " & $(i*j) & "\t")
    stdout.write("\n")

printMultiplicationTable()

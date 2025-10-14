Attribute VB_Name = "FormatSheet"
Sub FormatExcelSheet()
    '
    ' FormatExcelSheet Macro
    ' Formats the active sheet with a title, bold headers, and auto-fit columns.
    '

    ' Select the entire used range and apply general text wrap
    Cells.Select
    Selection.WrapText = True
    Selection.VerticalAlignment = xlTop

    ' Format the first row as headers
    Rows("1:1").Select
    With Selection
        .Font.Bold = True
        .Interior.Color = RGB(200, 200, 200) ' Light grey background
        .HorizontalAlignment = xlCenter
    End With

    ' Add a title in cell A1 if it's empty, and format it
    If Range("A1").Value = "" Then
        Range("A1").Value = "Formatted Report"
        Range("A1").Font.Size = 14
        Range("A1").Font.Bold = True
        Range("A1").Interior.Color = RGB(100, 100, 100) ' Darker grey background for title
        Range("A1").HorizontalAlignment = xlLeft
    End If

    ' Auto-fit all columns based on the data
    Cells.EntireColumn.AutoFit

    ' Optional: Freeze the top row
    ActiveWindow.FreezePanes = True

End Sub
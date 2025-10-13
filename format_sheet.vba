Sub FormatSheet()
    '
    ' FormatSheet Macro
    '

    '
    Dim ws As Worksheet
    Set ws = ActiveSheet

    ' Set column widths
    ws.Columns("A:A").ColumnWidth = 15
    ws.Columns("B:B").ColumnWidth = 20
    ws.Columns("C:C").ColumnWidth = 25

    ' Format header row
    With ws.Range("A1:C1")
        .Font.Bold = True
        .Interior.Color = RGB(200, 200, 200) ' Light grey background
        .HorizontalAlignment = xlCenter
    End With

    ' Auto-fit the row height for the header
    ws.Rows("1:1").AutoFit

    ' Format the data range (assuming data is in A2:C100)
    With ws.Range("A2:C100")
        .Borders.LineStyle = xlContinuous
        .VerticalAlignment = xlTop
    End With

    ' Format numbers in column B as currency
    ws.Range("B2:B100").NumberFormat = "$#,##0.00"

    ' Format dates in column C (if any) as short date
    ws.Range("C2:C100").NumberFormat = "m/d/yyyy"

    MsgBox "Formatting Complete!", vbInformation
End Sub
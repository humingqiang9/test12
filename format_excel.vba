Sub FormatExcelSheet()
    '
    ' FormatExcelSheet Macro
    ' This macro applies formatting to the active Excel sheet.
    '

    ' Set the font name and size for the entire sheet
    Cells.Font.Name = "Calibri"
    Cells.Font.Size = 11

    ' Format headers in row 1: Bold, background color
    With Rows("1:1")
        .Font.Bold = True
        .Interior.Color = RGB(217, 225, 242) ' Light blue background
    End With

    ' Auto-fit column widths
    Columns.AutoFit

    ' Apply borders to the used range
    With ActiveSheet.UsedRange.Borders
        .LineStyle = xlContinuous
        .ColorIndex = 0
        .TintAndShade = 0
        .Weight = xlThin
    End With

    ' Format any cell containing "Total" in bold
    Dim cell As Range
    For Each cell In ActiveSheet.UsedRange
        If InStr(1, cell.Value, "Total", vbTextCompare) > 0 Then
            cell.Font.Bold = True
        End If
    Next cell

    MsgBox "Excel sheet formatting completed!", vbInformation, "Format Complete"
End Sub
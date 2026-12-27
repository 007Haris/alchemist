"""Alchemist XLSX house pattern: a small pricing calculator.
Copy to PRODUCT/src/build_xlsx.py, change STYLE, TITLE and the sheet functions, then:
  ~/.claude/skills/alchemist/.venv/bin/python src/build_xlsx.py product-files/NAME.xlsx
  $A xlsx-check product-files/NAME.xlsx --set "Inputs!C5=49" --expect "Dashboard!C5=..."
Rules: inputs in accent_soft cells, formulas only, sheets protected without a password,
validation on every input, number formats everywhere, no Excel-365-only functions."""
import json
import os
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

STYLE = "swiss-practical"
TITLE = "Price It Right: Pricing Calculator"


def skill_home():
    for c in (os.environ.get("ALCHEMIST_HOME"), Path.home() / ".claude/skills/alchemist", Path(__file__).resolve().parents[1]):
        if c and (Path(c) / "design/styles.json").exists():
            return Path(c)
    sys.exit("cannot find design/styles.json; set ALCHEMIST_HOME")


P = json.loads((skill_home() / "design/styles.json").read_text())[STYLE]["palette"]
hexc = lambda k: P[k].lstrip("#").upper()
FONT = "Arial"  # safe everywhere; style fonts are not installed on buyers' machines
thin = Side(style="thin", color=hexc("border"))
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
INPUT = PatternFill("solid", fgColor=hexc("accent_soft"))
HEAD = PatternFill("solid", fgColor=hexc("primary"))
MONEY, PCT, INT = '"$"#,##0.00', "0.0%", "#,##0"


def title(ws, text, sub=None, width=4):
    ws["B2"] = text
    ws["B2"].font = Font(name=FONT, size=18, bold=True, color=hexc("primary"))
    if sub:
        ws["B3"] = sub
        ws["B3"].font = Font(name=FONT, size=10, italic=True, color=hexc("muted"))
    ws.column_dimensions["A"].width = 3
    ws.sheet_view.showGridLines = False


def row(ws, r, label, value, fmt=None, is_input=False, note=None):
    ws.cell(r, 2, label).font = Font(name=FONT, size=11, color=hexc("text"))
    c = ws.cell(r, 3, value)
    c.font = Font(name=FONT, size=11, bold=not is_input, color=hexc("text"))
    c.border = BOX
    c.alignment = Alignment(horizontal="right")
    if fmt:
        c.number_format = fmt
    if is_input:
        c.fill = INPUT
        c.protection = c.protection.copy(locked=False)
    if note:
        ws.cell(r, 4, note).font = Font(name=FONT, size=9, color=hexc("muted"))
    return c


def protect(ws):
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.protection.sheet = True  # no password: buyers can unprotect via Review > Unprotect Sheet
    ws.protection.formatRows = ws.protection.formatColumns = False


def start_here(wb):
    ws = wb.active
    ws.title = "Start here"
    title(ws, TITLE, "Works in Excel 2016+, LibreOffice and Google Sheets (File > Import).")
    steps = ["Go to the Inputs tab. Shaded cells are the only ones you type in.",
             "Enter your price, costs and goal. Sample numbers are filled in so you can see it work.",
             "Read the Dashboard: sales needed, net per sale and the price comparison.",
             "Try a second price in Inputs and compare.",
             "To start clean, clear the shaded cells. Sheets are protected without a password (Review > Unprotect)."]
    ws["B5"] = "How to use"
    ws["B5"].font = Font(name=FONT, size=12, bold=True, color=hexc("accent"))
    for i, s in enumerate(steps, 6):
        c = ws.cell(i, 2, f"{i - 5}.  {s}")
        c.font, c.alignment = Font(name=FONT, size=11), Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["B"].width = 80
    protect(ws)


def inputs(wb):
    ws = wb.create_sheet("Inputs")
    title(ws, "Inputs", "Shaded cells only. Hover a cell to see what it accepts.")
    row(ws, 5, "Price", 27, MONEY, True, "What the buyer pays, in USD")
    row(ws, 6, "Platform fee %", 0.10, PCT, True, "Gumroad direct sales: 10%")
    row(ws, 7, "Fixed fee per sale", 0.50, MONEY, True, "Gumroad: $0.50")
    row(ws, 8, "Monthly income goal", 1000, MONEY, True)
    row(ws, 9, "Product type", "Guide + workbook", None, True, "Pick from the list")
    rules = [(DataValidation(type="decimal", operator="between", formula1="1", formula2="10000",
                             promptTitle="Price", prompt="A price from $1 to $10,000"), "C5"),
             (DataValidation(type="decimal", operator="between", formula1="0", formula2="0.5",
                             promptTitle="Fee", prompt="A percentage from 0% to 50%"), "C6"),
             (DataValidation(type="decimal", operator="between", formula1="0", formula2="100"), "C7"),
             (DataValidation(type="decimal", operator="greaterThan", formula1="0"), "C8"),
             (DataValidation(type="list", formula1="=Lists!$B$2:$B$6"), "C9")]
    for dv, ref in rules:
        dv.error, dv.errorTitle, dv.showErrorMessage, dv.showInputMessage = "That value is outside the allowed range.", "Check this cell", True, True
        ws.add_data_validation(dv)
        dv.add(ref)
    ws.column_dimensions["B"].width = 26
    ws.column_dimensions["C"].width = 18
    ws.column_dimensions["D"].width = 34
    protect(ws)


def dashboard(wb):
    ws = wb.create_sheet("Dashboard")
    title(ws, "Dashboard", "Everything here is calculated. Change numbers on Inputs.")
    row(ws, 5, "Net per sale", "=Inputs!C5*(1-Inputs!C6)-Inputs!C7", MONEY)
    row(ws, 6, "Sales needed for goal", "=IFERROR(ROUNDUP(Inputs!C8/C5,0),0)", INT)
    row(ws, 7, "Sales per day (30-day month)", "=IFERROR(C6/30,0)", "0.0")
    row(ws, 8, "Price floor check", '=IF(Inputs!C5>=19,"OK","Below $19 floor")')
    red = PatternFill("solid", fgColor="F8D7DA")
    ws.conditional_formatting.add("C8", CellIsRule(operator="equal", formula=['"Below $19 floor"'], fill=red))

    ws["B11"] = "Price comparison"
    ws["B11"].font = Font(name=FONT, size=12, bold=True, color=hexc("accent"))
    for j, h in enumerate(["Option", "Price", "Net per sale", "Sales for goal"], 2):
        c = ws.cell(12, j, h)
        c.font, c.fill = Font(name=FONT, size=10, bold=True, color="FFFFFF"), HEAD
    for i, (name, price) in enumerate([("Floor", 19), ("Default", 27), ("Higher", 47)], 13):
        ws.cell(i, 2, name).font = Font(name=FONT)
        ws.cell(i, 3, price).number_format = MONEY
        ws.cell(i, 4, f"=C{i}*(1-Inputs!$C$6)-Inputs!$C$7").number_format = MONEY
        ws.cell(i, 5, f"=IFERROR(ROUNDUP(Inputs!$C$8/D{i},0),0)").number_format = INT
        for j in range(2, 6):
            ws.cell(i, j).border = BOX
    ch = BarChart()
    ch.title, ch.y_axis.title, ch.legend = "Sales needed for goal", "Sales", None
    ch.add_data(Reference(ws, min_col=5, min_row=12, max_row=15), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=2, min_row=13, max_row=15))
    ch.series[0].graphicalProperties.solidFill = hexc("accent")
    ch.height, ch.width = 7, 14
    ws.add_chart(ch, "G4")
    for col, w in zip("BCDE", (28, 16, 16, 16)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A5"
    ws.print_area = "A1:O20"
    ws.page_setup.orientation = "landscape"
    protect(ws)


def lists(wb):
    ws = wb.create_sheet("Lists")
    ws["B1"] = "Product types"
    for i, v in enumerate(["Guide + workbook", "Planner", "Template pack", "Calculator", "Course deck"], 2):
        ws.cell(i, 2, v)
    ws.sheet_state = "hidden"


def main(out):
    wb = Workbook()
    start_here(wb)
    inputs(wb)
    dashboard(wb)
    lists(wb)
    wb.active = 0
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "product-files/calculator.xlsx")

#!/usr/bin/env python3
"""
DACH Spielwiesen-Atlas Generator
Generates the complete YAOS-Enterprise-Map.xlsx with all 6 tabs.
"""

import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# ============================================================
# STYLING
# ============================================================
HEADER_FONT = Font(name='Calibri', bold=True, color='FFFFFF', size=11)
HEADER_FILL = PatternFill(start_color='1F4E79', end_color='1F4E79', fill_type='solid')
HEADER_FILL_2 = PatternFill(start_color='2E75B6', end_color='2E75B6', fill_type='solid')
HEADER_FILL_3 = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
HEADER_ALIGNMENT = Alignment(horizontal='center', vertical='center', wrap_text=True)
CELL_ALIGNMENT = Alignment(vertical='top', wrap_text=True)
THIN_BORDER = Border(
    left=Side(style='thin', color='D9D9D9'),
    right=Side(style='thin', color='D9D9D9'),
    top=Side(style='thin', color='D9D9D9'),
    bottom=Side(style='thin', color='D9D9D9')
)

# Pain level color coding
PAIN_FILLS = {
    1: PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid'),  # green
    2: PatternFill(start_color='D9EAD3', end_color='D9EAD3', fill_type='solid'),  # light green
    3: PatternFill(start_color='FFF2CC', end_color='FFF2CC', fill_type='solid'),  # yellow
    4: PatternFill(start_color='F4CCCC', end_color='F4CCCC', fill_type='solid'),  # light red
    5: PatternFill(start_color='E06666', end_color='E06666', fill_type='solid'),  # red
}

KI_FILLS = {
    'keiner': PatternFill(start_color='D9D9D9', end_color='D9D9D9', fill_type='solid'),
    'Assist': PatternFill(start_color='D9EAD3', end_color='D9EAD3', fill_type='solid'),
    'Co-Pilot': PatternFill(start_color='CFE2F3', end_color='CFE2F3', fill_type='solid'),
    'Autopilot': PatternFill(start_color='D5A6BD', end_color='D5A6BD', fill_type='solid'),
}


def style_header(ws, headers, fill=None):
    """Apply header styling to the first row."""
    if fill is None:
        fill = HEADER_FILL
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.font = HEADER_FONT
        cell.fill = fill
        cell.alignment = HEADER_ALIGNMENT
        cell.border = THIN_BORDER


def auto_width(ws, min_width=12, max_width=45):
    """Auto-adjust column widths."""
    for col in ws.columns:
        col_letter = get_column_letter(col[0].column)
        max_len = max((len(str(cell.value or '')) for cell in col), default=0)
        ws.column_dimensions[col_letter].width = min(max(max_len + 2, min_width), max_width)


def apply_cell_style(ws, start_row=2):
    """Apply basic cell styling."""
    for row in ws.iter_rows(min_row=start_row):
        for cell in row:
            cell.alignment = CELL_ALIGNMENT
            cell.border = THIN_BORDER


# ============================================================
# TAB 1: SPIELWIESEN
# ============================================================
def build_spielwiesen_tab(wb, data):
    ws = wb.create_sheet("1_Spielwiesen")
    headers = [
        "Branche", "Unternehmenstyp", "Spielwiese", "FTE-Range",
        "Anzahl DACH (geschätzt)", "Entscheider = GF?",
        "Digitalisierungsgrad (1-5)", "Top Pain Points", "Datenquelle"
    ]
    style_header(ws, headers)
    for row_idx, row in enumerate(data, 2):
        for col_idx, val in enumerate(row, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
    apply_cell_style(ws)
    auto_width(ws)
    ws.auto_filter.ref = ws.dimensions
    ws.freeze_panes = 'A2'
    return ws


# ============================================================
# TAB 2: ROLLEN
# ============================================================
def build_rollen_tab(wb, data):
    ws = wb.create_sheet("2_Rollen")
    headers = [
        "Branche", "Spielwiese", "Rolle", "Kernauftrag", "FTE-Anteil",
        "Datenquelle"
    ]
    style_header(ws, headers, HEADER_FILL_2)
    for row_idx, row in enumerate(data, 2):
        for col_idx, val in enumerate(row, 1):
            ws.cell(row=row_idx, column=col_idx, value=val)
    apply_cell_style(ws)
    auto_width(ws)
    ws.auto_filter.ref = ws.dimensions
    ws.freeze_panes = 'A2'
    return ws


# ============================================================
# TAB 3: TÄTIGKEITEN
# ============================================================
def build_taetigkeiten_tab(wb, data):
    ws = wb.create_sheet("3_Tätigkeiten")
    headers = [
        "Branche", "Spielwiese", "Rolle", "Tätigkeitsfeld",
        "Tätigkeit", "Datenquelle"
    ]
    style_header(ws, headers, HEADER_FILL_3)
    for row_idx, row in enumerate(data, 2):
        for col_idx, val in enumerate(row, 1):
            ws.cell(row=row_idx, column=col_idx, value=val)
    apply_cell_style(ws)
    auto_width(ws)
    ws.auto_filter.ref = ws.dimensions
    ws.freeze_panes = 'A2'
    return ws


# ============================================================
# TAB 4: AUFGABEN
# ============================================================
def build_aufgaben_tab(wb, data):
    ws = wb.create_sheet("4_Aufgaben")
    headers = [
        "Branche", "Spielwiese", "Rolle", "Tätigkeitsfeld",
        "Tätigkeit", "Aufgabe", "Unteraufgabe",
        "KI-Hebel", "Zeitaufwand (Std/Wo)", "Pain Level (1-5)",
        "Blueprint-Potenzial", "Datenquelle"
    ]
    style_header(ws, headers)
    for row_idx, row in enumerate(data, 2):
        for col_idx, val in enumerate(row, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            # Color code KI-Hebel
            if col_idx == 8 and val in KI_FILLS:
                cell.fill = KI_FILLS[val]
            # Color code Pain Level
            if col_idx == 10 and isinstance(val, (int, float)) and val in PAIN_FILLS:
                cell.fill = PAIN_FILLS[int(val)]
    apply_cell_style(ws)
    auto_width(ws)
    ws.auto_filter.ref = ws.dimensions
    ws.freeze_panes = 'A2'
    return ws


# ============================================================
# TAB 5: GTM SCORING
# ============================================================
def build_gtm_tab(wb, data):
    ws = wb.create_sheet("5_GTM_Scoring")
    headers = [
        "Rang", "Branche", "Spielwiese", "Anzahl DACH",
        "Entscheider=Käufer", "Autopilot-Aufgaben (%)",
        "Kum. Pain Score", "Digi-Grad (niedrig=besser)",
        "Sales Cycle Speed", "Verbandszugang",
        "Referenzierbarkeit", "Gesamt-Score", "Entry-Blueprint",
        "Sales-Kanal"
    ]
    style_header(ws, headers)
    for row_idx, row in enumerate(data, 2):
        for col_idx, val in enumerate(row, 1):
            ws.cell(row=row_idx, column=col_idx, value=val)
    apply_cell_style(ws)
    auto_width(ws)
    ws.auto_filter.ref = ws.dimensions
    ws.freeze_panes = 'A2'
    return ws


# ============================================================
# TAB 6: BLUEPRINT-KANDIDATEN
# ============================================================
def build_blueprint_tab(wb, data):
    ws = wb.create_sheet("6_Blueprint_Kandidaten")
    headers = [
        "Branche", "Spielwiese", "Rolle", "Tätigkeit",
        "Blueprint-Name", "KI-Hebel", "Priority (1-5)",
        "Geschätzter ROI (Std/Wo saved)", "Komplexität",
        "Quick Win?"
    ]
    style_header(ws, headers, HEADER_FILL_2)
    for row_idx, row in enumerate(data, 2):
        for col_idx, val in enumerate(row, 1):
            ws.cell(row=row_idx, column=col_idx, value=val)
    apply_cell_style(ws)
    auto_width(ws)
    ws.auto_filter.ref = ws.dimensions
    ws.freeze_panes = 'A2'
    return ws


# ============================================================
# MAIN GENERATOR
# ============================================================
def generate_excel(spielwiesen, rollen, taetigkeiten, aufgaben, gtm, blueprints, filename="YAOS-Enterprise-Map.xlsx"):
    wb = Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    build_spielwiesen_tab(wb, spielwiesen)
    build_rollen_tab(wb, rollen)
    build_taetigkeiten_tab(wb, taetigkeiten)
    build_aufgaben_tab(wb, aufgaben)
    build_gtm_tab(wb, gtm)
    build_blueprint_tab(wb, blueprints)

    wb.save(filename)
    print(f"✅ Generated {filename}")
    print(f"   Tab 1 Spielwiesen: {len(spielwiesen)} rows")
    print(f"   Tab 2 Rollen: {len(rollen)} rows")
    print(f"   Tab 3 Tätigkeiten: {len(taetigkeiten)} rows")
    print(f"   Tab 4 Aufgaben: {len(aufgaben)} rows")
    print(f"   Tab 5 GTM Scoring: {len(gtm)} rows")
    print(f"   Tab 6 Blueprints: {len(blueprints)} rows")
    return wb


if __name__ == "__main__":
    # This will be called with the actual data from the research phases
    from atlas_data import SPIELWIESEN, ROLLEN, TAETIGKEITEN, AUFGABEN, GTM_SCORING, BLUEPRINTS
    generate_excel(SPIELWIESEN, ROLLEN, TAETIGKEITEN, AUFGABEN, GTM_SCORING, BLUEPRINTS,
                   "/home/user/business-process-atlas/YAOS-Enterprise-Map.xlsx")

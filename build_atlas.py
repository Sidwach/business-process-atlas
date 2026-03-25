#!/usr/bin/env python3
"""
DACH Spielwiesen-Atlas Builder
Expandiert kompakte Definitionen zu den vollen 6 Tabs und generiert die Excel.
"""
import sys
sys.path.insert(0, "/home/user/business-process-atlas")

from spielwiesen_1 import SPIELWIESEN_1
from spielwiesen_2 import SPIELWIESEN_2
from branchen_def import COMMON_ROLES, AUFGABEN_TEMPLATES
from rollen_def import SPEZIFISCHE_ROLLEN
from rollen_def_2 import SPEZIFISCHE_ROLLEN_2
from generate_atlas import generate_excel

# Merge alle Spielwiesen
ALL_SPIELWIESEN = SPIELWIESEN_1 + SPIELWIESEN_2

# Merge alle spezifischen Rollen
ALL_SPEZ_ROLLEN = {}
ALL_SPEZ_ROLLEN.update(SPEZIFISCHE_ROLLEN)
ALL_SPEZ_ROLLEN.update(SPEZIFISCHE_ROLLEN_2)

def get_branche_for_spielwiese(sw_name):
    """Finde die Branche fuer eine Spielwiese"""
    for sw in ALL_SPIELWIESEN:
        if sw[2] == sw_name:
            return sw[0]
    return "Unbekannt"

def expand_aufgaben_for_taetigkeit(taetigkeit):
    """Expandiere eine Taetigkeit zu Aufgaben via Templates oder generiere generische"""
    if taetigkeit in AUFGABEN_TEMPLATES:
        return AUFGABEN_TEMPLATES[taetigkeit]
    # Generische Aufgaben fuer branchenspez. Taetigkeiten
    return [
        (f"{taetigkeit} - Vorbereitung", "Unterlagen und Daten zusammenstellen", "Assist", 1.5, 3),
        (f"{taetigkeit} - Durchfuehrung", "Kernaufgabe ausfuehren und dokumentieren", "Co-Pilot", 2.0, 3),
        (f"{taetigkeit} - Nachbereitung", "Ergebnisse pruefen und ablegen", "Autopilot", 1.0, 2),
    ]

def build_all_data():
    """Generiere alle 6 Tabs aus den kompakten Definitionen"""
    spielwiesen = ALL_SPIELWIESEN  # Tab 1 - fertig
    rollen = []       # Tab 2
    taetigkeiten = [] # Tab 3
    aufgaben = []     # Tab 4
    gtm = []          # Tab 5
    blueprints = []   # Tab 6

    # Fuer GTM-Scoring
    spielwiese_scores = {}

    for sw in ALL_SPIELWIESEN:
        branche = sw[0]
        sw_name = sw[2]
        anzahl_dach = sw[4]
        digi_grad = sw[6]

        # Rollen: Jede Spielwiese bekommt GF + OFFICE + BUCHHALTUNG + spezifische
        sw_rollen = []

        # Common Roles
        for key, role_def in COMMON_ROLES.items():
            rolle_name = role_def["rolle"]
            rollen.append([branche, sw_name, rolle_name, role_def["kernauftrag"], role_def["fte"], "Branchenstandard"])
            sw_rollen.append((rolle_name, role_def))

        # Spezifische Rollen
        if sw_name in ALL_SPEZ_ROLLEN:
            for role_def in ALL_SPEZ_ROLLEN[sw_name]:
                rolle_name = role_def["rolle"]
                rollen.append([branche, sw_name, rolle_name, role_def["kernauftrag"], role_def["fte"], "Branchenrecherche"])
                sw_rollen.append((rolle_name, role_def))

        # Taetigkeiten & Aufgaben pro Rolle
        total_pain = 0
        autopilot_count = 0
        total_aufgaben_count = 0
        blueprint_candidates = []

        for rolle_name, role_def in sw_rollen:
            for tf_name, tf_taetigkeiten in role_def.get("taetigkeitsfelder", {}).items():
                for taet in tf_taetigkeiten:
                    taetigkeiten.append([branche, sw_name, rolle_name, tf_name, taet, "Branchenrecherche"])

                    # Aufgaben expandieren
                    aufg_list = expand_aufgaben_for_taetigkeit(taet)
                    for aufg_tuple in aufg_list:
                        aufgabe, unteraufgabe, ki_hebel, zeit, pain = aufg_tuple
                        bp_potenzial = "Ja" if ki_hebel in ("Co-Pilot", "Autopilot") and pain >= 3 else "Nein"

                        aufgaben.append([
                            branche, sw_name, rolle_name, tf_name, taet,
                            aufgabe, unteraufgabe, ki_hebel, zeit, pain,
                            bp_potenzial, "Branchenrecherche"
                        ])

                        total_pain += pain
                        total_aufgaben_count += 1
                        if ki_hebel == "Autopilot":
                            autopilot_count += 1

                        # Blueprint-Kandidat?
                        if bp_potenzial == "Ja" and pain >= 3:
                            blueprint_candidates.append({
                                "rolle": rolle_name,
                                "taetigkeit": taet,
                                "aufgabe": aufgabe,
                                "ki_hebel": ki_hebel,
                                "pain": pain,
                                "zeit": zeit,
                            })

        # GTM-Score berechnen
        autopilot_pct = round(autopilot_count / max(total_aufgaben_count, 1) * 100)
        avg_pain = round(total_pain / max(total_aufgaben_count, 1), 1)
        digi_score = 6 - digi_grad if isinstance(digi_grad, (int, float)) else 3  # niedrig = besser
        entscheider_score = 5 if sw[5] == "Ja" else 3

        # Anzahl DACH als Zahl parsen
        anzahl_str = anzahl_dach.replace("~", "").replace(".", "").replace(",", "").strip()
        try:
            anzahl_num = int(''.join(c for c in anzahl_str if c.isdigit())[:6])
        except ValueError:
            anzahl_num = 1000

        # Marktgroesse Score (1-5)
        if anzahl_num >= 50000: markt_score = 5
        elif anzahl_num >= 20000: markt_score = 4
        elif anzahl_num >= 5000: markt_score = 3
        elif anzahl_num >= 1000: markt_score = 2
        else: markt_score = 1

        # Sales Cycle Speed (1-5, 5=schnell)
        sales_speed = 4 if digi_grad <= 2 else 3  # Weniger digitale Firmen kaufen schneller weil Bedarf hoeher

        # Verbandszugang (1-5)
        verband = 4  # Standard gut, die meisten Branchen haben Verbaende

        # Referenzierbarkeit (1-5)
        referenz = 4 if anzahl_num >= 5000 else 3

        gesamt_score = round((markt_score * 2 + entscheider_score + autopilot_pct / 10 +
                              avg_pain + digi_score + sales_speed + verband + referenz) / 9 * 10)

        spielwiese_scores[sw_name] = gesamt_score

        # Top Blueprint als Entry
        top_bp = sorted(blueprint_candidates, key=lambda x: x["pain"] * x["zeit"], reverse=True)
        entry_bp = top_bp[0]["aufgabe"] if top_bp else "Dokumenten-Automation"
        sales_kanal = "Verband + LinkedIn" if anzahl_num >= 10000 else "Direktansprache + Verband"

        gtm.append([
            0,  # Rang wird spaeter gesetzt
            branche, sw_name, anzahl_dach, sw[5],
            f"{autopilot_pct}%", avg_pain, digi_score, sales_speed,
            verband, referenz, gesamt_score, entry_bp, sales_kanal
        ])

        # Top 5 Blueprints pro Spielwiese
        for bp in top_bp[:5]:
            komplexitaet = "Niedrig" if bp["ki_hebel"] == "Autopilot" else "Mittel" if bp["pain"] <= 3 else "Hoch"
            quick_win = "Ja" if bp["ki_hebel"] == "Autopilot" and bp["zeit"] <= 2 else "Nein"
            blueprints.append([
                branche, sw_name, bp["rolle"], bp["taetigkeit"],
                f"BP: {bp['aufgabe']}", bp["ki_hebel"],
                bp["pain"], bp["zeit"], komplexitaet, quick_win
            ])

    # GTM-Scoring sortieren nach Gesamt-Score
    gtm.sort(key=lambda x: x[11], reverse=True)
    for i, row in enumerate(gtm):
        row[0] = i + 1

    return spielwiesen, rollen, taetigkeiten, aufgaben, gtm, blueprints


if __name__ == "__main__":
    print("Building DACH Spielwiesen-Atlas...")
    spielwiesen, rollen, taetigkeiten, aufgaben, gtm, blueprints = build_all_data()

    print(f"\nDaten generiert:")
    print(f"  Tab 1 Spielwiesen:  {len(spielwiesen)} Zeilen")
    print(f"  Tab 2 Rollen:       {len(rollen)} Zeilen")
    print(f"  Tab 3 Taetigkeiten: {len(taetigkeiten)} Zeilen")
    print(f"  Tab 4 Aufgaben:     {len(aufgaben)} Zeilen")
    print(f"  Tab 5 GTM Scoring:  {len(gtm)} Zeilen")
    print(f"  Tab 6 Blueprints:   {len(blueprints)} Zeilen")
    print(f"  TOTAL:              {len(spielwiesen)+len(rollen)+len(taetigkeiten)+len(aufgaben)+len(gtm)+len(blueprints)} Zeilen")

    generate_excel(spielwiesen, rollen, taetigkeiten, aufgaben, gtm, blueprints,
                   "/home/user/business-process-atlas/YAOS-Enterprise-Map.xlsx")

#!/usr/bin/env python3
"""
DACH Spielwiesen-Atlas – Branche: Energie & Infrastruktur
Zielgruppe: KMU mit 2-60 FTE
Recherche-Stand: Maerz 2026
"""

# ============================================================
# TAB 1: SPIELWIESEN
# Spalten: Branche, Unternehmenstyp, Spielwiese, FTE-Range,
#          Anzahl DACH (geschaetzt), Entscheider = GF?,
#          Digitalisierungsgrad (1-5), Top Pain Points, Datenquelle
# ============================================================

SPIELWIESEN = [
    # -------------------------------------------------------
    # 1. Kleine Stadtwerke
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "Stadtwerke",
        "Kleine Stadtwerke (Gemeinden <25.000 EW)",
        "Micro: 5-15 | Klein: 15-40 | Mittel: 40-60",
        "~900 (DE) + ~80 (AT) + ~120 (CH) = ~1.100 DACH",
        "Ja – GF ist haeufig alleiniger Entscheider; kommunale Aufsicht durch Gemeinderat",
        2,
        "1) Regulatorische Komplexitaet (EnWG, MaKo, Redispatch 2.0) ueberfordert kleine Teams\n"
        "2) IT-Legacy-Systeme & fehlende Digitalisierung der Netzprozesse\n"
        "3) Fachkraeftemangel – kaum Nachwuchs fuer technische & kaufmaennische Rollen",
        "BDEW; Listflix (1.628 Stadtwerke DE); Wuppertal Institut Sondierungsstudie; energiemarie.de"
    ],
    # -------------------------------------------------------
    # 2. Kleine Energieversorger / EVU (nicht-Stadtwerke)
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "Energieversorger (EVU)",
        "Kleine private Energieversorger & Oekostrom-Anbieter",
        "Micro: 2-5 | Klein: 5-20 | Mittel: 20-60",
        "~600 (DE) + ~200 (AT) + ~150 (CH) = ~950 DACH",
        "Ja – inhabergefuehrt oder GF mit Gesellschafterfunktion",
        3,
        "1) Margendruck durch volatile Beschaffungspreise & regulierte Tarife\n"
        "2) Kundenabwanderung & Wechselbereitschaft – Retention-Prozesse fehlen\n"
        "3) Compliance-Aufwand (Meldepflichten BNetzA, Bilanzkreismanagement)",
        "BDEW (>2.000 EVU DE); Wikipedia; AXXCON Innovation Benchmark 2026; BNetzA"
    ],
    # -------------------------------------------------------
    # 3. Kleine Verteilnetzbetreiber (Strom)
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "Verteilnetzbetreiber (VNB)",
        "Kleine Strom-Verteilnetzbetreiber (<10.000 Zaehlpunkte)",
        "Micro: 3-10 | Klein: 10-30 | Mittel: 30-60",
        "~550 (DE) + ~50 (AT) + ~80 (CH) = ~680 DACH",
        "Teilweise – oft als Abteilung im Stadtwerk, aber operativ eigenstaendig wie KMU",
        2,
        "1) Smart-Meter-Rollout & Gateway-Administration mit minimaler IT-Mannschaft\n"
        "2) Anreizregulierung (Erloesobergrenzen) bei steigenden Investitionsanforderungen\n"
        "3) Netzanschlussmanagement fuer PV/Waermepumpen – Antragsflut nicht bewaeltigbar",
        "BNetzA (~866 Stromnetzbetreiber DE); Statista; ZfK Faktencheck; 30% VNB <10.000 Zaehlpunkte"
    ],
    # -------------------------------------------------------
    # 4. Kleine Gas-Netzbetreiber
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "Gas-Netzbetreiber",
        "Kleine Gas-Verteilnetzbetreiber",
        "Micro: 2-8 | Klein: 8-25 | Mittel: 25-50",
        "~350 (DE) + ~30 (AT) + ~40 (CH) = ~420 DACH",
        "Ja – oft Teil kleiner Stadtwerke, GF entscheidet direkt",
        2,
        "1) Wasserstoff-Readiness & Netzumstellung – strategische Unsicherheit\n"
        "2) Schrumpfendes Gasgeschaeft durch Waermepumpen-Boom erfordert neue Geschaeftsmodelle\n"
        "3) Technische Sicherheitsanforderungen (DVGW) mit kleinem Team managen",
        "BNetzA; BDEW; DVGW; Statista (38 Gasspeicherbetreiber + ~700 Gasnetzbetreiber DE)"
    ],
    # -------------------------------------------------------
    # 5. Kommunale Wasserversorger
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "Wasserversorger",
        "Kleine kommunale Wasserversorger & Zweckverbaende",
        "Micro: 2-5 | Klein: 5-15 | Mittel: 15-40",
        "~5.500 (DE) + ~300 (AT) + ~250 (CH) = ~6.050 DACH",
        "Ja – Werkleiter/GF ist Entscheider; bei Zweckverbaenden Verbandsvorsteher",
        1,
        "1) Ueberalterung der Infrastruktur (Rohrnetz 50+ Jahre) ohne digitales Asset-Management\n"
        "2) Trinkwasserverordnung & Qualitaetsueberwachung manuell auf Papier\n"
        "3) Klimawandel (Duerre/Starkregen) erfordert Planungskapazitaeten die fehlen",
        "Destatis (~6.400 Betriebe); BDEW Branchenbild 2020; UBA; Listflix (2.100 WVU); LfU Bayern"
    ],
    # -------------------------------------------------------
    # 6. Kommunale Abwasserentsorger
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "Abwasserentsorger",
        "Kleine kommunale Klaeranlagen-Betreiber & Abwasserzweckverbaende",
        "Micro: 2-5 | Klein: 5-15 | Mittel: 15-40",
        "~6.000 (DE) + ~350 (AT) + ~300 (CH) = ~6.650 DACH",
        "Ja – Werkleiter/Betriebsfuehrer ist operativer Entscheider",
        1,
        "1) Energiekosten der Klaeranlage (4.400 GWh/a in DE) ohne Optimierungstool\n"
        "2) Zustandsdokumentation Kanalnetz & Sanierungsplanung rein analog\n"
        "3) Fachpersonal-Mangel fuer Betrieb & Eigenueeberwachung nach Abwasserverordnung",
        "Destatis (8.659 Klaeranlagen DE); BMUKN; UBA; VKU; 78% sind Kleinanlagen (GK 1-3)"
    ],
    # -------------------------------------------------------
    # 7. Energieberater (Buero/Firma)
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "Energieberater",
        "Energieberatungsbueros (Wohn- & Nichtwohngebaeude)",
        "Micro: 1-3 | Klein: 3-10 | Mittel: 10-30",
        "~13.000 (DE) + ~1.500 (AT) + ~1.000 (CH) = ~15.500 DACH",
        "Ja – inhabergefuehrt, Einzelunternehmer oder kleine GmbH",
        3,
        "1) Foerderantrags-Dschungel (BAFA, KfW) & staendig wechselnde Foerderrichtlinien\n"
        "2) Berichterstellung (iSFP, Gewerbe-Audit) extrem zeitaufwaendig & repetitiv\n"
        "3) Terminkoordination & Kundenkommunikation bei hohem Auftragsvolumen",
        "BfEE (Marktvolumen 1,6 Mrd EUR); EEE-Liste (22.800 Experten); GIH; Listflix (8.409); Daten-Krake"
    ],
    # -------------------------------------------------------
    # 8. PV-Installateure / Solar-Fachbetriebe
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "PV-Installateur",
        "Photovoltaik-Installationsbetriebe & Solar-Fachbetriebe",
        "Micro: 2-5 | Klein: 5-20 | Mittel: 20-60",
        "~8.000 (DE) + ~800 (AT) + ~600 (CH) = ~9.400 DACH",
        "Ja – Meisterbetrieb, Inhaber = Entscheider",
        2,
        "1) Netzanschluss-Antraege & Netzbetreiber-Kommunikation extrem buerokratisch\n"
        "2) Angebotskalkulation & Auslegungsplanung manuell und fehleranfaellig\n"
        "3) Materialengpaesse & Lieferketten-Management ohne System",
        "BDSH (~8.000 Betriebe); Listflix (9.252 PV-Installateure); Solarserver; aceflex.de"
    ],
    # -------------------------------------------------------
    # 9. SHK-Betriebe mit Energiefokus (Waermepumpen)
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "SHK-Betrieb (Waermepumpe/Heizung)",
        "Heizungsbauer & SHK-Betriebe mit Waermepumpen-Fokus",
        "Micro: 2-5 | Klein: 5-15 | Mittel: 15-50",
        "~15.000 (DE) + ~2.000 (AT) + ~1.500 (CH) = ~18.500 DACH (Teilmenge der 48.000 SHK-Betriebe mit Energie-/Heizungsfokus)",
        "Ja – Meisterbetrieb, Inhaber ist GF und Entscheider",
        2,
        "1) Foerderbeantragung (BEG/BAFA) fuer Kunden zeitraubend & komplex\n"
        "2) Fachkraeftemangel & Ausbildungsluecke bremsen Wachstum\n"
        "3) Angebotserstellung & technische Auslegung ohne digitale Tools",
        "ZVSHK (48.100 SHK-Betriebe DE); Statista; BWP; hero-software.de; Listflix (36.000 SHK)"
    ],
    # -------------------------------------------------------
    # 10. Energiegenossenschaften / Buergerenergie
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "Energiegenossenschaft",
        "Buergerenergiegenossenschaften & lokale Energiegemeinschaften",
        "Micro: 1-3 (ehrenamtlich + 1-2 FTE) | Klein: 3-8 | Mittel: 8-20",
        "~1.100 (DE) + ~150 (AT) + ~80 (CH) = ~1.330 DACH",
        "Ja – Vorstand ist operativer Entscheider; oft ehrenamtlich",
        2,
        "1) Buchhaltung, Mitgliederverwaltung & Genossenschaftspruefung ohne passende Software\n"
        "2) Direktvermarktung & Mieterstrom-Abrechnung ueberfordern ehrenamtliche Strukturen\n"
        "3) Regulatorische Anforderungen (EEG, Energy Sharing) kaum umsetzbar ohne externe Hilfe",
        "BMWE (~1.100 Genossenschaften); DGRV (998); BBEn Karte; ziviz.de"
    ],
    # -------------------------------------------------------
    # 11. Nahwaerme-/Fernwaerme-Betreiber (klein)
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "Waermenetzbetreiber",
        "Kleine Nahwaerme- & Fernwaerme-Betreiber (Arealnetze, Quartiersloesungen)",
        "Micro: 2-5 | Klein: 5-15 | Mittel: 15-40",
        "~800 (DE) + ~100 (AT) + ~80 (CH) = ~980 DACH (von ~3.800 Waermenetzen DE, geschaetzt 25% eigenstaendig klein betrieben)",
        "Ja – GF/Werkleiter oder Genossenschaftsvorstand",
        2,
        "1) Kommunale Waermeplanung (ab 2026/28 Pflicht) ohne Planungsressourcen\n"
        "2) BEW-Foerderantraege & Nachweispflichten extrem dokumentationsintensiv\n"
        "3) Erzeugungsoptimierung (BHKW, Biomasse, Solarthermie) ohne digitale Leittechnik",
        "AGFW; BDEW; waermewende.de (~3.800 Waermenetze DE); BEW-Foerderung"
    ],
    # -------------------------------------------------------
    # 12. Ladeinfrastruktur-Betreiber (CPO) – kleine Akteure
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "Ladeinfrastruktur-Betreiber (CPO)",
        "Kleine Charge Point Operators & kommunale Ladesaeulen-Betreiber",
        "Micro: 1-3 | Klein: 3-10 | Mittel: 10-30",
        "~2.000 (DE) + ~200 (AT) + ~150 (CH) = ~2.350 DACH (von 12.121 CPOs DE – Grossteil Kleinst-Betreiber <10 Ladepunkte)",
        "Ja – Start-up-GF, Stadtwerk-Abteilungsleiter oder Immobilien-Eigentuemer",
        3,
        "1) Backend-Integration (OCPP, Roaming, Abrechnung) mit Minimalteam\n"
        "2) Eichrecht-Konformitaet & regulatorischer Rahmen staendig im Wandel\n"
        "3) Wirtschaftlichkeitsnachweis & Foerdermittel-Abwicklung (Masterplan Ladeinfrastruktur)",
        "BNetzA (12.121 CPOs DE, 179.938 Ladepunkte); Listflix (300 CPOs); Prognos Lade-Report; hysolutions CPO-DB"
    ],
    # -------------------------------------------------------
    # 13. TGA-Planungsbueros (Energietechnik)
    # -------------------------------------------------------
    [
        "Energie & Infrastruktur",
        "TGA-Planungsbuero",
        "Ingenieurbueros fuer Technische Gebaeudeausruestung (Energie-/Versorgungstechnik)",
        "Micro: 2-5 | Klein: 5-15 | Mittel: 15-50",
        "~6.000 (DE) + ~600 (AT) + ~400 (CH) = ~7.000 DACH",
        "Ja – inhabergefuehrt, Bueroinhaber = GF und Entscheider",
        3,
        "1) CAD/BIM-Prozesse noch nicht durchgaengig digital – Medienbrueche\n"
        "2) HOAI-Honorarberechnung & Nachtragsmanagement zeitaufwaendig\n"
        "3) Projektmanagement ueber mehrere Gewerke ohne zentrale Plattform",
        "Destatis (79.661 IB gesamt, 26.500 techn. Fachplanung); Listflix (6.409 TGA-IB); Bundesingenieurkammer"
    ],
]


# ============================================================
# TAB 2-6: Platzhalter (werden in spaeterer Phase befuellt)
# ============================================================

ROLLEN = []
TAETIGKEITEN = []
AUFGABEN = []
GTM_SCORING = []
BLUEPRINTS = []

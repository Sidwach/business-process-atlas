#!/usr/bin/env python3
"""
DACH Spielwiesen-Atlas – Branche: Gesundheit
Zielgruppe: KMU mit 2-60 FTE, inhabergefuehrt, GF = Entscheider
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
    # 1. Hausarztpraxen / Allgemeinmedizin-Praxen
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Hausarztpraxis",
        "Hausarzt- & Allgemeinmedizin-Praxen (Einzel- & Gemeinschaftspraxen)",
        "Micro: 2-5 | Klein: 5-15 | Mittel: 15-40",
        "~55.800 (DE) + ~7.500 (AT) + ~6.500 (CH) = ~69.800 DACH",
        "Ja – Praxisinhaber ist GF und alleiniger Entscheider; bei BAG gemeinsam",
        2,
        "1) Fachkraeftemangel MFA – Praxen finden kein Empfangs- & Assistenzpersonal\n"
        "2) Buerokratielast (Abrechnung KV/EBM, Dokumentation, QM) frisst Arztzeit\n"
        "3) Nachfolgeproblematik – 5.000 unbesetzte Hausarztsitze in DE, Ueberalterung der Praxisinhaber",
        "KBV Arztzahlstatistik 2025 (55.778 Hausaerzte DE); OeAeK Daten & Fakten; FMH Aerztestatistik 2024 (42.602 Aerzte CH gesamt)"
    ],
    # -------------------------------------------------------
    # 2. Facharztpraxen (somatisch)
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Facharztpraxis",
        "Niedergelassene Facharztpraxen (Internisten, Orthopaeden, Dermatologen, HNO, Gynaekologie etc.)",
        "Micro: 3-8 | Klein: 8-20 | Mittel: 20-60",
        "~68.000 (DE) + ~8.000 (AT) + ~5.500 (CH) = ~81.500 DACH",
        "Ja – Praxisinhaber = GF; bei BAG Gesellschafterversammlung, aber Inhaber entscheiden operativ",
        3,
        "1) Komplexe Abrechnungssysteme (EBM, GOAe, IGeL) mit hohem Fehlerrisiko & Regressgefahr\n"
        "2) Wartezeiten-Management & Patientenkommunikation analog (Telefon-Dauerbelegung)\n"
        "3) Digitalisierung der Patientenakte (ePA, TI-Anbindung) stockt – Technikprobleme & Ausfaelle",
        "KBV 2025 (191.875 Vertragsaerzte gesamt, 123.752 in eigener Praxis); KBV Praxen & Aerzte nach Praxisform; Statista"
    ],
    # -------------------------------------------------------
    # 3. Zahnarztpraxen
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Zahnarztpraxis",
        "Zahnarztpraxen (Einzel-, Gemeinschafts- & Ueberoerichtliche BAG)",
        "Micro: 3-8 | Klein: 8-20 | Mittel: 20-60",
        "~36.300 (DE) + ~5.000 (AT) + ~3.800 (CH) = ~45.100 DACH",
        "Ja – Praxisinhaber ist Entscheider; 82,9% sind Einzelpraxen (BZaeK)",
        3,
        "1) Heil- und Kostenplaene (HKP) erstellen & Genehmigungsverfahren mit Kassen extrem zeitaufwaendig\n"
        "2) Konkurrenz durch Z-MVZ-Ketten (Acura, Dental21) – Konsolidierungsdruck auf inhabergefuehrte Praxen\n"
        "3) Materialbeschaffung & Laborkostenoptimierung ohne digitales Einkaufssystem",
        "gesundheitsmarkt.de (36.320 Zahnarztpraxen DE); BZaeK Nachgezaehlt; KZBV GB 2024/2025; Statista (43.663 niedergelassene Zahnaerzte)"
    ],
    # -------------------------------------------------------
    # 4. Psychotherapie-Praxen
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Psychotherapie-Praxis",
        "Niedergelassene Psychotherapie-Praxen (PP, KJP, aerztliche PT)",
        "Micro: 1-3 | Klein: 3-8 | Mittel: 8-20",
        "~20.500 (DE) + ~3.000 (AT) + ~2.500 (CH) = ~26.000 DACH",
        "Ja – Einzelpraxis-Inhaber = alleiniger Entscheider",
        2,
        "1) Wartelisten-Management – Patienten warten Monate auf Therapieplatz, kein digitales Anmeldesystem\n"
        "2) Antragstellung & Gutachterverfahren (PT-Richtlinie) buerokratisch & papierlastig\n"
        "3) Berichtswesen an Krankenkassen & Dokumentation (PTV-Formulare) manuell & fehleranfaellig",
        "KBV 2025 (36.197 PP/KJP); Statista (20.442 Einzelpraxen 2021); Zi-Trendreport 1. HJ 2025; Aerztezeitung"
    ],
    # -------------------------------------------------------
    # 5. MVZ – Medizinische Versorgungszentren (inhabergefuehrt)
    # -------------------------------------------------------
    [
        "Gesundheit",
        "MVZ (inhabergefuehrt)",
        "Inhabergefuehrte Medizinische Versorgungszentren (Vertragsarzt-Traeger)",
        "Klein: 8-20 | Mittel: 20-60",
        "~2.300 (DE, Vertragsarzt-Traeger) + ~300 (AT) + ~200 (CH) = ~2.800 DACH",
        "Ja – Aerztlicher GF ist Entscheider und Gesellschafter; bei Vertragsarzt-MVZ = inhabergefuehrt",
        3,
        "1) Multi-Standort-Management & Personalplanung ueber Filialen hinweg ohne zentrale Software\n"
        "2) KV-Abrechnung ueber mehrere Fachgruppen koordinieren – Fehlerquote hoch\n"
        "3) Anstellung & Arbeitszeiterfassung von Aerzten in Teilzeit (>70.000 in Teilzeit) komplex",
        "KBV MVZ-Statistik (5.085 MVZ DE, davon 2.319 Vertragsarzt-Traeger); gesundheitsmarkt.de; Aerzteblatt"
    ],
    # -------------------------------------------------------
    # 6. Physiotherapie-Praxen
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Physiotherapie-Praxis",
        "Praxen fuer Physiotherapie & Krankengymnastik",
        "Micro: 2-5 | Klein: 5-15 | Mittel: 15-40",
        "~40.000 (DE) + ~4.500 (AT) + ~3.500 (CH) = ~48.000 DACH",
        "Ja – Praxisinhaber = GF und alleiniger Entscheider",
        2,
        "1) Fachkraeftemangel Physiotherapeuten – offene Stellen bei gleichzeitig steigender Nachfrage\n"
        "2) Heilmittel-Verordnungsmanagement & Rezeptpruefung fehleranfaellig (Absetzungsrisiko durch Kassen)\n"
        "3) Terminplanung & No-Show-Management analog – hohe Ausfallquoten bei Behandlungsterminen",
        "BGW Eckdatenstudie 2024 (50.333 zugelassene Praxen); GKV-SV 2022 (40.113); Listflix (31.480); BARMER Heilmittelreport"
    ],
    # -------------------------------------------------------
    # 7. Ergotherapie-Praxen
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Ergotherapie-Praxis",
        "Praxen fuer Ergotherapie",
        "Micro: 2-5 | Klein: 5-12 | Mittel: 12-30",
        "~9.500 (DE, GKV-zugelassen) + ~1.200 (AT) + ~800 (CH) = ~11.500 DACH",
        "Ja – Praxisinhaber = GF; ueberwiegend Einzelunternehmen oder kleine GmbH",
        2,
        "1) Therapiedokumentation & Befundberichte extrem zeitaufwaendig (bis 30% der Arbeitszeit)\n"
        "2) Verguetungsniveau niedrig – wirtschaftlicher Druck bei steigenden Personalkosten\n"
        "3) Hausbesuche koordinieren & Fahrtzeiten optimieren ohne digitale Tourenplanung",
        "AOK Heilmittelbericht (9.504 Ergo-Praxen); Listflix (6.211); BED e.V. Statistik; Statista (56.000 Ergotherapeuten)"
    ],
    # -------------------------------------------------------
    # 8. Logopaedie-Praxen
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Logopaedie-Praxis",
        "Praxen fuer Logopaedie & Sprachtherapie",
        "Micro: 2-4 | Klein: 4-10 | Mittel: 10-25",
        "~9.000 (DE, kassenzugelassen) + ~1.000 (AT) + ~700 (CH) = ~10.700 DACH",
        "Ja – Praxisinhaber = GF; fast ausschliesslich inhabergefuehrt",
        2,
        "1) Kassenzugelassene Praxen nehmen ab (-10%) – wirtschaftlicher Druck durch niedrige Verguetung\n"
        "2) Therapieberichte & Verlaufsdokumentation manuell – keine standardisierte digitale Loesung\n"
        "3) Fachkraeftemangel Logopaedinnen – 2,7 Mio. Kinder benoetigen Therapie, nur 70.000 erhalten sie",
        "VDLS (~9.000 kassenzugelassene Praxen); Listflix (5.570); AOK Heilmittelbericht (10.143 Sprachtherapie-Praxen)"
    ],
    # -------------------------------------------------------
    # 9. Apotheken (inhabergefuehrt)
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Apotheke",
        "Inhabergefuehrte Apotheken (Einzel- & Filialapotheken)",
        "Micro: 3-6 | Klein: 6-15 | Mittel: 15-30",
        "~16.600 (DE) + ~1.400 (AT) + ~1.800 (CH) = ~19.800 DACH",
        "Ja – Inhaberprinzip gesetzlich vorgeschrieben (ApoG); Inhaber = GF und alleiniger Entscheider",
        3,
        "1) Apotheken-Sterben beschleunigt sich (502 Schliessungen 2025) – Nachfolge & Wirtschaftlichkeit\n"
        "2) E-Rezept-Abwicklung, Retax-Risiko & Rabattvertraege erhoehen administrativen Aufwand\n"
        "3) Lieferengpaesse bei Arzneimitteln – Ersatzpraeparat-Suche & Patientenkommunikation zeitaufwaendig",
        "ABDA 2025 (16.601 Apotheken DE); ABDA ZDF Jahrbuch 2025; Gelbe Liste; Pharmazeutische Zeitung"
    ],
    # -------------------------------------------------------
    # 10. Ambulante Pflegedienste
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Ambulanter Pflegedienst",
        "Ambulante Pflegedienste (privat & frei-gemeinnuetzig)",
        "Micro: 3-8 | Klein: 8-25 | Mittel: 25-60",
        "~17.900 (DE) + ~1.500 (AT) + ~1.200 (CH) = ~20.600 DACH",
        "Ja – 70% privat & inhabergefuehrt (pflegemarkt.com); PDL/GF = Entscheider",
        2,
        "1) Fachkraeftemangel Pflegekraefte – kritischster Engpass im gesamten Gesundheitswesen\n"
        "2) Tourenplanung & Einsatzkoordination bei 128 Patienten pro Dienst im Schnitt – hohe Komplexitaet\n"
        "3) Dokumentationspflicht (SGB XI & SGB V) extrem hoch – Qualitaetspruefung MDK erfordert lueckenlose Akten",
        "pflegemarkt.com (17.938 Pflegedienste DE, 2025); Destatis Pflegestatistik (15.549 amtlich); Statista"
    ],
    # -------------------------------------------------------
    # 11. Heilpraktiker-Praxen
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Heilpraktiker-Praxis",
        "Praxen fuer Heilpraktik & Naturheilkunde",
        "Micro: 1-3 | Klein: 3-8 | Mittel: 8-15",
        "~32.000 (DE) + ~3.000 (AT) + ~2.500 (CH) = ~37.500 DACH",
        "Ja – Einzelunternehmer/Inhaber = alleiniger Entscheider; fast 100% inhabergefuehrt",
        1,
        "1) Keine Kassenzulassung – Patientengewinnung & Marketing rein eigenverantwortlich\n"
        "2) Buchhaltung, Rechnungsstellung & Privatliquidation ohne professionelle Praxissoftware\n"
        "3) Regulatorische Unsicherheit durch BMG-Gutachten zum Heilpraktikerwesen (2025 veroeffentlicht)",
        "BDH (47.000 praktizierende HP); Listflix (31.906 Praxen); heilpraktiker-fakten.de; VFP Umfrage"
    ],
    # -------------------------------------------------------
    # 12. Dentallabore / Zahntechnische Betriebe
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Dentallabor",
        "Gewerbliche Dentallabore & zahntechnische Meisterbetriebe",
        "Micro: 2-5 | Klein: 5-15 | Mittel: 15-50",
        "~6.800 (DE) + ~600 (AT) + ~500 (CH) = ~7.900 DACH",
        "Ja – Zahntechnikermeister-Betrieb, Inhaber = GF und Entscheider",
        2,
        "1) Digitalisierungsdruck durch CAD/CAM & 3D-Druck – hohe Investitionen bei kleinen Margen\n"
        "2) Betriebsnachfolge-Krise: nur 197 neue Meisterpruefungen 2024 vs. steigende Abgeberzahl\n"
        "3) Preisdruck durch Praxislabore (21.300 in DE) & Auslandsimporte (China, Tuerkei)",
        "ZDH Statistik (6.845 Labore H1/2025); gesundheitsmarkt.de (6.994, 2024); Rebmann Research; Listflix (6.400)"
    ],
    # -------------------------------------------------------
    # 13. Tierarztpraxen
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Tierarztpraxis",
        "Tierarztpraxen (Kleintier, Gemischt- & Grosstierpraxen)",
        "Micro: 2-5 | Klein: 5-15 | Mittel: 15-40",
        "~10.400 (DE) + ~1.800 (AT) + ~1.500 (CH) = ~13.700 DACH",
        "Ja – Praxisinhaber = GF; 51,8% Kleintier-Spezialisierung; inhabergefuehrt",
        2,
        "1) Nachfolgeproblematik – 3.000 Praxen suchen in den naechsten 10 Jahren Nachfolger\n"
        "2) GOT-Reform (neue Gebuehrenordnung 2022) erfordert komplexe Abrechnungsanpassung\n"
        "3) Notdienst-Organisation & Work-Life-Balance – hohe Burn-out-Rate bei Tieraerzten",
        "Bundestieraerztekammer (10.428 Praxen DE, 23.123 prakt. Tieraerzte); Listflix (6.814); BMEL-Statistik; Dt. Tieraerzteblatt 7/2025"
    ],
    # -------------------------------------------------------
    # 14. Sanitaetshaeuser & Orthopaedie-Technik
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Sanitaetshaus / OT-Betrieb",
        "Sanitaetsfachhaeuser & orthopaedie-technische Werkstaetten",
        "Micro: 3-8 | Klein: 8-20 | Mittel: 20-60",
        "~5.300 (DE) + ~500 (AT) + ~400 (CH) = ~6.200 DACH",
        "Ja – Inhaber/Meisterbetrieb = GF; Konzentrationstrend zu Lasten kleiner Betriebe",
        2,
        "1) Hilfsmittel-Genehmigungsverfahren mit Kassen extrem buerokratisch & langwierig\n"
        "2) Konsolidierungsdruck durch grosse Ketten (Auxilium, rahm, Ottobock) – Marginenerosion\n"
        "3) Kostenvoranschlags-Erstellung & Versorgungsvertraege pro Kasse verwalten ohne zentrale Software",
        "BIV-OT (4.500+ OT-Werkstaetten); pflegemarkt.com (5.300 Sanitaetshaeuser 2025, 2.226 Betreiber); Ifo-Institut"
    ],
    # -------------------------------------------------------
    # 15. Augenoptiker-Fachgeschaefte (unabhaengig)
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Augenoptiker (unabhaengig)",
        "Inhabergefuehrte Augenoptik-Fachgeschaefte (nicht Fielmann/Apollo)",
        "Micro: 2-5 | Klein: 5-12 | Mittel: 12-30",
        "~8.300 (DE, ohne Top-10-Ketten) + ~800 (AT) + ~600 (CH) = ~9.700 DACH",
        "Ja – Meisterbetrieb, Inhaber = GF; ~50% in Einkaufsgemeinschaften organisiert",
        3,
        "1) Konkurrenz durch Ketten (Top-10 = 54% Branchenumsatz) & Online-Handel (11,5% Umsatz)\n"
        "2) Lagermanagement & Bestellung von Fassungen/Glaesern ohne effizientes Warenwirtschaftssystem\n"
        "3) Kundenbindung & Recall-Management (Nachkontrolle, Glaserneuerung) manuell",
        "ZVA Branchenbericht 2024/2025 (~11.000 Geschaefte, davon ~75% unabhaengig); SPECTARIS; eyebizz; Statista"
    ],
    # -------------------------------------------------------
    # 16. Hoerakustik-Fachgeschaefte
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Hoerakustiker",
        "Inhabergefuehrte Hoerakustik-Fachgeschaefte",
        "Micro: 2-5 | Klein: 5-10 | Mittel: 10-25",
        "~5.000 (DE, unabhaengig geschaetzt) + ~500 (AT) + ~400 (CH) = ~5.900 DACH",
        "Ja – Meisterbetrieb, Inhaber = GF und Entscheider",
        3,
        "1) Krankenkassen-Abrechnung & Festbetragsregelungen bei Hoergeraeten komplex\n"
        "2) Nachsorge & Feinanpassung erfordern langfristige Patientenbindung – CRM fehlt\n"
        "3) Wettbewerb mit grossen Filialisten & Herstellern, die direkt an Endkunden verkaufen",
        "biha (7.300 Betriebe DE gesamt, 18.000 Hoerakustiker); Listflix (2.298 Firmen); Statista; meinhoergeraet.de"
    ],
    # -------------------------------------------------------
    # 17. Podologie-Praxen
    # -------------------------------------------------------
    [
        "Gesundheit",
        "Podologie-Praxis",
        "Praxen fuer Podologie & medizinische Fusspflege",
        "Micro: 1-3 | Klein: 3-6 | Mittel: 6-12",
        "~3.100 (DE) + ~400 (AT) + ~300 (CH) = ~3.800 DACH",
        "Ja – Einzelunternehmer/Inhaber = alleiniger Entscheider; Durchschnitt 2 Mitarbeiter",
        1,
        "1) Nachwuchsmangel – weniger Auszubildende trotz steigender Nachfrage (Diabetes-Praevention)\n"
        "2) Kassenzulassung & Heilmittelverordnung erfordern buerokratischen Aufwand bei Kleinstbetrieben\n"
        "3) Digitale Patientenverwaltung & Terminbuchung fehlt – fast alles analog",
        "Listflix (3.068 Podologiepraxen); Statista (5.878 sv-pflichtig Beschaeftigte); Verband Deutscher Podologen"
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

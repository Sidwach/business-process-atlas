#!/usr/bin/env python3
"""
Branchenspezifische Rollen pro Spielwiese.
Format: spielwiese_key -> Liste von Rollen-Dicts
Jede Rolle hat: rolle, kernauftrag, fte, taetigkeitsfelder mit taetigkeiten
"""

# Branchenspezifische Rollen (zusaetzlich zu den COMMON_ROLES GF/OFFICE/BUCHHALTUNG)
# Jede Spielwiese bekommt: GF + OFFICE + BUCHHALTUNG + 1-2 spezifische Rollen

SPEZIFISCHE_ROLLEN = {
    # ===== ENERGIE & INFRASTRUKTUR =====
    "Kleine Stadtwerke (<25.000 EW)": [
        {"rolle": "Technischer Leiter / Netzmeister", "kernauftrag": "Netzbetrieb, Instandhaltung, Stoerungsmanagement", "fte": "1.0",
         "taetigkeitsfelder": {
             "Netzbetrieb & Instandhaltung": ["Inspektionsplanung Leitungsnetz", "Stoerungsmeldungen bearbeiten", "Wartungsauftraege koordinieren", "Einsatzplanung Monteurtrupps", "Betriebsmittel-Dokumentation fuehren"],
             "Regulatorik & Compliance": ["DVGW-/VDE-Pruefungen organisieren", "Messkonzepte erstellen", "Smart-Meter-Rollout planen", "Netzanschlussantraege bearbeiten", "Einspeisemanagement EEG"],
         }},
        {"rolle": "Kundenservice / Vertrieb", "kernauftrag": "Kundenbetreuung, Tarifberatung, Verbrauchsabrechnung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Kundenbetreuung": ["Tarifberatung durchfuehren", "Kundenreklamationen bearbeiten", "An-/Abmeldungen verarbeiten", "Zaehlerstandserfassung koordinieren", "Energieberatung anbieten"],
             "Verbrauchsabrechnung": ["Jahresabrechnungen erstellen", "Abschlagsberechnung durchfuehren", "Mehr-/Mindermengenabrechnung", "Einspeiseverguetung berechnen", "Netzentgelt-Abrechnung"],
         }},
    ],
    "Kleine private EVU & Oekostrom-Anbieter": [
        {"rolle": "Energieeinkauf / Portfolio-Manager", "kernauftrag": "Strombeschaffung, Bilanzkreismanagement, Risikosteuerung", "fte": "0.5",
         "taetigkeitsfelder": {
             "Beschaffung & Handel": ["Fahrplaene erstellen & melden", "Bilanzkreis bewirtschaften", "Beschaffungsoptimierung", "Spotmarkt-Positionen managen", "Herkunftsnachweise beschaffen"],
             "Meldewesen": ["BNetzA-Meldungen erstellen", "REMIT-Berichte anfertigen", "EEG-Umlagepflichten berechnen", "Transparenzpflichten erfuellen", "Stromkennzeichnung erstellen"],
         }},
    ],
    "Kleine Strom-VNB (<10.000 Zaehlpunkte)": [
        {"rolle": "Netzplaner / Asset-Manager", "kernauftrag": "Netzplanung, Anschlussmanagement, Regulierung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Netzplanung": ["Netzausbauplanung erstellen", "Anschlussbewertungen durchfuehren", "Netzvertraeglichkeitspruefung PV/WP", "Investitionsplanung Netzausbau", "Netzzustandsbewertung"],
             "Anschlussmanagement": ["Netzanschlussantraege bearbeiten", "Einspeisezusagen erteilen", "Zaehlerwechsel koordinieren", "Messstellen betreuen", "Gateway-Administration iMSys"],
         }},
    ],
    "Kleine Gas-Verteilnetzbetreiber": [
        {"rolle": "Technischer Betriebsfuehrer Gas", "kernauftrag": "Gasnetz-Betrieb, Sicherheit, Odorierung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Netzsicherheit": ["Gasdruckueberwachung", "Leckagesuche planen & durchfuehren", "Odorierungskontrollen", "Notfallplaene aktualisieren", "DVGW-Pruefungen organisieren"],
             "Betrieb & Dokumentation": ["Leitungsdokumentation pflegen", "Instandhaltungsplaene erstellen", "Gaszaehler-Wechselprogramm", "Netzanschlussantraege Gas", "H2-Readiness bewerten"],
         }},
    ],
    "Kommunale Wasserversorger & Zweckverbaende": [
        {"rolle": "Betriebsleiter Wasserwerk", "kernauftrag": "Wassergewinnung, Aufbereitung, Qualitaetssicherung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Wasserqualitaet": ["Trinkwasserproben nehmen & auswerten", "Aufbereitungsanlage steuern", "Grenzwerte ueberwachen", "Probenahmeplaene erstellen", "Gesundheitsamt-Berichte"],
             "Netz & Anlagen": ["Rohrnetz-Inspektion planen", "Leckageverluste ermitteln", "Hochbehaelter warten", "Pumpensteuerung optimieren", "Investitionsplanung Rohrnetz"],
         }},
    ],
    "Kommunale Klaeranlagen & Abwasserzweckverbaende": [
        {"rolle": "Betriebsleiter Klaeranlage", "kernauftrag": "Abwasserbehandlung, Eigenueeberwachung, Schlammentsorgung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Anlagenbetrieb": ["Zulaufmengen ueberwachen", "Belebung/Nachklaerung steuern", "Schlammentwasserung planen", "Energieeinsatz optimieren", "Betriebstagebuch fuehren"],
             "Ueberwachung & Berichte": ["Eigenueeberwachung durchfuehren", "Einleiterwerte kontrollieren", "Jahresbericht Wasserbehoerde", "Kanalzustandsbewertung", "Indirekteinleiter-Kataster"],
         }},
    ],
    "Energieberatungsbueros (Wohn & Gewerbe)": [
        {"rolle": "Energieberater / Auditor", "kernauftrag": "Energieaudits, Sanierungsfahrplaene, Foerderantraege", "fte": "1.0",
         "taetigkeitsfelder": {
             "Beratung & Audit": ["Vor-Ort-Begehung durchfuehren", "Energieverbrauchsanalyse erstellen", "Individuellen Sanierungsfahrplan (iSFP) ausarbeiten", "Energieausweis ausstellen", "Wirtschaftlichkeitsberechnung Sanierung"],
             "Foerdermittel": ["BAFA-Foerderantrag erstellen", "KfW-Finanzierung begleiten", "Verwendungsnachweis anfertigen", "Foerderfaehigkeit pruefen", "Technische Projektbeschreibung verfassen"],
         }},
    ],
    "PV-Installationsbetriebe & Solar-Fachbetriebe": [
        {"rolle": "PV-Planer / Projektleiter", "kernauftrag": "Anlagenplanung, Netzanschluss, Montagekoordination", "fte": "1.0",
         "taetigkeitsfelder": {
             "Planung & Auslegung": ["Dachbelegungsplan erstellen", "Ertragsberechnung durchfuehren", "Speicherdimensionierung", "Wechselrichter-Auswahl", "Statikpruefung koordinieren"],
             "Netzanschluss & Montage": ["Netzanschlussantrag beim VNB stellen", "Montage-Zeitplan erstellen", "Subunternehmer beauftragen", "Inbetriebnahmeprotokoll erstellen", "Marktstammdatenregister-Meldung"],
         }},
    ],
    "SHK-Betriebe mit Waermepumpen-Fokus": [
        {"rolle": "Meister / Projektleiter Heizung", "kernauftrag": "Heizungsplanung, Foerderabwicklung, Montagekoordination", "fte": "1.0",
         "taetigkeitsfelder": {
             "Heizungsplanung": ["Heizlastberechnung erstellen", "Waermepumpen-Auslegung", "Angebotskalkulation Heizungstausch", "Hydraulischen Abgleich berechnen", "Foerderantrag BEG vorbereiten"],
             "Montage & Abnahme": ["Montageplanung & Materialbestellung", "Baustellen-Koordination", "Inbetriebnahme & Einregulierung", "Abnahmeprotokoll erstellen", "Wartungsvertrag anbieten"],
         }},
    ],
    "Buergerenergiegenossenschaften": [
        {"rolle": "Genossenschaftsmanager / Vorstand (operativ)", "kernauftrag": "Mitgliederverwaltung, Anlagenmanagement, Energievermarktung", "fte": "0.5",
         "taetigkeitsfelder": {
             "Mitgliederverwaltung": ["Beitritte & Austritte verarbeiten", "Dividenden-Berechnung", "Generalversammlung vorbereiten", "Mitglieder-Kommunikation", "Genossenschaftspruefung vorbereiten"],
             "Anlagen & Vermarktung": ["PV-Anlagen-Monitoring", "Einspeiseverguetung abrechnen", "Mieterstrom-Abrechnung", "Wartungsvertraege verwalten", "Neue Projekte evaluieren"],
         }},
    ],
    "Kleine Nah-/Fernwaerme-Betreiber": [
        {"rolle": "Technischer Betriebsfuehrer Waermenetz", "kernauftrag": "Waermeerzeugung, Netzsteuerung, Kundenabrechnungen", "fte": "1.0",
         "taetigkeitsfelder": {
             "Erzeugung & Netz": ["Heizzentrale steuern & optimieren", "Netz-Hydraulik ueberwachen", "Waermeverluste analysieren", "Einsatzplanung BHKW/Biomasse", "Stoerungsbeseitigung koordinieren"],
             "Kundenmanagement": ["Waermeliefervertraege verwalten", "Jahresabrechnungen erstellen", "Anschlussantraege bearbeiten", "Preisgleitklauseln berechnen", "Kundenzufriedenheit erheben"],
         }},
    ],
    "Kleine Charge Point Operators (CPO)": [
        {"rolle": "Betriebsleiter Ladeinfrastruktur", "kernauftrag": "Ladesaeulen-Betrieb, Backend, Abrechnung", "fte": "0.5",
         "taetigkeitsfelder": {
             "Betrieb & Technik": ["Ladesaeulen-Monitoring", "Stoerungsbehebung koordinieren", "Firmware-Updates planen", "Eichrechtskonforme Kalibrierung", "Wartungsplanung"],
             "Abrechnung & Roaming": ["Ladevorgang-Abrechnung", "Roaming-Vertraege verwalten (Hubject/OCPI)", "Tarifmodelle optimieren", "Foerderantraege AFIR", "Standort-Wirtschaftlichkeit analysieren"],
         }},
    ],

    # ===== GESUNDHEIT =====
    "Hausarzt- & Allgemeinmedizin-Praxen": [
        {"rolle": "Medizinische Fachangestellte (MFA) / Praxisleitung", "kernauftrag": "Patientenmanagement, Abrechnung, Praxisorganisation", "fte": "2.0",
         "taetigkeitsfelder": {
             "Patientenmanagement": ["Patienten-Check-in & Aufnahme", "Terminvergabe & Wartezeiten-Mgmt", "Ueberweisungen & Einweisungen", "Impfpass & Vorsorge-Erinnerungen", "Rezeptmanagement"],
             "Abrechnung": ["EBM-Quartalsabrechnung erstellen", "GOAe-Privatabrechnung", "IGeL-Leistungen abrechnen", "DMP-Dokumentation", "BG-Abrechnung Arbeitsunfaelle"],
             "Labor & Assistenz": ["Blutentnahme & Laborauftraege", "EKG/Spirometrie durchfuehren", "Verbandswechsel", "Impfungen vorbereiten", "Befunde einsortieren"],
         }},
    ],
    "Niedergelassene Facharztpraxen": [
        {"rolle": "MFA / Leitung Facharztpraxis", "kernauftrag": "Spezifische Diagnostik-Organisation, Spezialabrechnung", "fte": "2.0",
         "taetigkeitsfelder": {
             "Diagnostik-Organisation": ["Geraetevorbereitung Spezialdiagnostik", "Patienten-Aufklaerung vorbereiten", "Befundversand an Zuweiser", "Bildgebung koordinieren", "OP-Planung ambulant"],
             "Spezialabrechnung": ["Spezialleistungen EBM-Kapitel kodieren", "Selektivvertraege abrechnen", "IV-Vertraege dokumentieren", "Heil- & Kostenplaene erstellen", "BG-Gutachten-Abrechnung"],
         }},
    ],
    "Zahnarztpraxen (Einzel & Gemeinschaft)": [
        {"rolle": "ZFA / Praxismanagerin Zahnarzt", "kernauftrag": "Behandlungsassistenz, HKP, Materialwirtschaft", "fte": "2.0",
         "taetigkeitsfelder": {
             "Behandlungsmanagement": ["Stuhlassistenz bei Behandlung", "Roentgenaufnahmen anfertigen", "Abdrucknahme & Modelle", "Prophylaxe durchfuehren", "Hygiene-Aufbereitung Instrumente"],
             "Planerstellung & Abrechnung": ["Heil- und Kostenplaene erstellen", "BEMA-Abrechnung Quartal", "GOZ-Privatpatienten-Abrechnung", "Laborauftraege verwalten", "Bonusheft-Dokumentation"],
         }},
    ],
    "Physiotherapiepraxen": [
        {"rolle": "Leitende/r Physiotherapeut/in", "kernauftrag": "Therapieplanung, Rezeptmanagement, Qualitaetssicherung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Therapie & Dokumentation": ["Befunderhebung & Therapieplanung", "Behandlungsdokumentation", "Therapiebericht an Arzt", "Fortschrittsbeurteilung", "Gruppentherapie-Planung"],
             "Rezept & Abrechnung": ["Rezeptpruefung auf Vollstaendigkeit", "Heilmittelkatalog-konformer Behandlungsplan", "Kassenabrechnung erstellen", "Zuzahlungsmanagement", "Genehmigungspflichtige Verordnungen"],
         }},
    ],
    "Psychotherapeutische Praxen": [
        {"rolle": "Psychologische/r Psychotherapeut/in (Praxisinhaber)", "kernauftrag": "Therapie, Antragsverfahren, Gutachten", "fte": "1.0",
         "taetigkeitsfelder": {
             "Therapiemanagement": ["Probatorische Sitzungen fuehren", "Therapieantrag an Kasse stellen (PTV)", "Therapieberichte verfassen", "Krisenintervention", "Gruppensitzungen planen"],
             "Warteliste & KV": ["Warteliste managen", "Sprechstunden-Terminvergabe TSS", "KV-Quartalsabrechnung", "Gutachterverfahren vorbereiten", "Supervision organisieren"],
         }},
    ],
    "Oeffentliche Apotheken": [
        {"rolle": "Approbierte/r Apotheker/in (angestellt)", "kernauftrag": "Arzneimittelabgabe, Beratung, Rezeptpruefung", "fte": "1.5",
         "taetigkeitsfelder": {
             "Rezept & Abgabe": ["E-Rezepte einloesen & pruefen", "Interaktionscheck durchfuehren", "Rabattvertrags-Pruefalgorithmus", "BTM-Dokumentation", "Rezeptur-Herstellung"],
             "Warenwirtschaft": ["Bestandsmanagement & Bestelloptimierung", "Grosshaendler-Bestellungen", "Verfallsdaten-Kontrolle", "Retourenmanagement", "Notdienst-Bevorratung"],
         }},
    ],
    "Ambulante Pflegedienste": [
        {"rolle": "Pflegedienstleitung (PDL)", "kernauftrag": "Tourenplanung, Pflegedokumentation, MDK-Vorbereitung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Tourenplanung & Personal": ["Tagestouren planen & optimieren", "Dienstplanerstellung", "Vertretungsregelungen", "Pflegevisiten durchfuehren", "Qualitaetszirkel leiten"],
             "Dokumentation & Pruefung": ["Pflegeplanung nach SIS erstellen", "Pflegebericht taeglich dokumentieren", "MDK-/MD-Pruefung vorbereiten", "Pflegegradmanagement", "SGB-XI-Leistungsabrechnung"],
         }},
    ],
    "Ergotherapiepraxen": [
        {"rolle": "Leitende/r Ergotherapeut/in", "kernauftrag": "Befunderhebung, Therapieplanung, Heilmittelabrechnung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Therapie": ["Ergotherapeutische Befunderhebung", "Behandlungsplanung nach Heilmittelkatalog", "Therapiedokumentation", "Hilfsmittelberatung", "Therapiebericht an Arzt"],
             "Abrechnung": ["Heilmittel-Verordnungspruefung", "Kassenabrechnung monatlich", "Privatpatienten-Abrechnung", "Genehmigungen Langzeitverordnung", "Zuzahlungsbefreiung pruefen"],
         }},
    ],
    "Logopaedie-Praxen": [
        {"rolle": "Leitende/r Logopaedin/e", "kernauftrag": "Diagnostik, Therapie, Berichtswesen", "fte": "1.0",
         "taetigkeitsfelder": {
             "Diagnostik & Therapie": ["Sprach-/Sprechdiagnostik durchfuehren", "Therapieplanung & -durchfuehrung", "Elternberatung Kinderlogopaedie", "Schlucktherapie (Dysphagie)", "Stimmtherapie"],
             "Verwaltung & Berichte": ["Verordnungspruefung Heilmittel", "Kassenabrechnung", "Arztberichte verfassen", "Wartelistenverwaltung", "Praxis-QM pflegen"],
         }},
    ],
    "Hebammenpraxen & Geburtshaeuser": [
        {"rolle": "Leitende Hebamme / Praxisinhaberin", "kernauftrag": "Geburtsvorbereitung, Wochenbettbetreuung, Abrechnung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Betreuung": ["Schwangerenvorsorge durchfuehren", "Geburtsvorbereitungskurse leiten", "Wochenbettbesuche planen", "Stillberatung anbieten", "Rueckbildungskurse organisieren"],
             "Abrechnung & Doku": ["GKV-Hebammenabrechnung", "Privatpatienten-Abrechnung", "QM-Dokumentation", "Haftpflichtversicherung verwalten", "Fortbildungsnachweise fuehren"],
         }},
    ],
    "Augenoptik-Fachgeschaefte": [
        {"rolle": "Augenoptikermeister/in (Filialleitung)", "kernauftrag": "Refraktion, Beratung, Werkstatt, Kassenabwicklung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Beratung & Verkauf": ["Refraktion & Sehtest durchfuehren", "Brillenberatung & Glasbestimmung", "Kontaktlinsen-Anpassung", "Reklamationsbearbeitung", "Kundenkartei pflegen"],
             "Werkstatt & Beschaffung": ["Brillen anfertigen & anpassen", "Reparaturen durchfuehren", "Glasbestellung bei Lieferanten", "Lagerbestand Fassungen", "Kassenzulassung verwalten"],
         }},
    ],
    "Hoerakustik-Fachgeschaefte": [
        {"rolle": "Hoerakustikmeister/in", "kernauftrag": "Hoertest, Geraeteanpassung, Nachsorge", "fte": "1.0",
         "taetigkeitsfelder": {
             "Anpassung & Nachsorge": ["Hoertest & Audiometrie", "Hoergeraete-Anpassung", "Otoplastik anfertigen", "Nachsorge-Termine planen", "Hoertraining anbieten"],
             "Abrechnung & Verwaltung": ["Kostenvoranschlag Krankenkasse", "Festbetragsabrechnung GKV", "Zuzahlungs-Berechnung", "Reparatur-Dokumentation", "Hersteller-Retouren"],
         }},
    ],
}

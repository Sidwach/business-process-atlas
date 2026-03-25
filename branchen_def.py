#!/usr/bin/env python3
"""
Kompakte Branchendefinitionen fuer den DACH Spielwiesen-Atlas.
Jede Branche hat 12 Spielwiesen mit Rollen, Taetigkeiten und Aufgaben-Templates.
Der Generator expandiert diese zu ~20.000 Zeilen.
"""

# Gemeinsame Rollen-Templates die in vielen Spielwiesen vorkommen
COMMON_ROLES = {
    "GF": {
        "rolle": "Geschaeftsfuehrer/Inhaber",
        "kernauftrag": "Strategische Fuehrung, Kundenakquise, Personal, Finanzen",
        "fte": "1.0",
        "taetigkeitsfelder": {
            "Strategie & Fuehrung": [
                "Geschaeftsstrategie entwickeln",
                "Jahresplanung erstellen",
                "Marktbeobachtung durchfuehren",
                "Partnerschaften pflegen",
            ],
            "Kundenakquise & Vertrieb": [
                "Neukundengewinnung",
                "Angebotsverhandlung fuehren",
                "Bestandskundenpflege",
                "Netzwerk-Events besuchen",
            ],
            "Personal & Organisation": [
                "Mitarbeitergespraeche fuehren",
                "Einstellungsprozesse steuern",
                "Teamplanung & Ressourcenallokation",
                "Weiterbildung organisieren",
            ],
            "Finanzen & Controlling": [
                "Liquiditaetsplanung",
                "Monatsabschluss pruefen",
                "Investitionsentscheidungen treffen",
                "Steuerberater-Abstimmung",
            ],
        },
    },
    "OFFICE": {
        "rolle": "Buero-/Praxismanager(in)",
        "kernauftrag": "Administrative Koordination, Terminplanung, Kommunikation",
        "fte": "1.0",
        "taetigkeitsfelder": {
            "Terminmanagement": [
                "Terminplanung & -koordination",
                "Wiedervorlagen verwalten",
                "Fristenueberwachung",
                "Kalenderabstimmung",
            ],
            "Kommunikation": [
                "Eingangspost bearbeiten",
                "E-Mail-Korrespondenz fuehren",
                "Telefonannahme & Weiterleitung",
                "Kundenanfragen beantworten",
            ],
            "Dokumentenmanagement": [
                "Ablage & Archivierung",
                "Vorlagen pflegen",
                "Vertraege verwalten",
                "Datenschutz-Dokumentation",
            ],
            "Beschaffung & Buero": [
                "Bueromaterial bestellen",
                "Dienstleister koordinieren",
                "Raumplanung",
                "IT-Support koordinieren",
            ],
        },
    },
    "BUCHHALTUNG": {
        "rolle": "Buchhalter(in)/Kaufm. Sachbearbeiter(in)",
        "kernauftrag": "Rechnungswesen, Zahlungsverkehr, Mahnwesen",
        "fte": "0.5-1.0",
        "taetigkeitsfelder": {
            "Rechnungsstellung": [
                "Ausgangsrechnungen erstellen",
                "Rechnungspruefung Eingang",
                "Gutschriften bearbeiten",
                "Stundennachweise abrechnen",
            ],
            "Zahlungsverkehr": [
                "Ueberweisungen ausfuehren",
                "Bankabstimmung durchfuehren",
                "Kassenbuch fuehren",
                "Reisekostenabrechnungen",
            ],
            "Mahnwesen": [
                "Offene Posten ueberwachen",
                "Mahnungen erstellen & versenden",
                "Zahlungserinnerungen nachfassen",
                "Inkasso-Uebergabe vorbereiten",
            ],
            "Meldewesen & Abschluss": [
                "USt-Voranmeldung vorbereiten",
                "BWA erstellen/pruefen",
                "Belege digitalisieren & kontieren",
                "Jahresabschluss vorbereiten",
            ],
        },
    },
}

# ============================================================
# AUFGABEN-TEMPLATES: Fuer jede Taetigkeit generische Aufgaben
# die durch branchenspezifische Keywords angepasst werden
# ============================================================
AUFGABEN_TEMPLATES = {
    # Strategie
    "Geschaeftsstrategie entwickeln": [
        ("Marktanalyse erstellen", "Wettbewerber recherchieren & dokumentieren", "Co-Pilot", 2, 3),
        ("Ziele & KPIs definieren", "Quartalsziele ableiten und dokumentieren", "Assist", 1, 2),
        ("Strategiepapier verfassen", "Ergebnisse zusammenfassen fuer Team/Beirat", "Co-Pilot", 1.5, 2),
    ],
    "Jahresplanung erstellen": [
        ("Budgetplanung aufsetzen", "Einnahmen/Ausgaben prognostizieren", "Co-Pilot", 3, 3),
        ("Personalplanung erstellen", "FTE-Bedarf je Quartal ermitteln", "Assist", 2, 3),
        ("Massnahmenplan ableiten", "Konkrete Projekte & Meilensteine definieren", "Assist", 2, 2),
    ],
    "Marktbeobachtung durchfuehren": [
        ("Branchennews sichten", "Relevante Quellen taeglich scannen", "Autopilot", 1, 2),
        ("Wettbewerberaktivitaeten tracken", "Preise, Angebote, Neuerungen erfassen", "Co-Pilot", 1, 3),
        ("Trendreport zusammenstellen", "Quartalsweise Zusammenfassung erstellen", "Co-Pilot", 1.5, 2),
    ],
    "Partnerschaften pflegen": [
        ("Kontaktliste aktuell halten", "CRM-Daten pflegen & aktualisieren", "Autopilot", 0.5, 2),
        ("Gespraeche dokumentieren", "Besprechungsnotizen erstellen", "Co-Pilot", 0.5, 1),
        ("Kooperationsmoeglichkeiten pruefen", "Synergien identifizieren & bewerten", "Assist", 1, 2),
    ],
    # Akquise
    "Neukundengewinnung": [
        ("Zielkundenliste erstellen", "Potenzielle Kunden recherchieren & qualifizieren", "Co-Pilot", 2, 4),
        ("Erstansprache vorbereiten", "Anschreiben/Pitch individualisieren", "Co-Pilot", 2, 4),
        ("Nachfassen organisieren", "Follow-up-Termine planen & durchfuehren", "Assist", 1.5, 3),
        ("Pipeline im CRM pflegen", "Status & naechste Schritte aktualisieren", "Autopilot", 1, 2),
    ],
    "Angebotsverhandlung fuehren": [
        ("Angebot kalkulieren", "Aufwand schaetzen, Preise berechnen", "Co-Pilot", 2, 4),
        ("Angebotsdokument erstellen", "Professionelles Angebot formatieren", "Co-Pilot", 1.5, 3),
        ("Verhandlungsprotokoll fuehren", "Vereinbarungen dokumentieren", "Co-Pilot", 0.5, 2),
        ("Vertrag vorbereiten", "AGB/Vertragsmuster anpassen", "Co-Pilot", 1, 3),
    ],
    "Bestandskundenpflege": [
        ("Zufriedenheitscheck durchfuehren", "Regelmaessig Feedback einholen", "Co-Pilot", 1, 3),
        ("Cross-/Upselling identifizieren", "Zusatzbedarfe erkennen", "Co-Pilot", 1, 3),
        ("Kundenberichte erstellen", "Leistungsberichte/Status-Updates senden", "Autopilot", 1.5, 2),
    ],
    "Netzwerk-Events besuchen": [
        ("Relevante Events recherchieren", "Messen, Verbaende, Stammtische finden", "Autopilot", 0.5, 1),
        ("Teilnahme vorbereiten", "Pitch & Materialien vorbereiten", "Co-Pilot", 1, 2),
        ("Kontakte nachbereiten", "Visitenkarten digitalisieren & Follow-up", "Autopilot", 0.5, 2),
    ],
    # Personal
    "Mitarbeitergespraeche fuehren": [
        ("Gespraechsvorbereitung", "Leistungsdaten & Feedback sammeln", "Co-Pilot", 1, 3),
        ("Gespraech dokumentieren", "Protokoll & Vereinbarungen festhalten", "Co-Pilot", 0.5, 2),
        ("Massnahmen nachverfolgen", "Vereinbarte Schritte tracken", "Assist", 0.5, 2),
    ],
    "Einstellungsprozesse steuern": [
        ("Stellenausschreibung erstellen", "Anforderungsprofil formulieren & posten", "Co-Pilot", 2, 4),
        ("Bewerbungen sichten & vorselektieren", "Eingehende Bewerbungen bewerten", "Co-Pilot", 3, 4),
        ("Vorstellungsgespraeche koordinieren", "Termine abstimmen, Leitfaden erstellen", "Assist", 1.5, 3),
        ("Arbeitsvertrag vorbereiten", "Vertragsmuster anpassen & versenden", "Co-Pilot", 1, 2),
    ],
    "Teamplanung & Ressourcenallokation": [
        ("Kapazitaetsplanung erstellen", "Verfuegbarkeiten & Auslastung pruefen", "Co-Pilot", 2, 4),
        ("Einsatzplan erstellen", "Mitarbeiter auf Projekte/Auftraege verteilen", "Assist", 2, 3),
        ("Urlaubs-/Abwesenheitsplanung", "Vertretungsregelungen sicherstellen", "Autopilot", 1, 2),
    ],
    "Weiterbildung organisieren": [
        ("Schulungsbedarf ermitteln", "Kompetenzluecken identifizieren", "Co-Pilot", 1, 2),
        ("Schulungsangebote recherchieren", "Passende Kurse/Zertifizierungen finden", "Autopilot", 1, 2),
        ("Teilnahme organisieren", "Anmeldung, Freistellung, Kostenfreigabe", "Assist", 0.5, 1),
    ],
    # Finanzen
    "Liquiditaetsplanung": [
        ("Cashflow-Forecast erstellen", "13-Wochen-Liquiditaetsplanung fuehren", "Co-Pilot", 2, 4),
        ("Zahlungsziele optimieren", "Eingangs-/Ausgangsrechnungen terminieren", "Assist", 1, 3),
        ("Kreditlinie pruefen", "Bankgespraeche vorbereiten", "Assist", 0.5, 2),
    ],
    "Monatsabschluss pruefen": [
        ("BWA analysieren", "Soll-Ist-Vergleich durchfuehren", "Co-Pilot", 1.5, 3),
        ("Abweichungen klaeren", "Auffaellige Positionen nachrecherchieren", "Assist", 1, 2),
        ("Management-Summary erstellen", "Kernzahlen zusammenfassen", "Co-Pilot", 1, 2),
    ],
    "Investitionsentscheidungen treffen": [
        ("Business Case erstellen", "ROI-Berechnung fuer Investition", "Co-Pilot", 2, 3),
        ("Angebote vergleichen", "Lieferanten-/Dienstleistervergleich", "Co-Pilot", 1.5, 2),
        ("Finanzierungsoptionen pruefen", "Foerderung, Leasing, Kredit bewerten", "Assist", 1, 2),
    ],
    "Steuerberater-Abstimmung": [
        ("Unterlagen zusammenstellen", "Belege & Auswertungen aufbereiten", "Autopilot", 1.5, 3),
        ("Rueckfragen beantworten", "Nachfragen des StB klaeren", "Assist", 0.5, 2),
        ("Empfehlungen umsetzen", "Steueroptimierung implementieren", "keiner", 0.5, 2),
    ],
    # Office - Termine
    "Terminplanung & -koordination": [
        ("Termine erfassen & einbuchen", "Kundenanfragen in Kalender uebernehmen", "Autopilot", 3, 3),
        ("Terminkonflikte loesen", "Ueberschneidungen erkennen & umplanen", "Assist", 1, 3),
        ("Terminerinnerungen versenden", "Automatische Benachrichtigungen pruefen", "Autopilot", 0.5, 1),
    ],
    "Wiedervorlagen verwalten": [
        ("Wiedervorlagen-Liste pruefen", "Faellige Aufgaben identifizieren", "Autopilot", 1, 2),
        ("Zustaendige informieren", "Erinnerung an Bearbeiter senden", "Autopilot", 0.5, 1),
        ("Erledigung dokumentieren", "Status aktualisieren", "Autopilot", 0.5, 1),
    ],
    "Fristenueberwachung": [
        ("Fristenkalender pflegen", "Neue Fristen erfassen & terminieren", "Autopilot", 1.5, 4),
        ("Fristablauf warnen", "Vorwarnungen an Zustaendige", "Autopilot", 0.5, 4),
        ("Fristverlaengerungen beantragen", "Antraege rechtzeitig stellen", "Co-Pilot", 0.5, 3),
    ],
    "Kalenderabstimmung": [
        ("Teamkalender synchronisieren", "Verfuegbarkeiten abgleichen", "Autopilot", 0.5, 2),
        ("Externe Termine koordinieren", "Kunden-/Partnertermine abstimmen", "Assist", 1, 2),
    ],
    # Office - Kommunikation
    "Eingangspost bearbeiten": [
        ("Post sichten & sortieren", "Eingehende Briefe/Pakete verteilen", "keiner", 1, 2),
        ("Digitalisieren & ablegen", "Relevante Post scannen & zuordnen", "Autopilot", 1, 3),
    ],
    "E-Mail-Korrespondenz fuehren": [
        ("E-Mails triagieren", "Eingang priorisieren & zuweisen", "Autopilot", 2, 3),
        ("Standard-Antworten versenden", "Routineanfragen beantworten", "Autopilot", 2, 2),
        ("Komplexe Antworten entwerfen", "Individuelle Antworten formulieren", "Co-Pilot", 2, 3),
    ],
    "Telefonannahme & Weiterleitung": [
        ("Anrufe entgegennehmen", "Anliegen erfassen & dokumentieren", "keiner", 3, 3),
        ("Rueckrufe organisieren", "Rueckrufliste pflegen & abarbeiten", "Assist", 1, 2),
    ],
    "Kundenanfragen beantworten": [
        ("FAQ-Anfragen beantworten", "Standardfragen direkt klaeren", "Autopilot", 2, 2),
        ("Komplexe Anfragen weiterleiten", "An Fachperson zuweisen mit Kontext", "Assist", 1, 2),
        ("Anfrage-Tracking", "Offene Anfragen nachverfolgen", "Autopilot", 0.5, 2),
    ],
    # Office - Dokumente
    "Ablage & Archivierung": [
        ("Dokumente klassifizieren", "Eingehende Unterlagen kategorisieren", "Autopilot", 1.5, 2),
        ("Digital ablegen", "In DMS/Ordnerstruktur einordnen", "Autopilot", 1, 2),
        ("Aufbewahrungsfristen pruefen", "Veraltete Dokumente identifizieren", "Autopilot", 0.5, 1),
    ],
    "Vorlagen pflegen": [
        ("Vorlagen aktualisieren", "Briefkoepfe, Formulare auf Stand bringen", "Co-Pilot", 1, 2),
        ("Neue Vorlagen erstellen", "Fehlende Standarddokumente anlegen", "Co-Pilot", 1, 2),
    ],
    "Vertraege verwalten": [
        ("Vertragsdatenbank pflegen", "Laufzeiten, Kuendigungsfristen erfassen", "Autopilot", 1, 3),
        ("Vertragsverlaengerungen pruefen", "Rechtzeitig Kuendigung/Verlaengerung", "Autopilot", 0.5, 3),
        ("Vertragsaenderungen dokumentieren", "Nachtraege & Anpassungen ablegen", "Assist", 0.5, 2),
    ],
    "Datenschutz-Dokumentation": [
        ("Verarbeitungsverzeichnis pflegen", "DSGVO-Verzeichnis aktuell halten", "Co-Pilot", 1, 3),
        ("Datenschutzhinweise pruefen", "Website & Formulare kontrollieren", "Co-Pilot", 0.5, 2),
        ("Datenschutz-Schulung organisieren", "Jaehrliche Unterweisung planen", "Assist", 0.5, 2),
    ],
    # Office - Beschaffung
    "Bueromaterial bestellen": [
        ("Bestand pruefen", "Lagerbestand kontrollieren", "keiner", 0.5, 1),
        ("Bestellung aufgeben", "Bei Lieferanten ordern", "Autopilot", 0.5, 1),
    ],
    "Dienstleister koordinieren": [
        ("Angebote einholen", "Vergleichsangebote anfordern", "Co-Pilot", 1, 2),
        ("Auftraege erteilen & ueberwachen", "Leistung pruefen & freigeben", "Assist", 1, 2),
    ],
    "Raumplanung": [
        ("Raumbelegung planen", "Besprechungsraeume koordinieren", "Autopilot", 0.5, 1),
        ("Arbeitsplatzausstattung", "Ergonomie & Technik sicherstellen", "keiner", 0.5, 1),
    ],
    "IT-Support koordinieren": [
        ("IT-Probleme erfassen", "Tickets erstellen & priorisieren", "Assist", 1, 3),
        ("Externe IT beauftragen", "Dienstleister kontaktieren & steuern", "Assist", 0.5, 2),
        ("Software-Lizenzen verwalten", "Lizenzen tracken & erneuern", "Autopilot", 0.5, 2),
    ],
    # Buchhaltung
    "Ausgangsrechnungen erstellen": [
        ("Leistungserfassung pruefen", "Stunden/Leistungen kontrollieren", "Assist", 2, 3),
        ("Rechnung generieren", "Rechnungsdokument erstellen", "Autopilot", 1.5, 2),
        ("Rechnung versenden", "Per E-Mail/Portal uebermitteln", "Autopilot", 0.5, 1),
    ],
    "Rechnungspruefung Eingang": [
        ("Eingangsrechnung erfassen", "Rechnung digitalisieren & zuordnen", "Autopilot", 2, 3),
        ("Sachliche Pruefung", "Leistung/Lieferung pruefen", "Assist", 1.5, 3),
        ("Freigabe einholen", "Freigabe-Workflow anstossen", "Autopilot", 0.5, 2),
    ],
    "Gutschriften bearbeiten": [
        ("Gutschriftsgrund pruefen", "Reklamation/Retoure verifizieren", "Assist", 0.5, 2),
        ("Gutschrift erstellen & buchen", "Dokument erstellen & verbuchen", "Autopilot", 0.5, 1),
    ],
    "Stundennachweise abrechnen": [
        ("Zeiterfassungen sammeln", "Mitarbeiterstunden konsolidieren", "Autopilot", 1.5, 3),
        ("Plausibilitaet pruefen", "Auffaelligkeiten identifizieren", "Co-Pilot", 1, 3),
        ("Abrechnungsdaten uebergeben", "An Lohnbuero/StB uebermitteln", "Autopilot", 0.5, 1),
    ],
    "Ueberweisungen ausfuehren": [
        ("Zahlungslauf vorbereiten", "Faellige Rechnungen zusammenstellen", "Autopilot", 1, 2),
        ("Zahlungen freigeben", "Bankueberweisung ausfuehren", "keiner", 0.5, 2),
    ],
    "Bankabstimmung durchfuehren": [
        ("Kontobewegungen abgleichen", "Bank vs. Buchhaltung pruefen", "Autopilot", 1, 2),
        ("Differenzen klaeren", "Ungeklaerte Posten recherchieren", "Assist", 1, 3),
    ],
    "Kassenbuch fuehren": [
        ("Barbelege erfassen", "Tageseinnahmen/-ausgaben buchen", "Autopilot", 1, 2),
        ("Kassenabschluss", "Tages-/Monatsabschluss erstellen", "Autopilot", 0.5, 1),
    ],
    "Reisekostenabrechnungen": [
        ("Belege pruefen", "Reisebelege auf Vollstaendigkeit pruefen", "Autopilot", 1, 2),
        ("Abrechnung erstellen", "Pauschalen & Einzelbelege berechnen", "Autopilot", 1, 2),
    ],
    "Offene Posten ueberwachen": [
        ("OP-Liste generieren", "Ausstehende Zahlungen auflisten", "Autopilot", 0.5, 2),
        ("Zahlungseingaenge zuordnen", "Eingehende Zahlungen abgleichen", "Autopilot", 1, 2),
        ("Ueberfaellige identifizieren", "Eskalationsliste erstellen", "Autopilot", 0.5, 3),
    ],
    "Mahnungen erstellen & versenden": [
        ("Mahnstufe bestimmen", "1./2./3. Mahnung zuordnen", "Autopilot", 0.5, 2),
        ("Mahnschreiben generieren", "Mahnung erstellen & personalisieren", "Autopilot", 0.5, 2),
        ("Versand & Dokumentation", "Mahnung versenden & protokollieren", "Autopilot", 0.5, 1),
    ],
    "Zahlungserinnerungen nachfassen": [
        ("Telefonisch nachfassen", "Schuldner kontaktieren", "keiner", 1.5, 4),
        ("Zahlungsvereinbarung dokumentieren", "Ratenzahlung o.ae. festhalten", "Co-Pilot", 0.5, 2),
    ],
    "Inkasso-Uebergabe vorbereiten": [
        ("Forderungsakte zusammenstellen", "Alle Unterlagen buendeln", "Autopilot", 1, 3),
        ("Uebergabe an Inkasso/RA", "Unterlagen uebermitteln", "Assist", 0.5, 2),
    ],
    "USt-Voranmeldung vorbereiten": [
        ("Steuerdaten zusammenstellen", "Vorsteuer & USt-Betraege ermitteln", "Autopilot", 1.5, 3),
        ("Plausibilitaet pruefen", "Werte auf Plausibilitaet kontrollieren", "Co-Pilot", 0.5, 3),
        ("An StB uebermitteln", "Daten exportieren & senden", "Autopilot", 0.5, 1),
    ],
    "BWA erstellen/pruefen": [
        ("Daten aus Buchhaltung exportieren", "Monatsdaten zusammenstellen", "Autopilot", 0.5, 2),
        ("Kennzahlen berechnen", "Deckungsbeitraege, Margen ermitteln", "Co-Pilot", 1, 3),
        ("Abweichungsanalyse", "Vorjahr/Budget-Vergleich erstellen", "Co-Pilot", 1, 2),
    ],
    "Belege digitalisieren & kontieren": [
        ("Belege scannen/fotografieren", "Papierbelege digitalisieren", "Autopilot", 2, 3),
        ("Automatisch vorkontieren", "KI-gestuetzte Kontierung pruefen", "Autopilot", 1.5, 2),
        ("Manuelle Nachkontierung", "Sonderfaelle manuell zuordnen", "Assist", 1, 2),
    ],
    "Jahresabschluss vorbereiten": [
        ("Inventur unterstuetzen", "Bestandsaufnahme organisieren", "Assist", 2, 3),
        ("Abgrenzungsbuchungen", "Periodengerechte Zuordnung", "Co-Pilot", 2, 4),
        ("Unterlagen fuer StB/WP", "Kompletten Belegordner erstellen", "Autopilot", 2, 3),
    ],
}

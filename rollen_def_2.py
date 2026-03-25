#!/usr/bin/env python3
"""Branchenspezifische Rollen Teil 2: Branchen 3-10"""

SPEZIFISCHE_ROLLEN_2 = {
    # ===== RECHT & STEUERN =====
    "Steuerberatungskanzlei (klassisch)": [
        {"rolle": "Steuerberater/in (angestellt/Partner)", "kernauftrag": "Steuerberatung, Jahresabschluss, Mandantenbetreuung", "fte": "1.5",
         "taetigkeitsfelder": {
             "Jahresabschluss & Steuern": ["Jahresabschluesse erstellen", "Steuererklaerungen anfertigen", "Steuerliche Gestaltungsberatung", "Betriebspruefung begleiten", "Einspruchsverfahren fuehren"],
             "Mandantenbetreuung": ["Mandantengespraeche fuehren", "Steuerliche Sonderfragen klaeren", "Existenzgruendungsberatung", "Nachfolgeberatung", "Branchen-Benchmarking fuer Mandanten"],
         }},
        {"rolle": "Steuerfachangestellte/r", "kernauftrag": "Finanzbuchhaltung, Lohn, Vorbereitende Abschlussarbeiten", "fte": "3.0",
         "taetigkeitsfelder": {
             "Finanzbuchhaltung": ["Laufende Buchfuehrung Mandanten", "Kontierungs-Nachbearbeitung", "USt-Voranmeldungen erstellen", "Zusammenfassende Meldungen", "BWA-Erstellung monatlich"],
             "Lohn & Gehalt": ["Lohnabrechnungen erstellen", "Sozialversicherungsmeldungen", "Lohnsteueranmeldungen", "Bescheinigungswesen (AU, Elterngeld)", "Jahresmeldungen & Lohnsteuerbescheinigung"],
         }},
    ],
    "Rechtsanwaltskanzlei (allgemein)": [
        {"rolle": "Rechtsanwalt/Rechtsanwaeltin (Partner/angestellt)", "kernauftrag": "Mandatsbearbeitung, Schriftsaetze, Verhandlungen", "fte": "1.5",
         "taetigkeitsfelder": {
             "Mandatsbearbeitung": ["Sachverhalt aufnehmen & pruefen", "Rechtliche Analyse & Strategie", "Schriftsaetze verfassen", "Vertraege pruefen & entwerfen", "Vergleichsverhandlungen fuehren"],
             "Gerichtsverfahren": ["Klageschriften erstellen", "Beweisantraege formulieren", "Gerichtstermine wahrnehmen", "Berufungen/Revisionen pruefen", "Zwangsvollstreckung einleiten"],
         }},
        {"rolle": "Rechtsanwaltsfachangestellte/r (ReFa)", "kernauftrag": "Aktenmanagement, Fristen, RVG-Abrechnung", "fte": "2.0",
         "taetigkeitsfelder": {
             "Akten & Fristen": ["Akten anlegen & fuehren", "Fristen berechnen & ueberwachen", "beA-Nachrichten verwalten", "Gerichtskommunikation", "Zustellungsnachweise dokumentieren"],
             "Abrechnung & Kostenwesen": ["RVG-Abrechnungen erstellen", "Prozesskostenhilfe-Antraege", "Kostenfestsetzungsantraege", "Fremdgeld verwalten", "Mandantenkonto fuehren"],
         }},
    ],
    "Wirtschaftspruefungskanzlei (klein/mittel)": [
        {"rolle": "Wirtschaftspruefer/in", "kernauftrag": "Abschlusspruefung, Sonderuntersuchungen, Beratung", "fte": "1.5",
         "taetigkeitsfelder": {
             "Abschlusspruefung": ["Pruefungsplanung & Risikoanalyse", "Pruefungshandlungen durchfuehren", "Pruefungsbericht verfassen", "Bestaetigungsvermerk erteilen", "Management Letter erstellen"],
             "Beratung & Sonderpruefung": ["Due-Diligence-Pruefungen", "Unternehmensbewertungen", "Sanierungsberatung", "Compliance-Pruefungen", "Gutachtenerstellung"],
         }},
    ],
    "Notariatskanzlei": [
        {"rolle": "Notarfachangestellte/r", "kernauftrag": "Urkundenvorbereitung, Grundbuch, Handelsregister", "fte": "2.0",
         "taetigkeitsfelder": {
             "Urkundenvorbereitung": ["Kaufvertragsentwuerfe vorbereiten", "Grundschuldbestellungen", "Gesellschaftsvertraege entwerfen", "Ehevertrage/Testamente vorbereiten", "Vollmachten erstellen"],
             "Register & Vollzug": ["Grundbuchantraege stellen", "Handelsregisteranmeldungen", "Apostillen & Beglaubigungen", "Notaranderkonto verwalten", "Urkundenrolle fuehren"],
         }},
    ],
    # ===== IT & DIGITAL =====
    "Regionales IT-Systemhaus": [
        {"rolle": "IT-Techniker / Systemadministrator", "kernauftrag": "Kundensupport, Netzwerk, Server, Arbeitsplaetze", "fte": "3.0",
         "taetigkeitsfelder": {
             "Support & Helpdesk": ["Tickets annehmen & priorisieren", "Remote-Support durchfuehren", "Vor-Ort-Einsaetze planen", "Problemanalyse & Loesung", "Wissensdatenbank pflegen"],
             "Infrastruktur": ["Server installieren & warten", "Netzwerk-Konfiguration", "Backup-Management", "Firewall & Security-Updates", "Client-Rollouts durchfuehren"],
         }},
    ],
    "Managed Service Provider": [
        {"rolle": "NOC-Techniker / Service-Delivery-Manager", "kernauftrag": "Monitoring, Incident-Management, SLA-Einhaltung", "fte": "2.0",
         "taetigkeitsfelder": {
             "Monitoring & Incident": ["RMM-Dashboard ueberwachen", "Alerts triagieren & eskalieren", "Incident-Tickets bearbeiten", "Root-Cause-Analyse", "Post-Mortem-Reports erstellen"],
             "Service-Delivery": ["SLA-Reports erstellen", "Kundenreviews durchfuehren", "Onboarding neuer Kunden", "Patch-Management koordinieren", "Kapazitaetsplanung"],
         }},
    ],
    "Digitalagentur (Full-Service)": [
        {"rolle": "Projektmanager/in Digital", "kernauftrag": "Projektsteuerung, Kundenabstimmung, Team-Koordination", "fte": "1.5",
         "taetigkeitsfelder": {
             "Projektmanagement": ["Briefings aufnehmen & Scope definieren", "Sprint-/Meilensteinplanung", "Budget-Tracking & Ressourcenplanung", "Kundenabstimmung & Praesentationen", "Qualitaetskontrolle Deliverables"],
             "Produktion": ["UX-/UI-Reviews koordinieren", "Entwicklung steuern & testen", "Content-Produktion koordinieren", "Go-Live planen & durchfuehren", "Performance-Reports erstellen"],
         }},
    ],
    # ===== HANDEL & LOGISTIK =====
    "Technischer Fachgrosshandel (B2B)": [
        {"rolle": "Vertriebsinnendienst / Disponent", "kernauftrag": "Auftragsbearbeitung, Beratung, Logistik-Koordination", "fte": "3.0",
         "taetigkeitsfelder": {
             "Auftragsmanagement": ["Kundenanfragen bearbeiten", "Angebote erstellen & nachfassen", "Auftragserfassung im ERP", "Liefertermine koordinieren", "Reklamationsbearbeitung"],
             "Einkauf & Lager": ["Bestellungen bei Lieferanten", "Bestandsfuehrung & Nachbestellung", "Wareneingangspruefung", "Artikelstammdaten pflegen", "Preisvergleiche Lieferanten"],
         }},
    ],
    "Spezialisierter Online-Fachhaendler": [
        {"rolle": "E-Commerce-Manager / Shop-Betreuer", "kernauftrag": "Shop-Management, Marktplaetze, Marketing", "fte": "1.5",
         "taetigkeitsfelder": {
             "Shop & Marktplaetze": ["Produktlistings erstellen & optimieren", "Preisgestaltung & Repricing", "Amazon/eBay-Konto managen", "Bestandssynchronisation Multi-Channel", "Produktbewertungen managen"],
             "Online-Marketing": ["SEO-Optimierung Produktseiten", "Google Ads / Shopping verwalten", "Newsletter erstellen & versenden", "Social-Media-Posts", "Conversion-Analyse & A/B-Tests"],
         }},
    ],
    "Inhabergefuehrte Spedition / Frachtfuehrer": [
        {"rolle": "Disponent / Fuhrparkleiter", "kernauftrag": "Tourenplanung, Fahrzeugdisposition, Fahrermanagement", "fte": "1.5",
         "taetigkeitsfelder": {
             "Disposition": ["Tagestouren planen & optimieren", "Laderaum-Auslastung maximieren", "Subunternehmer beauftragen", "Telematik-Daten auswerten", "Maut- & Dieselkostenabrechnung"],
             "Fahrermanagement": ["Lenk-/Ruhezeiten ueberwachen", "Fahrerschulungen organisieren", "Fahrzeug-Wartungsplanung", "Fuehrerscheinkontrolle", "Unfallmeldungen bearbeiten"],
         }},
    ],
    # ===== PRODUKTION & HANDWERK =====
    "SHK-Installationsbetrieb": [
        {"rolle": "Meister / Bauleiter SHK", "kernauftrag": "Projektleitung, Angebotserstellung, Baustellenkoordination", "fte": "1.0",
         "taetigkeitsfelder": {
             "Angebotswesen": ["Aufmass vor Ort nehmen", "Angebotskalkulation erstellen", "Materialbedarfsermittlung", "Nachtragsangebote", "Auftragsbestaetigung versenden"],
             "Baustellenmanagement": ["Baustellenplanung & -koordination", "Materialbestellung & -logistik", "Abnahme & Maengelprotokoll", "Regieberichte erstellen", "Kundenkommunikation Baustelle"],
         }},
    ],
    "Elektroinstallationsbetrieb": [
        {"rolle": "Elektrotechnik-Meister / Projektleiter", "kernauftrag": "Elektroplanung, Pruefprotokolle, Baustellenleitung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Planung & Kalkulation": ["Elektroinstallationsplaene erstellen", "Angebotskalkulation Elektro", "PV-Anlagen planen", "E-Ladestation planen", "Materialbedarfsermittlung"],
             "Pruefung & Dokumentation": ["Erstpruefung nach VDE 0100", "Pruefprotokolle erstellen", "E-Check durchfuehren", "Schaltplaene dokumentieren", "Geraetepruefung DGUV V3"],
         }},
    ],
    "Metallbau- & Schlosserbetrieb": [
        {"rolle": "Metallbaumeister / Werkstattleiter", "kernauftrag": "Konstruktion, Kalkulation, Fertigungssteuerung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Konstruktion & Kalkulation": ["CAD-Zeichnungen erstellen", "Materialkalkulation & Zuschnittplanung", "Statische Nachweise beschaffen", "Angebote fuer Sonderkonstruktionen", "CE-Dokumentation erstellen"],
             "Fertigung & Montage": ["Fertigungsauftraege planen", "Schweissfolgeplaene erstellen", "Montagekoordination vor Ort", "Qualitaetskontrolle", "Nachkalkulation durchfuehren"],
         }},
    ],
    "Tischlerei / Schreinerei": [
        {"rolle": "Tischlermeister / Werkstattleiter", "kernauftrag": "Entwurf, Kalkulation, CNC-Programmierung, Montage", "fte": "1.0",
         "taetigkeitsfelder": {
             "Entwurf & Kalkulation": ["Kundenwuensche aufnehmen & skizzieren", "CAD-Zeichnung erstellen", "Materialbedarfsberechnung", "Angebotskalkulation Einzelfertigung", "Zuschnittsoptimierung"],
             "Fertigung & Montage": ["CNC-Programme erstellen", "Fertigungsreihenfolge planen", "Oberflaechen-Behandlung koordinieren", "Montage beim Kunden planen", "Aufmass & Abnahme"],
         }},
    ],
    # ===== ARCHITEKTUR & BAU =====
    "Architekturbuero Hochbau": [
        {"rolle": "Projektarchitekt/in", "kernauftrag": "Entwurf, Genehmigungsplanung, Ausfuehrungsplanung, Bauleitung", "fte": "2.0",
         "taetigkeitsfelder": {
             "Planung LPH 1-5": ["Grundlagenermittlung & Bestandsaufnahme", "Vorentwurf erstellen", "Entwurfsplanung detaillieren", "Bauantrag zusammenstellen", "Ausfuehrungsplanung erstellen"],
             "Bauleitung LPH 6-9": ["Leistungsverzeichnisse erstellen", "Angebotsauswertung & Vergabevorschlag", "Bauueberwachung vor Ort", "Maengelmanagement", "Objektbegehung & Dokumentation"],
         }},
    ],
    "TGA-Planungsbuero (HLKS)": [
        {"rolle": "TGA-Ingenieur/in (Projektleitung)", "kernauftrag": "HLS-Planung, Berechnung, Koordination mit Architekten", "fte": "2.0",
         "taetigkeitsfelder": {
             "Planung & Berechnung": ["Heiz-/Kuehllastberechnung", "Lueftungskonzept erstellen", "Sanitaerplanung & Strangschema", "Brandschutz-TGA planen", "BIM-Modell erstellen/pflegen"],
             "Koordination & Bauueberwachung": ["Gewerke-Koordination mit Architekten", "Leistungsverzeichnis TGA erstellen", "Angebotsauswertung Gewerke", "Bauueberwachung TGA", "Abnahme & Maengelprotokoll"],
         }},
    ],
    "Projektsteuerung / Baumanagement-Buero": [
        {"rolle": "Projektsteuerer/in / Bauprojektmanager/in", "kernauftrag": "Kosten-/Termin-/Qualitaetskontrolle, Claim-Management", "fte": "2.0",
         "taetigkeitsfelder": {
             "Projektsteuerung": ["Terminplanung & -ueberwachung", "Kostenkontrolle & Budgetsteuerung", "Qualitaetsmanagement Bau", "Entscheidungsvorlagen Bauherr", "Statusberichte erstellen"],
             "Claim & Vertragsmanagement": ["Nachtragsmanagement Auftragnehmer", "Behinderungsanzeigen pruefen", "Bautagebuch fuehren/pruefen", "Abnahmen koordinieren", "Gewaehrleistungs-Tracking"],
         }},
    ],
    # ===== BILDUNG & SOZIALES =====
    "Private Kita / Kindergarten": [
        {"rolle": "Kita-Leitung / Paedagogische Leitung", "kernauftrag": "Paedagogik, Elternarbeit, Personalfuehrung, Behoerden", "fte": "1.0",
         "taetigkeitsfelder": {
             "Paedagogik & Qualitaet": ["Paedagogisches Konzept pflegen", "Entwicklungsdokumentation je Kind", "Bildungsplaene umsetzen", "Qualitaetsmanagement", "Inklusions-Koordination"],
             "Elternarbeit & Behoerden": ["Elterngespraeche fuehren", "Aufnahmeverfahren steuern", "Elternbeirat koordinieren", "Betriebserlaubnis-Auflagen erfuellen", "Foerderantraege Kommune/Land"],
         }},
    ],
    "Fahrschule": [
        {"rolle": "Fahrlehrer/in / Fahrschulleiter", "kernauftrag": "Unterricht, Pruefungsvorbereitung, Fuhrpark", "fte": "2.0",
         "taetigkeitsfelder": {
             "Unterricht & Ausbildung": ["Theorieunterricht planen & halten", "Praxisfahrstunden durchfuehren", "Pruefungsvorbereitung", "Vorstellung zur Pruefung", "Online-Lernsystem betreuen"],
             "Verwaltung": ["Ausbildungsvertraege erstellen", "Anmeldung bei Behoerden/TUeV", "Fuhrpark-Management", "Stundenplanung & Terminvergabe", "Abrechnungen Fahrschueler"],
         }},
    ],
    "Ambulanter Pflegedienst": [
        {"rolle": "Pflegedienstleitung (PDL)", "kernauftrag": "Tourenplanung, Pflegedokumentation, Qualitaetssicherung", "fte": "1.0",
         "taetigkeitsfelder": {
             "Planung & Personal": ["Dienstplanerstellung Pflege", "Tourenplanung & -optimierung", "Pflegevisiten durchfuehren", "Einarbeitung neuer Kraefte", "Fortbildungsplanung"],
             "Doku & Qualitaet": ["Pflegeplanung SIS-Modell", "Pflegebericht-Kontrolle", "MDK-Pruefungsvorbereitung", "Pflegegradmanagement", "Beschwerdemanagement"],
         }},
    ],
    "Berufsbildungstraeger (privat)": [
        {"rolle": "Paedagogische Leitung / Massnahmenleitung", "kernauftrag": "Massnahmenplanung, Teilnehmerbetreuung, AZAV-Qualitaet", "fte": "1.0",
         "taetigkeitsfelder": {
             "Massnahmensteuerung": ["Bildungsmassnahmen planen & kalkulieren", "Dozenten akquirieren & koordinieren", "Teilnehmer-Akquise ueber Jobcenter/BA", "Lehrplaene entwickeln", "Praktikumsplaetze akquirieren"],
             "Qualitaet & Zertifizierung": ["AZAV-Zertifizierung pflegen", "Teilnehmerfeedback erheben", "Verbleibsstatistik fuehren", "Massnahmen-Berichte an BA", "Reakkreditierung vorbereiten"],
         }},
    ],
}

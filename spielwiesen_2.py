#!/usr/bin/env python3
"""Spielwiesen-Definitionen Teil 2: Branchen 6-10 (je 12 Spielwiesen)"""

SPIELWIESEN_2 = [
    # ========== 6. IMMOBILIENWIRTSCHAFT ==========
    ["Immobilienwirtschaft", "WEG-Verwaltung", "WEG-Verwaltung (inhabergefuehrt)", "2-30", "~25.000", "Ja", 2, "Fachkraeftemangel 66% | WEG-Reform/CO2/E-Rechnung | unwirtschaftliche Mandate", "VDIV; Listflix"],
    ["Immobilienwirtschaft", "Mietverwaltung", "Mietverwaltung (Bestandsverwaltung)", "2-20", "~10.000", "Ja", 2, "Mietpreisbremse-Komplexitaet | manuelle Nebenkostenabrechnung | Mieterkommunikation", "Softwareadvice; Digital-affin"],
    ["Immobilienwirtschaft", "Immobilienmakler", "Immobilienmakler (Wohn & Gewerbe)", "2-15", "~16.000", "Ja", 3, "Portal-Abhaengigkeit ImmoScout | Objektakquise | Provisionsdruck", "Listflix; IVD"],
    ["Immobilienwirtschaft", "Projektentwickler", "Regionaler Bautraeger/Projektentwickler", "5-60", "~20.000", "Ja", 2, "Finanzierungskosten/Zinsen | Genehmigungsbuerokratie | fehlende Projektsteuerung-SW", "Listflix; Listenchampion"],
    ["Immobilienwirtschaft", "FM-Dienstleister", "Facility Management (klein)", "5-60", "~4.100", "Ja", 2.5, "Konsolidierungsdruck | Personalgewinnung Technik | Nachweispflichten ESG", "Datenmarkt; Haufe"],
    ["Immobilienwirtschaft", "Sachverstaendiger", "Immobiliensachverstaendige / Gutachter", "2-10", "~2.800", "Ja", 1.5, "Demografie Durchschnitt 60J | lange Bearbeitungszeiten | fehlende digitale Tools", "Listflix; REZEN"],
    ["Immobilienwirtschaft", "Architekt-Immo", "Architekturbuero (Immobilienfokus)", "3-60", "~30.000", "Ja", 3, "Honorardruck HOAI | Fachkraeftemangel | BIM-Einfuehrung", "BAK; DAB"],
    ["Immobilienwirtschaft", "Energieberater-Geb", "Energieberatungsbureo (Gebaeudesektor)", "2-10", "~13.000", "Ja", 2.5, "Foerderprogramm-Abhaengigkeit | sinkende Beratungen/Kopf | Dokumentationspflichten", "BfEE; EEE"],
    ["Immobilienwirtschaft", "Gewerbe-Verwalter", "Gewerbliche Immobilienverwaltung", "5-30", "~4.000", "Ja", 2.5, "Komplexe Gewerbemietvertraege | ESG-Reporting | Leerstandsmanagement", "Branchenschaetzung"],
    ["Immobilienwirtschaft", "PropTech-Berater", "PropTech-Berater / Digitalisierungs-DL", "3-15", "~750", "Ja", 4.5, "Lange Sales-Cycles | fragmentierte SW-Landschaft | Skalierung", "Tutum; Immoclust"],
    ["Immobilienwirtschaft", "TGA-Planer-Immo", "TGA-Planungsbuero (Gebaeudetechnik)", "5-50", "~11.000", "Ja", 2.5, "BIM-Integration | Honorardruck HOAI | Fachkraeftemangel Spezialisten", "TAB; VBI"],
    ["Immobilienwirtschaft", "Asset-Manager", "Immobilien-Asset-Manager (kleine Bestaende)", "3-20", "~2.500", "Ja", 3, "Portfoliotransparenz/Echtzeit-Reporting | ESG-Taxonomie | PM/FM-Integration", "Branchenschaetzung"],

    # ========== 7. HANDEL & LOGISTIK ==========
    ["Handel & Logistik", "Fachgrosshandel", "Technischer Fachgrosshandel (B2B)", "2-60", "~20.000", "Ja", 2, "Online-Marktplatz-Preisdruck | Fachkraeftemangel Innendienst | Artikelstammdaten", "Statista; Destatis"],
    ["Handel & Logistik", "Lebensmittel-GH", "Lebensmittel-/Getraenke-Fachgrosshandel", "2-60", "~9.500", "Ja", 2, "Margendruck Handelsketten | HACCP-Dokumentation | Frischelogistik", "BMEL; Listflix"],
    ["Handel & Logistik", "Baustoff-Handel", "Baustoff-Fachhandel (regional)", "5-60", "~2.750", "Ja", 2, "Baukonjunktur-Abhaengigkeit | Schwerlast-Logistik | Angebotskalkulation", "BDB; Statista"],
    ["Handel & Logistik", "E-Commerce", "Spezialisierter Online-Fachhaendler", "2-60", "~50.000", "Ja", 4, "Multi-Channel-Sync | Retourenmanagement | steigende Werbekosten CAC", "Datenmarkt; Amazon"],
    ["Handel & Logistik", "Facheinzelhandel", "Stationaerer Facheinzelhandel", "2-30", "~60.000", "Ja", 2, "Frequenzrueckgang | fehlende Omnichannel-Strategie | Personalgewinnung", "Datenmarkt; HDE"],
    ["Handel & Logistik", "Handelsvertretung", "Handelsvertretungen & -vermittler", "2-10", "~40.000", "Ja", 1.5, "Provisionsabrechnungs-Chaos | Nachfolgeproblematik | Hersteller-Direktvertrieb", "CDH; Listflix"],
    ["Handel & Logistik", "Spedition", "Inhabergefuehrte Spedition / Frachtfuehrer", "2-60", "~17.000", "Ja", 2, "Fahrermangel | Kraftstoff-/Mautkosten | manuelle Disposition", "Listflix; Statista"],
    ["Handel & Logistik", "KEP-Dienst", "Kleine KEP-Dienstleister & Subunternehmer", "2-60", "~10.000", "Ja", 2.5, "Grossauftraggeber-Abhaengigkeit | Fahrer-Fluktuation | Last-Mile-Effizienz", "BPEX; BdKEP"],
    ["Handel & Logistik", "Import-Export", "Import-/Exporthaendler (KMU)", "2-40", "~30.000", "Ja", 2.5, "Zoll-Compliance/Lieferkettengesetz | Waehrungsrisiken | Lieferkettenunterbrechungen", "IfM Bonn; DATEV"],
    ["Handel & Logistik", "Fulfillment", "Fulfillment- & Lagerlogistik-DL", "5-60", "~3.000", "Teilw.", 3.5, "Peak-Management | Pick&Pack-Fehler | Multi-System-Integration", "OMT; BVL"],
    ["Handel & Logistik", "Pharma-Distribution", "Pharma-/Medizinprodukte-Distribution", "5-60", "~4.000", "Ja", 3, "GDP/MDR-Regulatorik | Temperatur-Lieferkette | Rabattvertrags-Margendruck", "Destatis"],
    ["Handel & Logistik", "IT-Fachhandel", "IT-/Elektronik-Fachhandel / VAR", "2-60", "~13.500", "Ja", 3.5, "Wandel Produkt->Service | Lizenzmodell-Komplexitaet | techn. Beratungsmangel", "Channelpartner"],

    # ========== 8. PRODUKTION & HANDWERK ==========
    ["Produktion & Handwerk", "SHK-Betrieb", "SHK-Installationsbetrieb", "2-60", "~55.000", "Ja", 2, "Fachkraeftemangel 48% offene Stellen | Materialplanung | Angebotskalkulation", "ZVSHK; Statista"],
    ["Produktion & Handwerk", "Elektrohandwerk", "Elektroinstallationsbetrieb", "2-60", "~56.000", "Ja", 2.5, "65.000 offene Stellen | VDE-Vorschriften | Multi-Baustellen-Koordination", "ZVEH"],
    ["Produktion & Handwerk", "Metallbau", "Metallbau- & Schlosserbetrieb", "2-60", "~35.000", "Ja", 2, "Stahlpreis-Volatilitaet | Schweisser-Mangel | Kapazitaetssteuerung", "Metallhandwerk.de; Listflix"],
    ["Produktion & Handwerk", "Tischlerei", "Tischlerei / Schreinerei", "2-40", "~33.000", "Ja", 2, "Einzelfertigungs-Kalkulation | Holzpreise | Nachfolgeproblematik 47%", "dds-online; Listflix"],
    ["Produktion & Handwerk", "CNC-Lohnfertigung", "CNC-Lohnfertiger (Drehen/Fraesen)", "2-60", "~7.500", "Ja", 3, "Einzelteil-Kalkulation | Maschinenauslastung | Qualitaetsdokumentation", "ZDH"],
    ["Produktion & Handwerk", "Werkzeugbau", "Werkzeug- & Formenbaubetrieb", "3-60", "~1.500", "Ja", 3.5, "China-/Tuerkei-Konkurrenz | komplexe Projektkalkulation | Fachkraeftemangel", "Listflix; Statista"],
    ["Produktion & Handwerk", "Druckerei", "Druckerei & Medienproduktion", "2-60", "~7.500", "Ja", 3, "Schrumpfender Printmarkt | Online-Druckerei-Preisdruck | Diversifikationsdruck", "BVDM; Listflix"],
    ["Produktion & Handwerk", "Kunststoffverarbeitung", "Kunststoffverarbeiter (Spritzguss/Extrusion)", "3-60", "~3.500", "Ja", 3, "Granulat-Preisvolatilitaet | Energiekosten | PPAP/APQP-Dokumentation", "Statista; Listflix"],
    ["Produktion & Handwerk", "Kfz-Werkstatt", "Freie Kfz-Werkstatt", "2-30", "~26.000", "Ja", 2.5, "E-Mobilitaets-Umstellung | Herstellerdaten-Zugang | Mechatroniker-Mangel", "GVA; Statista"],
    ["Produktion & Handwerk", "EMS-Fertigung", "EMS-Dienstleister (Elektronik-Auftragsfertiger)", "5-60", "~650", "Ja", 3.5, "Bauteileverfu\u0308gbarkeit | kleine Losgroessen/Varianten | Traceability", "ems-anbieter.info"],
    ["Produktion & Handwerk", "Baeckerei", "Handwerksbaeckerei mit Filialnetz", "5-60", "~11.000", "Ja", 2, "Nachfolgeproblematik | Energiekosten Oefen | Schichtplanung Nacht/Filiale", "Baeckerhandwerk.de; Statista"],
    ["Produktion & Handwerk", "Metzgerei", "Handwerksmetzgerei mit Filialen", "3-60", "~16.000", "Ja", 1.5, "HACCP-Regulierung | staerkster Betriebsrueckgang | Personalgewinnung", "Statista; DHZ"],

    # ========== 9. ARCHITEKTUR & BAU ==========
    ["Architektur & Bau", "Architektur-Hochbau", "Architekturbuero Hochbau", "2-60", "~42.000", "Ja", 2.5, "Fachkraeftemangel | BIM-Pflicht | Projektsteuerung & Liquiditaet", "BAK; Statista"],
    ["Architektur & Bau", "Tragwerksplanung", "Tragwerksplanung / Statik-Ingenieurbuero", "2-30", "~4.200", "Ja", 2, "Persoenliche Haftung | Nachwuchsmangel | HOAI-Honorardruck", "Listflix; BIngK"],
    ["Architektur & Bau", "TGA-Planung", "TGA-Planungsbuero (HLKS)", "2-60", "~8.500", "Ja", 2.5, "Extreme Fachkraefteknappheit | Planungskomplexitaet WP/PV | Schnittstellenchaos", "Listflix; Listenchampion"],
    ["Architektur & Bau", "Elektroplanung", "Elektroplanungsbuero (ELT)", "2-40", "~4.500", "Ja", 2, "Smart-Building-Wandel | Normenflut VDE | Akquise-Abhaengigkeit Stammarchitekten", "Statista; BIngK"],
    ["Architektur & Bau", "Brandschutz", "Brandschutz-Planungsbuero", "2-20", "~3.000", "Ja", 1.5, "16 Landesbauordnungen | Haftungsexposition | Kapazitaetsengpass", "Branchenschaetzung"],
    ["Architektur & Bau", "Bauphysik", "Bauphysik / Energieberatung (Gebaeudesektor)", "2-30", "~18.000", "Ja", 2, "Foerderdschungel KfW/BAFA | GEG-Komplexitaet | Preisdruck Energieausweise", "dena; BfEE"],
    ["Architektur & Bau", "Landschaftsarchitektur", "Landschaftsarchitektur-Buero", "2-20", "~6.500", "Ja", 2, "Oefftl. Auftraggeber-Abhaengigkeit | niedrige Margen ~207k Umsatz | Klimaanpassung", "Listflix; BAK"],
    ["Architektur & Bau", "Innenarchitektur", "Innenarchitektur-Buero", "2-20", "~5.000", "Ja", 2.5, "Netzwerkbasierte Akquise | Scope Creep | Materialmanagement 100+ Muster", "Listflix; BAK"],
    ["Architektur & Bau", "Vermessung", "Vermessungs- & Geoinformationsbuero", "2-40", "~3.800", "Ja", 3.5, "Hardware-Investitionsdruck | Punktwolken-Datenmanagement | OeBVI-Nachfolge", "Listflix; BDVI"],
    ["Architektur & Bau", "Geotechnik", "Geotechnik / Baugrund-Ingenieurbuero", "2-40", "~2.500", "Ja", 2, "Saisonalitaet Feldarbeit | Laborlogistik | Altlasten-Haftung", "DGGT"],
    ["Architektur & Bau", "Projektsteuerung", "Projektsteuerung / Baumanagement-Buero", "2-60", "~6.500", "Ja", 3, "Informationssilos | Claim-Dokumentation | Personalfluktuation Bauleiter", "BAK; Koppla"],
    ["Architektur & Bau", "Stadtplanung", "Stadtplanung / Regionalplanung-Buero", "2-30", "~3.500", "Ja", 2.5, "Lange Verfahrensdauern | oefftl. Auftraggeber-Abhaengigkeit | interdisz. Koordination", "BAK; DAB"],

    # ========== 10. BILDUNG & SOZIALES ==========
    ["Bildung & Soziales", "Kita", "Private Kita / Kindergarten", "5-60", "~30.000", "Ja", 2, "Erzieher-Mangel | Elternkommunikation | Dokumentationspflichten KiBiz", "Destatis; BMFSFJ"],
    ["Bildung & Soziales", "Nachhilfeinstitut", "Nachhilfe- & Lerninstitut", "2-20", "~5.000", "Ja", 2.5, "Online-Nachhilfe-Konkurrenz | Saisonalitaet | Lehrkraft-Fluktuation", "Statista; Listflix"],
    ["Bildung & Soziales", "Sprachschule", "Private Sprachschule", "2-30", "~3.000", "Ja", 3, "KI-Translation-Disruption | Kursauslastung | Lehrkraftqualifikation", "FDSV; Listflix"],
    ["Bildung & Soziales", "Fahrschule", "Fahrschule", "2-20", "~10.000", "Ja", 2, "Fahrlehrer-Mangel | Pruefungswartezeiten | Digitalisierungsrueckstand", "MOVING; Statista"],
    ["Bildung & Soziales", "Musikschule", "Private Musikschule", "2-20", "~4.000", "Ja", 2, "Honorarlehrer-Abhaengigkeit | Raumkosten | Online-Unterricht-Shift", "VdM; Destatis"],
    ["Bildung & Soziales", "Pflegeheim", "Private Pflegeeinrichtung (stationaer)", "15-60", "~12.000", "Ja", 2, "Pflegepersonalmangel | Regulierung PpSG | Kostendruck Pflegesaetze", "Destatis; PKV"],
    ["Bildung & Soziales", "Amb. Pflegedienst", "Ambulanter Pflegedienst", "5-60", "~15.000", "Ja", 2, "Pflegekraeftemangel | Tourenplanung | MDK-Pruefung-Dokumentation", "Destatis; AOK"],
    ["Bildung & Soziales", "Jugendhilfe", "Privater Jugendhilfetraeger", "5-60", "~5.000", "Ja", 2, "Fachkraeftemangel Sozialpaed. | Jugendamt-Abhaengigkeit | Dokumentationspflichten", "Destatis; BAGljae"],
    ["Bildung & Soziales", "Bildungsakademie", "Private Bildungsakademie / VHS", "3-40", "~3.000", "Ja", 2.5, "Teilnehmermanagement | Kursplanung-Komplexitaet | Dozentengewinnung", "DIE; Destatis"],
    ["Bildung & Soziales", "Berufsbildung", "Berufsbildungstraeger (privat)", "5-60", "~8.000", "Ja", 2.5, "AZAV-Zertifizierung | Massnahmen-Abhaengigkeit BA | Teilnehmer-Dropout", "BIBB; Destatis"],
    ["Bildung & Soziales", "Sozialunternehmen", "Sozialunternehmen / gemeinnuetzige GmbH", "5-60", "~6.000", "Ja", 2, "Foerder-Abhaengigkeit | Wirkungsmessung | Ehrenamts-Koordination", "Social Reporting Standard"],
    ["Bildung & Soziales", "Sportverein-prof", "Professionalisierter Sportverein / -akademie", "3-30", "~2.000", "Ja", 2, "Mitgliederverwaltung | Trainerfluktuation | Foerderantraege", "DOSB; Landessportbuende"],
]

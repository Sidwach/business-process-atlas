#!/usr/bin/env python3
"""Spielwiesen-Definitionen Teil 1: Branchen 1-5 (je 12 Spielwiesen)"""

# Format: [Branche, Unternehmenstyp, Spielwiese, FTE-Range, Anzahl_DACH, Entscheider_GF, Digi_Grad, Pain_Points, Quelle]

SPIELWIESEN_1 = [
    # ========== 1. ENERGIE & INFRASTRUKTUR ==========
    ["Energie & Infrastruktur", "Stadtwerke", "Kleine Stadtwerke (<25.000 EW)", "5-60", "~1.100", "Ja", 2, "Regulatorik (EnWG/MaKo) | IT-Legacy | Fachkraeftemangel", "BDEW; Listflix"],
    ["Energie & Infrastruktur", "Energieversorger", "Kleine private EVU & Oekostrom-Anbieter", "2-60", "~950", "Ja", 3, "Margendruck | Kundenabwanderung | Compliance BNetzA", "BDEW; BNetzA"],
    ["Energie & Infrastruktur", "Verteilnetzbetreiber", "Kleine Strom-VNB (<10.000 Zaehlpunkte)", "3-60", "~680", "Teilw.", 2, "Smart-Meter-Rollout | Anreizregulierung | PV-Antragsflut", "BNetzA"],
    ["Energie & Infrastruktur", "Gas-Netzbetreiber", "Kleine Gas-Verteilnetzbetreiber", "2-50", "~420", "Ja", 2, "H2-Umstellung | schrumpfendes Gasgeschaeft | DVGW-Sicherheit", "BNetzA; DVGW"],
    ["Energie & Infrastruktur", "Wasserversorger", "Kommunale Wasserversorger & Zweckverbaende", "2-40", "~6.050", "Ja", 1, "Rohrnetz-Ueberalterung | manuelle Qualitaetsueberwachung | Klimawandel", "Destatis; BDEW"],
    ["Energie & Infrastruktur", "Abwasserentsorger", "Kommunale Klaeranlagen & Abwasserzweckverbaende", "2-40", "~6.650", "Ja", 1, "Energiekosten | analoge Kanaldoku | Personalmangel", "Destatis; VKU"],
    ["Energie & Infrastruktur", "Energieberater", "Energieberatungsbueros (Wohn & Gewerbe)", "1-30", "~15.500", "Ja", 3, "Foerderdschungel BAFA/KfW | zeitraubende Berichte | Terminkoordination", "BfEE; EEE-Liste"],
    ["Energie & Infrastruktur", "PV-Installateur", "PV-Installationsbetriebe & Solar-Fachbetriebe", "2-60", "~9.400", "Ja", 2, "Netzanschluss-Buerokratie | manuelle Kalkulation | Materialengpaesse", "BDSH; Listflix"],
    ["Energie & Infrastruktur", "SHK-Betrieb", "SHK-Betriebe mit Waermepumpen-Fokus", "2-50", "~18.500", "Ja", 2, "BAFA-Foerderantraege | Fachkraeftemangel | fehlende digitale Auslegung", "ZVSHK; BWP"],
    ["Energie & Infrastruktur", "Energiegenossenschaft", "Buergerenergiegenossenschaften", "1-20", "~1.330", "Ja", 2, "Mitgliederverwaltung | Mieterstrom-Abrechnung | ehrenamtl. Ueberlastung", "BMWE; DGRV"],
    ["Energie & Infrastruktur", "Waermenetzbetreiber", "Kleine Nah-/Fernwaerme-Betreiber", "2-40", "~980", "Ja", 2, "Kommunale Waermeplanung | BEW-Foerderantraege | fehlende Leittechnik", "AGFW; BDEW"],
    ["Energie & Infrastruktur", "Ladeinfrastruktur", "Kleine Charge Point Operators (CPO)", "1-30", "~2.350", "Ja", 3, "Backend-Integration OCPP | Eichrecht | Wirtschaftlichkeitsnachweis", "BNetzA"],

    # ========== 2. GESUNDHEIT ==========
    ["Gesundheit", "Hausarztpraxis", "Hausarzt- & Allgemeinmedizin-Praxen", "2-15", "~69.800", "Ja", 2, "MFA-Mangel | Buerokratielast EBM/KV | Nachfolgeproblematik", "KBV; OeAeK; FMH"],
    ["Gesundheit", "Facharztpraxis", "Niedergelassene Facharztpraxen", "3-60", "~81.500", "Ja", 3, "Komplexe Abrechnung EBM/GOAe | Wartezeiten-Mgmt | ePA/TI-Probleme", "KBV; Statista"],
    ["Gesundheit", "Zahnarztpraxis", "Zahnarztpraxen (Einzel & Gemeinschaft)", "3-30", "~52.000", "Ja", 3, "BEMA/GOZ-Abrechnung | HKP-Erstellung | Materialmanagement", "KZBV; Listflix"],
    ["Gesundheit", "Physiotherapie", "Physiotherapiepraxen", "2-20", "~42.000", "Ja", 2, "Heilmittelverordnung/Rezeptpruefung | niedrige Verguetung | Therapeutenmangel", "IFK; Destatis"],
    ["Gesundheit", "Psychotherapie", "Psychotherapeutische Praxen", "1-10", "~35.000", "Ja", 2, "Wartelisten-Mgmt | PTV-Antraege | Berichtspflichten Krankenkasse", "BPtK; KBV"],
    ["Gesundheit", "Apotheke", "Oeffentliche Apotheken", "3-20", "~21.500", "Ja", 3, "Rabattvertraege | Lieferengpaesse | E-Rezept-Umstellung", "ABDA; Listflix"],
    ["Gesundheit", "Pflegedienst", "Ambulante Pflegedienste", "5-60", "~15.400", "Ja", 2, "Pflegekraeftemangel | Tourenplanung | Dokumentationspflichten SGB XI", "Destatis; AOK"],
    ["Gesundheit", "Ergotherapie", "Ergotherapiepraxen", "2-15", "~8.500", "Ja", 2, "Heilmittelkatalog-Komplexitaet | Verordnungspruefung | niedrige Saetze", "DVE; Destatis"],
    ["Gesundheit", "Logopaedie", "Logopaedie-Praxen", "2-10", "~7.200", "Ja", 2, "Verordnungsmanagement | Therapieberichte | Kassenabrechnung", "dbl; Destatis"],
    ["Gesundheit", "Hebammenpraxis", "Hebammenpraxen & Geburtshaeuser", "2-10", "~4.500", "Ja", 1, "Haftpflichtkosten | QM-Dokumentation | Abrechnungskomplexitaet", "DHV; GKV"],
    ["Gesundheit", "Augenoptiker", "Augenoptik-Fachgeschaefte", "2-15", "~11.500", "Ja", 3, "Online-Konkurrenz | Kassenzulassung | Kundenbindung", "ZVA; Listflix"],
    ["Gesundheit", "Hoerakustiker", "Hoerakustik-Fachgeschaefte", "2-15", "~6.800", "Ja", 3, "Festbetragsregelung GKV | Nachsorge-Dokumentation | Fachkraeftemangel", "biha; Listflix"],

    # ========== 3. RECHT & STEUERN ==========
    ["Recht & Steuern", "Steuerberatung", "Steuerberatungskanzlei (klassisch)", "2-60", "~62.000", "Ja", 2.5, "Fachkraeftemangel 60% | E-Rechnungspflicht 2027 | Digitalisierungsdruck", "BStBK; Listflix"],
    ["Recht & Steuern", "Rechtsanwalt", "Rechtsanwaltskanzlei (allgemein)", "2-60", "~57.000", "Ja", 2, "Legal-Tech-Disruption | Fachkraeftemangel ReFa | beA & Digitalisierung", "BRAK; Statista"],
    ["Recht & Steuern", "WP-Kanzlei", "Wirtschaftspruefungskanzlei (klein/mittel)", "3-60", "~3.000", "Ja", 3, "WP-Berufsstand schrumpft | ISA-Regulierung | Honorardruck Big4", "WPK; Statista"],
    ["Recht & Steuern", "Notariat", "Notariatskanzlei", "2-30", "~3.800", "Ja", 2, "Nachwuchsmangel | Digitalisierung vs. Formzwang | Immobilienmarkt-Abh.", "BNotK; Listflix"],
    ["Recht & Steuern", "Patentanwalt", "Patentanwaltskanzlei / IP-Kanzlei", "2-30", "~2.000", "Ja", 3.5, "Spezialisierter Nachwuchsmangel | internat. Wettbewerb | KI-Disruption", "PAK; BDPA"],
    ["Recht & Steuern", "Insolvenzverwalter", "Insolvenz- & Restrukturierungskanzlei", "3-60", "~400", "Ja", 3, "Verfahrensexplosion +28% | StaRUG | Spezialpersonal-Mangel", "Listflix; INDat"],
    ["Recht & Steuern", "Treuhandbuero", "Treuhandbuero (Schweiz-spezifisch)", "2-30", "~5.000", "Ja", 3, "Margendruck Commoditisierung | MWST-Komplexitaet | digitaler Wandel", "EXPERTsuisse; TREUHAND|SUISSE"],
    ["Recht & Steuern", "Buchhaltungsbuero", "Lohn- & Buchhaltungsbuero (selbstaendig)", "2-15", "~10.000", "Ja", 3, "StBerG-Einschraenkungen | Margendruck Automatisierung | StB-Abhaengigkeit", "bpbb e.V.; Haufe"],
    ["Recht & Steuern", "Datenschutzberatung", "Datenschutz- & Compliance-Beratung", "2-30", "~2.000", "Ja", 4, "Regulierungsflut DSGVO/AI Act/NIS2 | Skalierbarkeit | IT-Sec-Abgrenzung", "BvD; DSN GROUP"],
    ["Recht & Steuern", "Inkasso", "Inkassounternehmen / Forderungsmanagement", "2-60", "~900", "Ja", 3.5, "Regulierung & Image | FinTech-Disruption | sinkende Margen", "Statista; Listflix"],
    ["Recht & Steuern", "Fachanwalt-Boutique", "Spezialisierte Fachanwaltskanzlei", "2-30", "~12.000", "Ja", 2, "Online-Mandantengewinnung | Spezialisierungsdruck | Legal-Tech-Commoditisierung", "BRAK; Legalhead"],
    ["Recht & Steuern", "Mediation", "Mediations- & Schlichtungskanzlei", "2-10", "~800", "Ja", 2.5, "Geringe Bekanntheit | unklare Berufsregulierung | Einkommensvolatilitaet", "mediation.de; DIS"],

    # ========== 4. IT & DIGITAL ==========
    ["IT & Digital", "IT-Systemhaus", "Regionales IT-Systemhaus", "2-60", "~3.750", "Ja", 3, "Fachkraeftemangel | Margendruck Cloud-Shift | Service-Skalierung", "Datenmarkt; Listflix"],
    ["IT & Digital", "MSP", "Managed Service Provider", "2-60", "~2.000", "Ja", 4, "Kundenbindung/Churn | Security-Haftung | Pricing-Modell", "ChannelPartner"],
    ["IT & Digital", "Digitalagentur", "Digitalagentur (Full-Service)", "2-60", "~19.000", "Ja", 4, "Sinkende Honorare -5.2% | KI-Disruption | Projektbasierte Schwankungen", "Listflix; BVDW"],
    ["IT & Digital", "Webagentur", "Webagentur / Internetagentur", "2-30", "~5.000", "Ja", 3, "Preiskampf DIY-Baukaesten | 60% Kundenunzufriedenheit | Grosskundenabhaengigkeit", "Listflix"],
    ["IT & Digital", "E-Commerce-Agentur", "E-Commerce-Agentur (Shopware/Shopify)", "2-40", "~2.500", "Ja", 4, "Plattform-Lock-in | No-Code-Abwanderung | Saisonalitaet", "Agenturtipp"],
    ["IT & Digital", "SEO/SEA-Agentur", "SEO/SEA/Performance-Marketing-Agentur", "2-30", "~6.000", "Ja", 5, "KI-Disruption SGE | ROI-Nachweis | extremer Wettbewerb", "BVDW"],
    ["IT & Digital", "IT-Security", "IT-Security / Cybersecurity-Dienstleister", "2-60", "~2.000", "Ja", 5, "Fachkraeftemangel | NIS2-Regulierung | 24/7 bei kleinem Team", "ISG; IT-Daily"],
    ["IT & Digital", "ERP-Berater", "ERP-Beratungshaus", "2-60", "~3.500", "Ja", 3, "S/4HANA-Migrationsdruck | Hersteller-Abhaengigkeit | lange Projektlaufzeiten", "Biber; ERPscout"],
    ["IT & Digital", "Software-Boutique", "Individuelle Softwareentwicklung", "2-60", "~10.000", "Ja", 4, "Nearshore-Konkurrenz | Feast-or-Famine | Projekt-zu-Produkt-Shift", "Statista; DBITS"],
    ["IT & Digital", "Cloud/DevOps", "Cloud-/DevOps-Beratung", "2-40", "~1.100", "Ja", 5, "Zertifizierungs-Hamsterrad | Hyperscaler-Abhaengigkeit | KMU-Cloud-Education", "CloudTango"],
    ["IT & Digital", "Data & BI", "Data & Analytics / BI-Beratung", "2-30", "~1.500", "Ja", 5, "KI-Hype vs. Realitaet | Datenqualitaet KMU | Nutzenquantifizierung", "Feedbax"],
    ["IT & Digital", "IT-Recruiting", "IT-Personalvermittlung / Staffing-Boutique", "2-40", "~2.750", "Ja", 3, "Schrumpfender IT-Arbeitsmarkt | Plattform-Konkurrenz | Cashflow-Risiko", "BDU"],

    # ========== 5. BERATUNG & DIENSTLEISTUNG ==========
    ["Beratung & Dienstleistung", "Managementberatung", "Managementberatung / Strategieberatung", "2-60", "~32.000", "Ja", 2.5, "Akquise-Abhaengigkeit Inhaber | Wissensmanagement | Auslastungssteuerung", "BDU"],
    ["Beratung & Dienstleistung", "Personalberatung", "Personalberatung / Executive Search", "2-40", "~3.400", "Ja", 3, "KI-Disruption Sourcing | Umsatzrueckgang -3.5% | Plattform-Wettbewerb", "BDU"],
    ["Beratung & Dienstleistung", "Business Coaching", "Business Coaching (B2B)", "1-15", "~9.500", "Ja", 2, "Marktintransparenz | Kundenakquise | Skalierung ueber 1:1 hinaus", "RAUEN; ICF"],
    ["Beratung & Dienstleistung", "Weiterbildung", "Trainings- & Weiterbildungsanbieter (B2B)", "2-60", "~22.000", "Ja", 2.5, "Digitale Transformation Angebot | hohe Marktfluktuation | Grosskundenabhaengigkeit", "DIE; Luenendonk"],
    ["Beratung & Dienstleistung", "IT-Beratung", "IT-Beratung & Systemintegration (KMU)", "2-60", "~27.000", "Ja", 4, "Fachkraeftemangel | Nearshoring-Preisdruck | Kundenabhaengigkeit 2-3 Grosskunden", "Statista"],
    ["Beratung & Dienstleistung", "Kommunikationsagentur", "PR- & Marketingberatung / Agentur", "2-60", "~70.000", "Ja", 3.5, "Margendruck Commoditisierung | Projekt-Auslastung | Talentbindung", "Listflix"],
    ["Beratung & Dienstleistung", "Finanzberatung", "Unabh. Finanz- & Versicherungsberatung", "2-30", "~35.000", "Ja", 2, "Regulierung IDD/MiFID II | Plattform-Disruption Check24 | Provisionsrueckgang", "DeltaValue"],
    ["Beratung & Dienstleistung", "OE/Change", "Organisationsentwicklung / Change / Agile", "2-30", "~4.500", "Ja", 2.5, "Agile Muedigkeit | Abgrenzung Coaching/Training | netzwerkabhaengige Akquise", "BDU; Consulting.de"],
    ["Beratung & Dienstleistung", "Uebersetzungsbuero", "Uebersetzungs- & Dolmetscherbuero", "2-20", "~8.000", "Ja", 3, "KI-Translation-Disruption | Margendruck | Spezialisierungsdruck", "BDUe; Listflix"],
    ["Beratung & Dienstleistung", "Werbeagentur", "Kreativ-/Werbeagentur (klassisch)", "2-40", "~15.000", "Ja", 3, "Digital-Shift | Pitch-Kultur frisst Marge | Freelancer-Abhaengigkeit", "GWA; ADC"],
    ["Beratung & Dienstleistung", "Eventagentur", "Event- & Messeagentur", "2-40", "~6.000", "Ja", 2.5, "Saisonalitaet | COVID-Nachwirkung hybrid | hoher Vorfinanzierungsbedarf", "FAMAB; Listflix"],
    ["Beratung & Dienstleistung", "Marktforschung", "Marktforschungsinstitut (klein)", "2-30", "~2.500", "Ja", 3.5, "DIY-Tools-Disruption | Panelqualitaet | KI-Analyse-Konkurrenz", "BVM; ADM"],
]

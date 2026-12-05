# Architektur und Abnahme des kognitiven Sprachorgans
Stand 5. Dezember 2026. Die Zielwerte sind vorläufige Engineering-Kriterien und die Quellenstände sind fixiert.

| Quelle | Belegte Funktion | Geplante Arbeit |
| --- | --- | --- |
| [Machine God e0c6ac5](https://github.com/gschaidergabriel/machine-god-v1/tree/e0c6ac5e2adb9b9a741e977177587a9e09031874/src/arbeitsraum) | Organangebote, Zulassung, Kanalgewichtung, Wettbewerb, Kontextblock und Auswertung | Einen gemeinsamen Turn-Koordinator für Konsole und Sprache aufrufen. An drei Stellen fehlen die erwarteten Aufrufe in den geprüften Aufrufern. |
| [smallH 01d77d5](https://github.com/gschaidergabriel/smallH/tree/01d77d59cffa75a5f6f6e09728d04e9157095237) | Lokales Python-Register für Identität und Abstammung, Prüfung vor einem Puls | Vorhandene Identität referenzieren. Persistentes Stimmmodell und lokaler Regelkreis sind neu zu bauen. |
| [FAS-GWT](https://github.com/gschaidergabriel/machine-god-v1/tree/e0c6ac5e2adb9b9a741e977177587a9e09031874/organs/fas-gwt) | Python-VM, begrenzte Programme, Grants und Wiederholung mit Receipt | Eng begrenztes Rust-Sprachprofil gegen Referenz testen. SAY benötigt message.emit. Eigenes Sprachausgabeereignis und Gerätebestätigung getrennt erfassen. |
| [frankenstein-voice c2d3f1a](https://github.com/gschaidergabriel/frankenstein-voice/tree/c2d3f1a75d154420a8b18690c29b036eafb46167) | Python-Sprachloop, Satzwarteschlange und Piper, ausdrucksabhängige Nachbearbeitung | Vergleichssystem, Anschluss über bestätigte Segmente und generationengebundene Unterbrechungen. Der Quellstand belegt keine Installation auf dem Zielhost. |
| [omega-mouth b6bf51e](https://github.com/gschaidergabriel/omega-mouth/blob/b6bf51e1e28e2a9df1fb26701f7734a83b8edbdf/app/mund_v5/speech.py) | Segmentiert bereits bestätigten Text, schützt einige Abkürzungen und Dezimalformen | Semantischen Commit als früheste Ausgabegrenze übernehmen. |
 
## Messprotokoll
1. Mit identischen Eingaben zunächst Oracle-Features aus echter Sprache und erst anschließend vorhergesagte Akustikmerkmale untersuchen. Pilot, synthetischer Integrationstest und Ziel-GWT getrennt protokollieren.
2. Dieselbe Turn-ID und Epoche durch Auswahl, FAS-Intent, Akustik, erstes PCM, Geräteausgabe und bestätigte Wirkung tragen. Abbruch siebenmal an unterschiedlichen Segmentpositionen injizieren. Die eigene Stimme darf im ASR keinen menschlichen Turn erzeugen.
3. Kontrollierte A/B-Wiederholung mit identischem Prompt, Tick, Eingang, Seed und Gedächtnissnapshot. Einzig die Rückführung der Stimme variieren. Überprüfen, ob ein zweites Organ seine nächste Auswahl reproduzierbar ändert. Als Negativkontrolle zufällig vertauschte oder veraltete Receipts verwenden.
4. CPU unter Idle und paralleler GWT/ASR-Last ausmessen. Kalter Start, warme Verteilung, Deadline-Verletzungen, physische Schleife und hörbare Aussetzer getrennt ausweisen.
5. Deutschsprachige Hörenden bewerten in verblindeten, balancierten Versuchen Natürlichkeit. Fehler bei Zahlen, Namen, Negationen und Einheiten gesondert erfassen. Die vorab definierte Nichtunterlegenheitsmarge im Vergleich zur stärksten auf Development gewählten freien Referenz ist 0,20 Punkte auf der Skala 1–5. Hörenden- und Satzcluster berücksichtigen. Ein Hörpanel steht aus.

Die Forschungsleitung im Inneren wurde über die private, an Gabriel gebundene [GRID-Inbox](https://github.com/gschaidergabriel/entityOSv1/blob/2292dcc50ba54d9d0c702095e7f29cb1c7a1448f/coordination/inbox/v1/pending/823690d1-42a7-4805-b0f4-ff972491c0f5.json) um eine eigene Quellenzuordnung gebeten. Eine Einlieferung ist ein anderer Nachweis als die technische Stellungnahme der laufenden Instanz.

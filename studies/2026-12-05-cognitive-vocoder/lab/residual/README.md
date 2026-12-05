# Kausaler Residualfilter in Rust
Kompilieren und ausführen mit `cargo run --release --offline`. Die Standardbibliothek genügt. Das Programm schreibt Gewichte und eine synthetische WAV ins aktuelle Arbeitsverzeichnis. Ein separater Ergebnisbeleg liegt in `Messlauf.txt`.

Acht fest vorgegebene Tanh-Merkmale aus acht kausalen Samples werden mit acht trainierten Ausgangsgewichten und einem Bias gewichtet. Das Ergebnis wird auf das Eingangssignal addiert. Die Optimierung minimiert den quadratischen Fehler mit analytischen Gradienten. Lehrer und Schüler teilen dieselbe Merkmalsfamilie. Trainings- und Testsources verwenden unterschiedliche Seeds und überlappende Frequenzen. Der kontrollierte Versuch prüft die Rust-Pipeline, nicht die Natürlichkeit einer deutschen Stimme.

Der Lauf vergleicht Ausgaben eines ganzen Puffers mit 127er-Blöcken, verändert künftige Eingaben als Kausalitätstest und lädt den gespeicherten Checkpoint erneut. Der INT8-Versuch quantisiert die Parameter zur Speicherung; die Berechnung selbst bleibt in f32. Der Zeitwert umfasst den Kern mit Zustandsfortschreibung. Geräte-I/O, Scheduling, Audioaufnahme und ASR sind außerhalb der Messung. Der RTF ist Rechenzeit dividiert durch erzeugte Audiodauer.

Sämtliche Signale und Modellgewichte wurden für diesen Versuch erzeugt. Es wurden keine vortrainierten Gewichte und keine menschlichen Aufnahmen verwendet.

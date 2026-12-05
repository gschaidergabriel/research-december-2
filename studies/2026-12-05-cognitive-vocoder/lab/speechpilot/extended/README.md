# Deutscher CPU-Resyntheseversuch mit drei Trainingsstarts

Das kleine Netz schätzt eine feinere spektrale Hüllkurve aus akustischen Oracle-Merkmalen deutscher Sprache. Der Test misst, wie viel die gelernte Verfeinerung gegenüber einer festen Interpolation am erzeugten Wellenformsignal bringt. Das Modell hat 1.176 trainierbare Gewichte und Biases. Das Verfahren wurde unabhängig von FARGAN implementiert.

## Daten und Trennung

Quelle ist Thorsten Müller (Aufnahmen), Dominik Kreutz (Audiooptimierung), *Thorsten-Voice Dataset 2022.10*, [Zenodo DOI 10.5281/zenodo.7265581](https://zenodo.org/records/7265581). Verwendet wurde das vom Anbieter als CC0-1.0 gekennzeichnete [HF-Dataset TV-44kHz-Full](https://huggingface.co/datasets/Thorsten-Voice/TV-44kHz-Full/tree/2b61b98fa8f99abd1ce1587b4bf413d6ebc217d5), Konfiguration TV-2022.10-Neutral. Ein deutscher männlicher Sprecher, vorgelesene Sätze. Aus sechs Indexbereichen ab 100, 600, 1600, 3600, 6600 und 9600 wurden je 50 Sätze benutzt. Getrennte Partitionen nach index modulo 25, ohne Überlappung nach Aufnahme-ID, WAV-Hash, PCM-Hash oder normalisiertem Transkript (NFKC, Casefolding, Wortzeichen). Alle 300 normalisierten Transkripte sind verschieden. Die frühere 44-Satz-Probe verwendet andere Indizes.

| Partition | Aufnahmen | Audio | 10-ms-Frames |
|---|---:|---:|---:|
| Training | 216 | 708,59 s | 70.859 |
| Validierung | 36 | 104,82 s | 10.482 |
| Test | 48 | 171,11 s | 17.111 |

Das Manifest erfasst HF-Zeile, Aufnahme-ID, Text, WAV-/PCM-SHA und Länge. Der Datenabruf prüft die Dataset-Revision in der Quelladresse. Die Eingangswellen sind die WAV-Ausgaben des Dataset-Viewers. FFmpeg 7.1.5 wandelt in 16-kHz-Mono-S16LE um. Reproduzierbarkeit fremder Konverter- oder Compiler-Versionen wird über SHA-Vergleich sichtbar.

## Versuch

Bei jedem 10-ms-Schritt analysiert ein zentriertes Sinusfenster von 512 Samples die Aufnahme. Die Eingaben sind acht grobe Log-Bandleistungen, log F0, eine kontinuierliche Stimmhaftigkeit und log RMS. F0 wird durch einfache Autokorrelation geschätzt. Das Ziel sind 24 feinere, auf der Mel-Skala angeordnete mittlere Bandleistungen. Je drei benachbarte Zielbänder sind für die Oracle-Eingangsbänder leistungserhaltend, mit FFT-Bin-Anzahl gewichtet, zusammengefasst. Die Aufgabe ist folglich die Spektralverfeinerung eines groben Spektrums. Eine allgemeine Rekonstruktion allein aus F0 und Lautstärke wurde nicht geprüft.

Die feste Baseline interpoliert die acht log-Bandleistungen zwischen ihren Mitten. Ein Residual-MLP mit 11 Eingängen, 32 tanh-Neuronen und 24 linearen Residuen verfeinert sie. Beide Varianten verwenden denselben deterministischen Impuls-/Rauschgenerator, dieselbe STFT-Bandskalierung und gewichtete Overlap-Add-Synthese. Das Netz wird auf die Hüllkurve trainiert. FFT, Anregung, Phasen und Rücktransformation sind fest. Gesamter Signalweg, Backprop, Adam und Inferenz stehen in Rust ohne Drittanbieter-Crates.

Pro Seed 40.000 Adam-Updates, Batch 32, Lernrate 0,002, gleicher deterministischer Batch-Sampler mit je eigenem Seed und Initialisierung. 1,28 Millionen zufällig mit Zurücklegen gezogene Frames pro Seed. Der Auswerter speichert alle 500 Schritte die Dev-MSE und das beste Modell im RAM; die beste Kopie wird anschließend auf Platte geschrieben. Seed und Checkpoint werden nach kleinstem Dev-Fehler bestimmt. Train-Modus überspringt Testaufnahmen bereits vor dem Öffnen der PCM-Datei. selection.json dokumentiert die Entscheidung vor Evaluation. Das inferenzfähige Modell enthält einschließlich Normalisierungswerten 9.584 Byte in Float64.

## Ergebnisse

Fehler in dB ist die Quadratwurzel des mittleren quadrierten Unterschieds der Bandleistungspegel. Für den PCM-Fehler wird die erzeugte Wellenform erneut analysiert. Die gepoolte Hauptzahl gewichtet jeden Frame und jedes der 24 Bänder gleich. Das Bootstrap zieht dagegen gleichgewichtet ganze Testsätze. Vergleichsbedingung für alle Seeds: Hüllkurve 6,395 dB, Wellenform 7,522 dB.

| Seed | Bester Schritt | Dev-MSE, ln-Leistung | Hüllkurve, dB | Ausgangs-PCM, dB | Mittlerer Satzgewinn, dB [95%-Intervall] |
|---|---:|---:|---:|---:|---:|
| 1357911 | 38.500 | 0,67645 | 3,629 | 5,034 | 2,447 [2,363; 2,530] |
| **2468021** | **39.500** | **0,66820** | **3,621** | **5,040** | **2,440 [2,354; 2,525]** |
| 3579137 | 39.500 | 0,67111 | 3,630 | 5,033 | 2,449 [2,367; 2,530] |

Alle 48 Sätze zeigen bei jedem Seed eine Verbesserung der PCM-Metrik. Der Mediangewinn beim vorab gewählten Seed beträgt 2,464 dB. Die 95-%-Intervalle beruhen auf 10.000 gepaarten Satz-Bootstrapwiederholungen (Perzentilmethode, Seed 482763, Satzwerte auf vier Nachkommastellen), bedingt auf Sprecher, Testmaterial und Modell. Die Seeds teilen dieselben Sätze. Die Sprachqualität wurde nicht von Hörern bewertet. Die drei WAVs illustrieren den ersten Testsatz mit 3,8 s: „Danach spaltete sich die Firma auf und ging an neue Eigentümer.“

## Ausführung und Zeitmessung

Im Ordner mit Rust 1.85.1 oder neuer, Python 3, FFmpeg und sha256sum:

```sh
sh reproduce.sh
```

Das Kommando verifiziert den Datencache oder lädt öffentliche Quelldaten, trainiert, bestimmt das Modell, wertet alle Seeds aus und vergleicht die erzeugten Artefakte mit den publizierten Hashes. Das Laden kann ohne jegliches PCM geprüft werden:

```sh
cargo run --release -- synth model.f64le heldout.features reload.wav
cmp reload.wav synthesis.wav
```

heldout.features besteht ausschließlich aus der Ausgabelänge und 11 Float64-Werten je Frame. Die enthaltene Oracle-Analyse sieht maximal 255 Samples in die Zukunft. Das Synthesefenster und die Interpolation der Anregung benötigen ebenfalls gepufferte Zukunft. Die konservative analytische Obergrenze beträgt 576 Samples (36 ms) ab extern gelieferten Features und 831 Samples (51,94 ms) ab Original-PCM. Der Code verarbeitet ganze Äußerungen; die Grenzwerte sind keine gemessenen Streaming-Latenzen.

timings.log protokolliert einen Rust-Thread auf einem virtualisierten AMD EPYC 9V74, Cargo-Release-Build, Batch 1 je Äußerung, 3 vollständige ungemessene Aufwärmrunden und 21 gemessene Wiederholungen in einem Prozess. Jede Beobachtung verarbeitet die gesamten 171,11 s über 48 Sätze mit vorbereiteten Features. Enthalten sind MLP, Synthese, Speicherallokation und Rückgabe der PCM-Vektoren. Nicht enthalten sind die Oracle-Analyse, Modellladen, WAV-I/O und ein TTS-Frontend. p50/p95 werden per nächstem Rang über die Gesamtdurchläufe berechnet. Das sind weder Per-Frame-Deadlinewerte noch Aussagen über den Zielrechner.

Der reproduzierte Cargo-Release-Lauf erreichte p50 0.30943 s (RTF 0.0018084) und p95 0.33441 s (RTF 0.0019544).

## Artefakte

- main.rs, Cargo.toml, Cargo.lock, prepare.py, run.py, reproduce.sh – Rust-Kern, Datenvorbereitung, Splitprüfung, Bootstrap und Reproduktion.
- manifest.tsv, selection.json, SHA256SUMS – Datenidentität und Modellwahl; summary.json, utterances-*.tsv – Einzel-/Gesamtergebnisse; curve-*.tsv – vollständige Validierungskurven.
- training-*.log, evaluation-*.log, timings.log – Laufprotokolle.
- model-{seed}.f64le, model.f64le, heldout.features – Checkpoints und reine Inferenzmerkmale. reference.wav, baseline.wav, synthesis.wav sind aus demselben Testsatz.

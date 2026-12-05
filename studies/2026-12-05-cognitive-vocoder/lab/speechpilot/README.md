# Deutscher Feature-zu-Wellenform-Pilot

Der trainierte Teil schätzt 24 Mel-skaliert angeordnete logarithmische Bandleistungen als Residuum über einer festen Interpolation aus acht groben Bändern. Eine Schicht mit 32 tanh-Neuronen, 1.176 trainierbare Parameter. F0, Stimmhaftigkeit und RMS sind drei weitere Eingänge. Die feste Synthese erzeugt phasenkontinuierliche Impulse und deterministisches Rauschen, passt deren STFT-Bandenergien an und rekonstruiert per gewichteter Überlappung. Der Code startet mit zufälligen Gewichten. Für das akustische Modell eines TTS, Hörqualität, FARGAN oder maschinenübergreifende Geschwindigkeit ergibt sich aus diesem Versuch kein Nachweis.

## Ursprung und Split

Thorsten Müller, Audiooptimierung Dominik Kreutz. Offizieller [Dataset-Stand](https://huggingface.co/datasets/Thorsten-Voice/TV-44kHz-Full/tree/2b61b98fa8f99abd1ce1587b4bf413d6ebc217d5), Konfiguration TV-2022.10-Neutral, erste 44 Reihen im dortigen train-Split, Veröffentlichung [Zenodo 7265581](https://zenodo.org/records/7265581). Der HF-Datensatz kennzeichnet CC0-1.0. Die heruntergeladenen WAVs sind Dataset-Viewer-Ausgaben. SHA-256 für WAV und das mit FFmpeg 7.1.5 erzeugte 16-kHz-Mono-PCM stehen je Zeile im Manifest. Eigener deterministischer zeilenbasierter Split mit 32/4/8 Sätzen, 105,21/14,46/20,97 Sekunden. Alle 44 Textstrings, IDs und PCM-Hashes verschieden. Ein Sprecher, kleine lokale Stichprobe, keine sprecherunabhängige oder Text-zu-Sprache-Evaluation.

## Reproduktion

Rust ≥1.85, Python 3 und ffmpeg. Im Ordner diesen Befehl ausführen:

```sh
sh reproduce.sh
```

Rust erledigt Analyse, Training, Dev-Auswahl, Wellenformsynthese und Testauswertung. Python lädt die Daten und steuert FFmpeg für die Abtastratenwandlung. Die Hörprobe ist auch ohne Trainingsdaten direkt ladbar:

```sh
cargo run --release -- synth model.f64le heldout.features reload.wav
cmp reload.wav synthesis.wav
```

## Messung

512 Samples (32 ms) Sinusfenster, 160 Samples Schrittweite, zentrierte Analyse mit maximal 255 zukünftigen PCM-Samples. Ein interpolierter Puls-/Rauschgenerator verwendet auch den folgenden Featureframe. Die symmetrische Analyse und überlappende spektrale Synthese benötigen gepufferte Zukunft. Ein konservatives analytisches Maximum im stationären Feature-zu-PCM-Pfad sind 576 Samples (36 ms), inklusive Oracle-Analyse maximal 831 Samples (51,94 ms). Die Implementierung verarbeitet ganze Äußerungen und misst keine Echtzeit-API-Latenz, Callback-Deadline oder TTFA. Die Oracle-Datei enthält ausschließlich 11 skalare Framewerte und die gewünschte Ausgabelänge. F0 stammt aus einfacher Autokorrelation und kann Oktavfehler enthalten.

Trainingsziel ist mittlerer quadratischer Fehler der natürlichen logarithmischen mittleren Bandleistung. Pro Optimizerschritt 32 zufällig mit Zurücklegen gezogene Trainingsframes, 4.000 Adam-Updates, Lernrate 0,002, Validierung alle 100 Schritte. Normalisierung ausschließlich aus Training. Nullpunkt der Residualschicht ergibt die Vergleichsinterpolation. Der Ausgangssynthesizer, Seed und Oracle-Features sind für beide Bedingungen identisch. Die Testmetrik ist quadratischer Fehler über Frames und 24 gleich gewichtete Bänder, Quadratwurzel mal 10/ln(10) in dB. Die PCM-Variante reanalysiert das synthetisierte Signal. Sie ist keine perzeptuelle Hörmetrik.

Das nach Dev-MSE ausgewählte Modell (Schritt 4.000) senkte auf acht gehaltenen Sätzen den gepoolten Fehler der Hüllkurve von 6,097 auf 3,641 dB, am ausgegebenen PCM von 7,333 auf 5,081 dB. Alle acht Satzpaare verbesserten sich. Referenz, Baseline und Synthese enthalten denselben vorab festgelegten Testsatz „Hallo, rief sie.“. Es wurde kein Hörtest durchgeführt. results.txt und timings.tsv enthalten Maschinenwerte, SHA256SUMS die Modell- und Audio-Hashes. Zeitmessung ein Thread auf virtualisiertem AMD EPYC 9V74, Rust 1.85.1 -C opt-level=3. Median der elf separaten Programmläufe 0,303 s Training, 0,03877 s für die 20,97 s Testaudio (RTF 0,001849). Der gemessene Syntheseabschnitt umfasst vorab berechnete Features, MLP und Wellenformsynthese inklusive Speicherallokation; Featureextraktion, WAV-I/O und TTS-Frontend sind außerhalb. Kein Realtime/Streaming-Benchmark.

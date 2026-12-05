# Externe deutsche CPU-TTS-Baseline

Neu synthetisierter neutraler Text: „Im Arbeitsraum ist ein neuer Beitrag angekommen. Möchtest du ihn hören?“

`tts_de_thorsten.wav` ist echte Text-zu-Sprache-Ausgabe der externen Piper/VITS-Pipeline mit espeak-ng und ONNX Runtime CPU. Sie wurde **nicht** mit dem eigenen Oracle-Vocoder erstellt und ist kein Ergebnis eigenen TTS-Trainings. Keine Aufnahme privater Personen oder Geräte wurde verwendet. Die Stimme ist die öffentlich freigegebene Thorsten-Voice; sie ist keine exklusive neue Stimme.

## Reproduktion

Linux x86-64 / Python 3.12: `bash reproduce.sh`. Das Skript lädt öffentliche Gewichte in `private/`, installiert exakt gelockte Python-Pakete und misst erst nach abgeschlossenem Download. Modell-SHA256 wird geprüft. Zwei ONNX intra-op Threads, ein inter-op Thread, CPUExecutionProvider, length_scale 0.85, volume 0.8, Seeds 42. Es entsteht ein frischer Prozess mit einer ersten Synthese und fünf weiteren Synthesen derselben neuen Textvorlage. RTF = Laufzeit / Audiodauer. Warm-Median ist der Median der fünf einzelnen RTFs. Cold enthält Imports, Modellladen und erste Synthese ab Python-Skripteintritt; Interpreterstart ist ausgeschlossen, Betriebssystem-Dateicache wird nicht geleert. Die WAV-Datei ist der erste warme Lauf. Stochastische Modell- und Plattformdetails können bitgenaue Wiederholung verhindern. Keine Host-/Gerätemessung; ausschließlich dieser Forschungs-Workspace.

## Herkunft und Rechte

- Gewichte, Konfiguration, Stimme: [Thorsten-Voice/Piper-Base, Revision 41fb90aa991fc17c903b7db72a450c297130811d](https://huggingface.co/Thorsten-Voice/Piper-Base/tree/41fb90aa991fc17c903b7db72a450c297130811d), `onnx/base_e961.onnx`. Autor Thorsten Müller. Die gepinnte Modellkarte widmet Modell, Checkpoints, Konfiguration, Samples und Skripte **CC0 1.0**. Sie erklärt die gesamte Daten-/Warmstartkette als ausschließlich Thorsten-eigene CC0-Aufnahmen und ausdrücklich ohne Lessac. Herkunft wird als Autorenangabe dokumentiert, nicht durch erneutes Training unabhängig bewiesen.
- Laufzeitcode: [OHF-Voice/piper1-gpl v1.4.2](https://github.com/OHF-Voice/piper1-gpl/tree/d6975e21a440c0d8b6e5fb7c41027409af13d44d), Commit `d6975e21a440c0d8b6e5fb7c41027409af13d44d`, **GPL-3.0**; installiert wurde das PyPI-Wheel piper-tts==1.4.2, kein eigener Build. ONNX Runtime ist eine separate Fremdruntime (MIT), Python nur Mess-/Aufrufwrapper. Nicht Rust-Inferenz.
- Eigener neuer Testsatz, Wrapper und Messbericht: CC0. Die erzeugte WAV darf als klar gekennzeichnetes synthetisches Forschungsbeispiel weitergegeben werden; sie ist keine authentische Aussage Thorsten Müllers. Keine fremden Laufzeitpakete oder Gewichte werden mitveröffentlicht.

## Pocket-TTS-Abklärung

Offizielle Rust-Binaries von kyutai-labs/pocket-tts v4.0.1 sind verfügbar. Der deutsche Preset `juergen` verweist auf eine Quelldatei im Pocket-TTS-Modellrepo; im verlinkten kyutai/tts-voices-Lizenzkatalog fand sich kein ausdrücklicher Eintrag für diese deutsche Stimme. Das Hauptmodell ist gated. Daher wurde dieser Kandidat nicht zur Synthese eingesetzt; dies ist **keine** Behauptung einer generellen Pocket-TTS-Unbenutzbarkeit. Für den schnell überprüfbaren Beleg wurde die explizit CC0-freigegebene Piper-Base gewählt.

## Grenzen

Kein eigener Hörtest, ASR-Transkript oder MOS wurde hier durchgeführt. Gemessen wurden WAV-Struktur, Dauer, Peak/RMS und SHA256 sowie CPU-Synthesezeit. Ein einzelner kurzer Satz ist kein Qualitätsbenchmark. Die Messung belegt einen lauffähigen deutschen Text→Audio-Pfad und dessen lokale CPU-Zeit; weder Langzeittraining noch Streaminglatenz noch Übertragbarkeit auf Nutzer-PCs.

## Zur Übergabe

Nur `README.md`, `benchmark.py`, `reproduce.sh`, `requirements.txt`, `metrics.json` und `tts_de_thorsten.wav` in den Forschungsordner übernehmen. **`private/` nicht übernehmen**: darin liegen Fremdgewichte, Binaries, Runtime und Zwischenergebnisse.

# Offline-Fachpanel für die deutsche TTS-Architektur

Zehn frei und ohne Konto abrufbare, unterschiedliche quantisierte Instruct-Checkpoints wurden lokal auf der CPU je zweimal ausgeführt. Alle 20 Prozesse endeten mit Exitcode 0 und gemessener Socket-Sperre. Gemma unterliegt eigenen Nutzungsbedingungen. Alle GGUF-Dateien wurden auf Revisions-URL, HTTP-206-Bereich, GGUF-Magic, LFS-Digest, Länge und vollständigen SHA-256 geprüft.

Vier Rollen lieferten einen teilweise brauchbaren Hinweis. Sechs lieferten keine fachlich brauchbare Antwort. Keine lieferte einen vollständigen Test samt prüfbarer Bestehensgrenze. Die Bewertung ist eine manuelle Sichtung. Bei einem Modell pro Rolle und mehreren Checkpoints aus denselben Modellfamilien ist das kein Modellranking oder Expertenkonsens.

| Rolle | GGUF-Quelle | Lizenz | Laufzeit 1 / 2 (s) | Fachbefund |
|---|---|---|---:|---|
| DSP | [granite-4.0-h-350m](https://huggingface.co/ibm-granite/granite-4.0-h-350m-GGUF/tree/ddc201ef6faff3b04a26f28055fe61cba9a8f9e7) | apache-2.0 | 2.70 / 3.41 | **teilweise**. Nennt 18 BFCC, Pitchperiode, Voicing-Stärke, 10 ms und 16 kHz. Golden-Features, framegenaue Ausrichtung und numerische Toleranz fehlen. |
| Akustik | [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/9217f5db79a29953eb74d5343926648285ec7e67) | apache-2.0 | 6.31 / 6.75 | **unbrauchbar**. Bemerkt mögliche Kopplung von Dauer, F0 und Voicing. Getrennte Interventionen und Prüfmaße für F0 oder Voicing fehlen. |
| Rust | [Qwen3-0.6B](https://huggingface.co/unsloth/Qwen3-0.6B-GGUF/tree/50968a4468ef4233ed78cd7c3de230dd1d61a56b) | apache-2.0 | 7.16 / 7.03 | **unbrauchbar**. Erster Lauf ohne Endantwort. Zweiter Lauf fordert allgemein F0- und Voicing-Referenzwerte. Golden-Tensoren, Strides, Zustandsprüfungen und Toleranzen fehlen. |
| Hörtest | [gemma-3-1b-it](https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF/tree/f9c28bcd85737ffc5aef028638d3341d49869c27) | gemma | 8.97 / 9.95 | **teilweise**. Schlägt verblindetes Zuhören mit deutschem Testtext und später randomisierte Präsentation vor. Aussprache, Natürlichkeit und Identität brauchen getrennte Kriterien und passende Referenzen. |
| Korpus | [gemma-3-270m-it](https://huggingface.co/unsloth/gemma-3-270m-it-GGUF/tree/c90975dbd40c0c7b275fefaae758c3415c906238) | gemma | 2.22 / 1.70 | **unbrauchbar**. Wiederholt die Aufgabe. Gruppensplits nach Sitzung und Sprecher sowie getrennte Nachweise für Datenlizenz und Stimmrechte fehlen. |
| Dialog | [Qwen2-0.5B-Instruct](https://huggingface.co/bartowski/Qwen2-0.5B-Instruct-GGUF/tree/a641934b5ba7a4b798fdc6aaf1138ce156ae7da1) | apache-2.0 | 4.05 / 4.09 | **unbrauchbar**. Schlägt Hörprüfung, später Pitchvergleich vor. Time-to-First-Audio, Stop-to-Silence und Prüfung veralteter Chunks fehlen. |
| ClayCode | [SmolLM2-1.7B-Instruct](https://huggingface.co/bartowski/SmolLM2-1.7B-Instruct-GGUF/tree/1f03464768bfcc0319fc50da8ff5fb20b6417ba2) | apache-2.0 | 16.33 / 9.08 | **teilweise**. Skizziert einen Request mit Text, Modell und Controls. Controls sind untypisierter String. Receipt, Status pro Control und Modell-Digest fehlen. |
| GWT | [TinyLlama-1.1B-Chat-v1.0](https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/tree/52e7645ba7c309695bec7ac98f4f005b139cf465) | apache-2.0 | 9.68 / 7.21 | **teilweise**. Simuliert eine Unterbrechung im Integrationstest. Turn-IDs, Chunk-Sequenzen, Zeitpunkte und eine prüfbare Nullgrenze für veraltete Chunks fehlen. Die 99 Prozent sind unbegründet. |
| smallH | [SmolLM2-135M-Instruct](https://huggingface.co/mradermacher/SmolLM2-135M-Instruct-GGUF/tree/34d6b157ff9fb55285116fa8524deb0d90a4982e) | apache-2.0 | 1.37 / 2.06 | **unbrauchbar**. Wiederholt Vollmodell/Fallback. CPU- und RAM-Grenzen sowie Messungen von Kalt- und Warmstart, RTF oder Unterläufen fehlen. |
| Replikation | [SmolLM2-360M-Instruct](https://huggingface.co/mradermacher/SmolLM2-360M-Instruct-GGUF/tree/f7912c3eb910fbb4ef48244e7753f4c1296c2782) | apache-2.0 | 4.05 / 4.74 | **unbrauchbar**. Nennt öffentliches Referenzaudio und Replay. Rechteprüfung, versionierte Testliste, Hashes, Runner-Version und definierter Replay-Abgleich fehlen. |

Die Laufzeiten erfassen Modellladen, Promptverarbeitung und Ausgabe. Download und vorgelagerte SHA-Prüfung sind ausgenommen. Messung auf Linux x86-64, AMD EPYC 9V74. Teilweise überlappende Aufrufe, Cache und Antwortumfang beeinflussen die Zeiten. Ein identischer Replay des DSP-Erstlaufs ergab bytegleichen Standardoutput.

Die technischen Daten, Fragen, Prüfwerte und bereinigten Befunde stehen in ergebnisse.json. Die Quellen des Architekturtexts stehen in abstract.txt.

## Reproduktion

Linux x86-64, Python ≥ 3.11, curl, tar, libseccomp.so.2, ausgehendes Netz für den Fetch und ungefähr 5 GB freier Speicher. Die beiden Inferenzbefehle laufen mit Socket-Sperre.

    ./repro.py fetch
    ./repro.py run
    ./repro.py review

Einzelne Rollen sind über optionale Namen auswählbar, etwa ./repro.py run DSP. Jeder Lauf schreibt Prompt, Zeit und Prozessausgaben lokal unter runs oder runs-review. Runde 2 verwendet eine kürzere Eingabe ohne Quellen-URLs und für Qwen3 einen Chat-Prefill mit geschlossenem Think-Tag. Die Prozessausgaben gehören zum lokalen Arbeitsprotokoll.

## A/B-Falsifikationskontrolle

Jeder Checkpoint erhielt seinen engen Prüfkontrast in beiden Reihenfolgen. Solloptionen und die strikte A/B-Auswertungsregel wurden vorab festgeschrieben. Das Decoding war frei.

Alle 20 Prozesse liefen mit Socket-Sperre. 15/20 Antworten waren formatkonform, 10/20 waren richtig, 2/10 Rollen lösten beide Reihenfolgen korrekt (Hörtest, ClayCode). In 4/10 Paaren lauteten beide Antworten A.

| Rolle | Erwartet | Antwort | Beide richtig |
|---|---|---|---|
| DSP | A / B | A / A | nein |
| Akustik | B / A | ungültig / A | nein |
| Rust | A / B | A / A | nein |
| Hörtest | B / A | B / A | ja |
| Korpus | A / B | A / A | nein |
| Dialog | B / A | A / A | nein |
| ClayCode | A / B | A / B | ja |
| GWT | B / A | ungültig / ungültig | nein |
| smallH | A / B | ungültig / ungültig | nein |
| Replikation | B / A | B / B | nein |

Zufallsreferenz bei gleichverteilten, unabhängigen Antworten sind 50 % pro Einzelentscheidung und 25 % für beide richtigen Antworten. Die tatsächlichen Paare stammen vom selben Modell. Die Solloptionen prüfen jeweils die geforderte Messgröße oder Bedingung. Die Gegenvorschläge prüfen etwas anderes oder entfernen den Prüffall. Daher prüft dieser enge Kontrast minimale Sachzuordnung, Formatbefolgung und Reihenfolgeeffekte. Die unabhängige Bewertung der freien Antworten bleibt bestehen.

Reproduktion nach dem Fetch mit ./contrast.py. Das Protokoll steht in ab-protocol.json. ab-results.json enthält die bereinigten Einzelbefunde, Zeiten und Prompt-Hashes.

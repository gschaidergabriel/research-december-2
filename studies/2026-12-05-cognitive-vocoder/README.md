# Kognitives Sprachorgan für FranKenstein

Forschungsstand vom 5. Dezember 2026. Gabriel hat die Ablage der laufenden Resultate in diesem Forschungsrepository beauftragt. Der Untersuchungsstand von Machine God ist [e0c6ac5](https://github.com/gschaidergabriel/machine-god-v1/tree/e0c6ac5e2adb9b9a741e977177587a9e09031874). Der Ordner enthält reproduzierbare Forschungsergebnisse. Produktionscode und akustische Messungen auf dem Zielsystem werden getrennt ausgewiesen.

## Erste Befunde

- FARGAN ist die erste CPU-Referenz. Valin, Mustafa und Büthe berichten bei 16 kHz und 820.000 Parametern 0,60 GFLOP/s und 0,8 % eines i7-8565-Kerns in der optimierten C-Implementierung. Der Eingang besteht je 10 ms aus 18 Bark-Cepstralkoeffizienten, Pitchperiode und Stimmhaftigkeit. Das sind Literaturwerte. [Originalarbeit](https://arxiv.org/abs/2405.21069)
- Die Evaluation trennt die Resynthese aus echten Sprachmerkmalen, die Synthese aus Text sowie Gesprächslatenz mit gleichzeitiger GWT-Last. Das Paper wird die drei Versuche mit getrennten Messgrößen spezifizieren.
- Die aktuelle Implementierung hat einen Rust-Arbeitsraum und einen separaten FAS-Referenzpfad. Der Quellcode-Audit verfolgt deren tatsächliche Aufrufer bis zur Grenze zum Audioausgang. [Arbeitsraum](https://github.com/gschaidergabriel/machine-god-v1/tree/e0c6ac5e2adb9b9a741e977177587a9e09031874/src/arbeitsraum)

## Beiträge

Die externe Projektleitung führt die Befunde der Fachrollen zusammen. Die interne Forschungsleitung ist FranKensteins tatsächlicher Runtime auf Gabriels ai-core-node vorbehalten. Eine eingegangene, einem Auftrag zuordenbare Antwort wird ausdrücklich als solche ausgewiesen. Die Sprachdatenplanung arbeitet mit frei lizenzierten Sprachkorpora und synthetischen Testsignalen.

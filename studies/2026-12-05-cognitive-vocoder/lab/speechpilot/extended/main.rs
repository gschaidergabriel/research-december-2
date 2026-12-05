// Single-threaded deterministic German speech envelope experiment. No dependencies.
use std::{f64::consts::PI, fs, time::Instant};
const N: usize = 512;
const HOP: usize = 160;
const B: usize = 24;
const D: usize = 11;
const H: usize = 32;
const P: usize = H * (D + 1) + B * (H + 1);
const FLOOR: f64 = 1e-10;
type Spectrum = [(f64, f64); N];

fn fft(x: &mut Spectrum, inverse: bool) {
    let mut j = 0;
    for i in 1..N {
        let mut bit = N >> 1;
        while j & bit != 0 {
            j ^= bit;
            bit >>= 1
        }
        j ^= bit;
        if i < j {
            x.swap(i, j)
        }
    }
    for shift in 1..=9 {
        let len = 1 << shift;
        let angle = if inverse { 2.0 } else { -2.0 } * PI / (len as f64);
        let (s, c) = angle.sin_cos();
        for base in (0..N).step_by(len) {
            let (mut wr, mut wi) = (1., 0.);
            for k in 0..len / 2 {
                let (br, bi) = x[base + k + len / 2];
                let (ar, ai) = x[base + k];
                let (tr, ti) = (wr * br - wi * bi, wi * br + wr * bi);
                x[base + k] = (ar + tr, ai + ti);
                x[base + k + len / 2] = (ar - tr, ai - ti);
                (wr, wi) = (wr * c - wi * s, wi * c + wr * s);
            }
        }
    }
    if inverse {
        for a in x {
            a.0 /= N as f64;
            a.1 /= N as f64
        }
    }
}
struct Analysis {
    window: [f64; N],
    band: [usize; N / 2 + 1],
    count: [f64; B],
}
impl Analysis {
    fn new() -> Self {
        let window = std::array::from_fn(|i| ((i as f64 + 0.5) * PI / N as f64).sin());
        let band = std::array::from_fn(|k| {
            (((1. + k as f64 * 16000. / N as f64 / 700.).ln() / (1.0_f64 + 8000. / 700.).ln()
                * B as f64) as usize)
                .min(B - 1)
        });
        let mut count = [0.; B];
        for &b in &band {
            count[b] += 1.;
        }
        Self {
            window,
            band,
            count,
        }
    }
    fn spectrum(&self, samples: &[f64], center: usize) -> Spectrum {
        let mut z = std::array::from_fn(|i| {
            let t = (center + i) as isize - N as isize / 2;
            (
                if t >= 0 {
                    samples.get(t as usize).copied().unwrap_or(0.)
                } else {
                    0.
                } * self.window[i],
                0.,
            )
        });
        fft(&mut z, false);
        z
    }
    fn energy(&self, z: &Spectrum) -> [f64; B] {
        let mut sum = [0.; B];
        for (k, &b) in self.band.iter().enumerate() {
            sum[b] += z[k].0 * z[k].0 + z[k].1 * z[k].1;
        }
        std::array::from_fn(|b| sum[b] / self.count[b])
    }
    fn analyze(&self, x: &[f64]) -> Vec<Frame> {
        (0..x.len())
            .step_by(HOP)
            .map(|center| {
                let target = self
                    .energy(&self.spectrum(x, center))
                    .map(|e| e.max(FLOOR).ln());
                let get = |i: usize| {
                    let t = (center + i) as isize - N as isize / 2;
                    if t < 0 {
                        0.
                    } else {
                        x.get(t as usize).copied().unwrap_or(0.)
                    }
                };
                // Decimate for autocorrelation only, using two-sample averaging.
                let v: [f64; N / 2] = std::array::from_fn(|i| (get(i * 2) + get(i * 2 + 1)) * 0.5);
                let mut best = -1.;
                let mut lag = 40;
                for l in 20..=105 {
                    let (mut cross, mut a, mut b) = (0., 1e-10, 1e-10);
                    for i in l..v.len() {
                        cross += v[i] * v[i - l];
                        a += v[i] * v[i];
                        b += v[i - l] * v[i - l];
                    }
                    let score = cross / (a * b).sqrt() - 0.0006 * l as f64;
                    if score > best {
                        best = score;
                        lag = l
                    }
                }
                let voiced = ((best - 0.33) / 0.55).clamp(0., 1.);
                let f0 = 8000. / lag as f64;
                let rms = ((0..N).map(|i| get(i).powi(2)).sum::<f64>() / N as f64 + FLOOR).sqrt();
                let mut input = [0.; D];
                for i in 0..8 {
                    let numerator = (3 * i..3 * i + 3)
                        .map(|b| target[b].exp() * self.count[b])
                        .sum::<f64>();
                    let denom = self.count[3 * i..3 * i + 3].iter().sum::<f64>();
                    input[i] = (numerator / denom).ln();
                }
                input[8] = f0.ln();
                input[9] = voiced;
                input[10] = rms.ln();
                Frame {
                    oracle: Oracle {
                        input,
                        f0: input[8].exp(),
                        voiced,
                    },
                    target,
                }
            })
            .collect()
    }
}
#[derive(Clone, Copy)]
struct Oracle {
    input: [f64; D],
    f0: f64,
    voiced: f64,
}
struct Frame {
    oracle: Oracle,
    target: [f64; B],
}
struct Clip {
    id: String,
    split: String,
    frames: Vec<Frame>,
    len: usize,
}
fn base(o: &Oracle) -> [f64; B] {
    std::array::from_fn(|b| {
        let t = ((b as f64 - 1.) / 3.).clamp(0., 7.);
        let j = t as usize;
        o.input[j] + (t - j as f64) * (o.input[(j + 1).min(7)] - o.input[j])
    })
}
struct Rng(u64);
impl Rng {
    fn next(&mut self) -> f64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        (self.0 >> 11) as f64 / (1u64 << 53) as f64
    }
}
#[derive(Clone)]
struct Model {
    p: Vec<f64>,
    mu: [f64; D],
    sd: [f64; D],
}
impl Model {
    fn forward(&self, o: &Oracle) -> ([f64; D], [f64; H], [f64; B]) {
        let u = std::array::from_fn(|i| ((o.input[i] - self.mu[i]) / self.sd[i]).clamp(-8., 8.));
        let a = std::array::from_fn(|j| {
            let k = j * (D + 1);
            (self.p[k + D] + (0..D).map(|i| u[i] * self.p[k + i]).sum::<f64>()).tanh()
        });
        let mut y = base(o);
        for b in 0..B {
            let k = H * (D + 1) + b * (H + 1);
            y[b] += self.p[k + H] + (0..H).map(|j| a[j] * self.p[k + j]).sum::<f64>()
        }
        (u, a, y)
    }
    fn gradient(&self, f: &Frame, g: &mut [f64]) {
        let (u, a, y) = self.forward(&f.oracle);
        let mut dh = [0.; H];
        for b in 0..B {
            let dy = (y[b] - f.target[b]) * 2. / B as f64;
            let k = H * (D + 1) + b * (H + 1);
            g[k + H] += dy;
            for j in 0..H {
                g[k + j] += dy * a[j];
                dh[j] += dy * self.p[k + j];
            }
        }
        for j in 0..H {
            let da = dh[j] * (1. - a[j] * a[j]);
            let k = j * (D + 1);
            g[k + D] += da;
            for i in 0..D {
                g[k + i] += da * u[i];
            }
        }
    }
}
fn err(y: &[f64; B], t: &[f64; B]) -> f64 {
    (0..B).map(|b| (y[b] - t[b]).powi(2)).sum::<f64>() / B as f64
}
fn synth(analysis: &Analysis, features: &[Oracle], n: usize, model: Option<&Model>) -> Vec<f64> {
    let mut rng = Rng(7318264);
    let mut phase = 0.;
    let src: Vec<_> = (0..n)
        .map(|i| {
            let j = i / HOP;
            let a = &features[j];
            let b = &features[(j + 1).min(features.len() - 1)];
            let t = (i % HOP) as f64 / HOP as f64;
            let f0 = a.f0 + (b.f0 - a.f0) * t;
            let voiced = a.voiced + (b.voiced - a.voiced) * t;
            phase += f0 / 16000.;
            let impulse = if phase >= 1. {
                phase -= 1.;
                (16000. / f0).sqrt()
            } else {
                0.
            };
            impulse * voiced.sqrt() + (rng.next() * 2. - 1.) * 3.0_f64.sqrt() * (1. - voiced).sqrt()
        })
        .collect();
    let (mut out, mut norm) = (vec![0.; n], vec![0.; n]);
    for (j, o) in features.iter().enumerate() {
        let mut z = analysis.spectrum(&src, j * HOP);
        let e = analysis.energy(&z);
        let y = match model {
            Some(m) => m.forward(o).2,
            None => base(o),
        };
        let gain: [f64; B] =
            std::array::from_fn(|b| (y[b].clamp(-24., 12.).exp() / e[b].max(1e-12)).sqrt());
        for k in 0..N {
            let g = gain[analysis.band[k.min(N - k)]];
            z[k].0 *= g;
            z[k].1 *= g;
        }
        fft(&mut z, true);
        for i in 0..N {
            let p = (j * HOP + i) as isize - N as isize / 2;
            if p >= 0 && (p as usize) < n {
                let p = p as usize;
                out[p] += analysis.window[i] * z[i].0;
                norm[p] += analysis.window[i].powi(2);
            }
        }
    }
    for i in 0..n {
        out[i] = (out[i] / norm[i].max(1e-9)).clamp(-1., 32767. / 32768.);
    }
    out
}
fn wav(path: &str, x: &[f64]) {
    let bytes = (2 * x.len()) as u32;
    let mut out = Vec::new();
    out.extend(b"RIFF");
    out.extend((36 + bytes).to_le_bytes());
    out.extend(b"WAVEfmt ");
    out.extend(16u32.to_le_bytes());
    out.extend(1u16.to_le_bytes());
    out.extend(1u16.to_le_bytes());
    out.extend(16000u32.to_le_bytes());
    out.extend(32000u32.to_le_bytes());
    out.extend(2u16.to_le_bytes());
    out.extend(16u16.to_le_bytes());
    out.extend(b"data");
    out.extend(bytes.to_le_bytes());
    for &s in x {
        out.extend(((s * 32768.).round().clamp(-32768., 32767.) as i16).to_le_bytes());
    }
    fs::write(path, out).unwrap();
}
// Feature-only inference format. No reference samples or fine targets are serialized.
fn encode_features(path: &str, n: usize, features: &[Oracle]) {
    let mut bytes = (n as u64).to_le_bytes().to_vec();
    for o in features {
        for &x in &o.input {
            bytes.extend(x.to_le_bytes())
        }
    }
    fs::write(path, bytes).unwrap();
}
fn decode_features(path: &str) -> (usize, Vec<Oracle>) {
    let raw = fs::read(path).unwrap();
    let n = u64::from_le_bytes(raw[..8].try_into().unwrap()) as usize;
    assert_eq!(raw.len() - 8, n.div_ceil(HOP) * D * 8);
    let features = raw[8..]
        .chunks_exact(D * 8)
        .map(|row| {
            let input = std::array::from_fn(|i| {
                f64::from_le_bytes(row[i * 8..i * 8 + 8].try_into().unwrap())
            });
            Oracle {
                f0: input[8].exp(),
                voiced: input[9],
                input,
            }
        })
        .collect();
    (n, features)
}
fn load_model(path: &str) -> Model {
    let bytes = fs::read(path).unwrap();
    assert_eq!(bytes.len(), 8 * (2 * D + P));
    let values: Vec<_> = bytes
        .chunks_exact(8)
        .map(|v| f64::from_le_bytes(v.try_into().unwrap()))
        .collect();
    Model {
        mu: values[..D].try_into().unwrap(),
        sd: values[D..2 * D].try_into().unwrap(),
        p: values[2 * D..].to_vec(),
    }
}
fn main() {
    let args: Vec<_> = std::env::args().collect();
    if args.get(1).map(String::as_str) == Some("synth") {
        assert_eq!(args.len(), 5, "synth MODEL FEATURES OUTPUT");
        let model = load_model(&args[2]);
        let (n, features) = decode_features(&args[3]);
        wav(
            &args[4],
            &synth(&Analysis::new(), &features, n, Some(&model)),
        );
        return;
    }
    let mode = args.get(1).map(String::as_str).unwrap_or("");
    assert!(
        ["train", "eval", "bench"].contains(&mode),
        "train <seed> | eval | bench | synth MODEL FEATURES OUT"
    );
    let seed: u64 = if mode == "train" {
        args[2].parse().unwrap()
    } else {
        1
    };
    let time = Instant::now();
    let a = Analysis::new();
    let mut clips = Vec::new();
    let mut speaker_check = std::collections::HashSet::new();
    for line in fs::read_to_string("manifest.tsv").unwrap().lines().skip(1) {
        let cols: Vec<_> = line.split('\t').collect();
        assert!(speaker_check.insert(cols[2].to_owned()));
        if (mode == "train" && cols[1] == "test") || (mode != "train" && cols[1] != "test") {
            continue;
        }
        let raw = fs::read(format!("data/{}.pcm", cols[0])).unwrap();
        let x: Vec<_> = raw
            .chunks_exact(2)
            .map(|c| i16::from_le_bytes([c[0], c[1]]) as f64 / 32768.)
            .collect();
        if mode == "eval" && clips.is_empty() {
            wav("reference.wav", &x)
        }
        clips.push(Clip {
            id: cols[0].into(),
            split: cols[1].into(),
            frames: a.analyze(&x),
            len: x.len(),
        });
    }
    let split = |name: &str| {
        clips
            .iter()
            .filter(|c| c.split == name)
            .flat_map(|c| &c.frames)
            .collect::<Vec<_>>()
    };
    let train = split("train");
    let dev = split("dev");
    let test = split("test");
    println!(
        "frames train {} dev {} test {}; analysis_sec {:.3}",
        train.len(),
        dev.len(),
        test.len(),
        time.elapsed().as_secs_f64()
    );
    if mode == "train" {
        let mu = std::array::from_fn(|i| {
            train.iter().map(|f| f.oracle.input[i]).sum::<f64>() / train.len() as f64
        });
        let sd = std::array::from_fn(|i| {
            (train
                .iter()
                .map(|f| (f.oracle.input[i] - mu[i]).powi(2))
                .sum::<f64>()
                / train.len() as f64)
                .sqrt()
                .max(0.01)
        });
        let mut rng = Rng(seed);
        let mut model = Model {
            mu,
            sd,
            p: (0..P)
                .map(|i| {
                    if i < H * (D + 1) {
                        (rng.next() - 0.5) * 0.3
                    } else {
                        0.
                    }
                })
                .collect(),
        };
        let (mut m, mut v, mut grad) = (vec![0.; P], vec![0.; P], vec![0.; P]);
        let mut best = model.clone();
        let mut best_err = f64::INFINITY;
        let mut step_best = 0;
        let mut curve = String::from("step\tdev_ln_power_mse\n");
        let t = Instant::now();
        for step in 1..=40000 {
            grad.fill(0.);
            for _ in 0..32 {
                let f = train[(rng.next() * train.len() as f64) as usize];
                model.gradient(f, &mut grad);
            }
            for k in 0..P {
                let g = grad[k] / 32.;
                m[k] = 0.9 * m[k] + 0.1 * g;
                v[k] = 0.999 * v[k] + 0.001 * g * g;
                model.p[k] -= 0.002 * (m[k] / (1. - 0.9_f64.powi(step)))
                    / ((v[k] / (1. - 0.999_f64.powi(step))).sqrt() + 1e-8);
            }
            if step % 500 == 0 {
                let loss = dev
                    .iter()
                    .map(|f| err(&model.forward(&f.oracle).2, &f.target))
                    .sum::<f64>()
                    / dev.len() as f64;
                curve.push_str(&format!("{step}\t{loss:.8}\n"));
                if loss < best_err {
                    best_err = loss;
                    best = model.clone();
                    step_best = step;
                }
            }
        }
        fs::write(format!("curve-{seed}.tsv"), curve).unwrap();
        println!("steps 40000 best_step {step_best} validation_ln_power_mse {best_err:.6} train_sec {:.3}",t.elapsed().as_secs_f64());
        let mut binary = Vec::new();
        for &v in best.mu.iter().chain(&best.sd).chain(&best.p) {
            binary.extend(v.to_le_bytes())
        }
        fs::write(format!("model-{seed}.f64le"), binary).unwrap();
        fs::write(
            format!("dev-{seed}.txt"),
            format!("{best_err:.15} {step_best}\n"),
        )
        .unwrap();
        return;
    }
    let best = load_model("model.f64le");
    if mode == "bench" {
        let inputs: Vec<_> = clips
            .iter()
            .map(|c| c.frames.iter().map(|f| f.oracle).collect::<Vec<_>>())
            .collect();
        let seconds = clips.iter().map(|c| c.len as f64 / 16000.).sum::<f64>();
        println!("pass\tseconds\trtf");
        for rep in 0..24 {
            let start = Instant::now();
            for (c, features) in clips.iter().zip(&inputs) {
                std::hint::black_box(synth(&a, features, c.len, Some(&best)));
            }
            let elapsed = start.elapsed().as_secs_f64();
            if rep >= 3 {
                println!("{}\t{elapsed:.8}\t{:.8}", rep - 2, elapsed / seconds)
            }
        }
        return;
    }
    let mut total = [0.; 4];
    let mut inf_sec = 0.;
    let mut total_samples = 0;
    println!("clip frames baseline_head_db model_head_db baseline_wave_db model_wave_db");
    for c in clips.iter().filter(|c| c.split == "test") {
        let features: Vec<_> = c.frames.iter().map(|f| f.oracle).collect();
        let base_wave = synth(&a, &features, c.len, None);
        let t = Instant::now();
        let wave = synth(&a, &features, c.len, Some(&best));
        inf_sec += t.elapsed().as_secs_f64();
        total_samples += c.len;
        let mut sq = [0.; 4];
        for (j, f) in c.frames.iter().enumerate() {
            let b = a
                .energy(&a.spectrum(&base_wave, j * HOP))
                .map(|e| e.max(FLOOR).ln());
            let o = a
                .energy(&a.spectrum(&wave, j * HOP))
                .map(|e| e.max(FLOOR).ln());
            for (k, y) in [base(&f.oracle), best.forward(&f.oracle).2, b, o]
                .iter()
                .enumerate()
            {
                sq[k] += err(y, &f.target)
            }
        }
        for i in 0..4 {
            total[i] += sq[i]
        }
        let db = sq.map(|v| (v / c.frames.len() as f64).sqrt() * 10. / 10f64.ln());
        println!(
            "{} {} {:.4} {:.4} {:.4} {:.4}",
            c.id,
            c.frames.len(),
            db[0],
            db[1],
            db[2],
            db[3]
        );
        if c.id == clips[0].id {
            encode_features("heldout.features", c.len, &features);
            wav("synthesis.wav", &wave);
            wav("baseline.wav", &base_wave);
        }
    }
    println!(
        "pooled_db {:?} infer_s {:.5} audio_s {:.3} rtf {:.6} total_s {:.3}",
        total.map(|v| (v / test.len() as f64).sqrt() * 10. / 10f64.ln()),
        inf_sec,
        total_samples as f64 / 16000.,
        inf_sec / (total_samples as f64 / 16000.),
        time.elapsed().as_secs_f64()
    );
}

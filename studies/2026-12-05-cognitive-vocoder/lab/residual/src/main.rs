use std::{
    f32::consts::PI,
    fs,
    hint::black_box,
    io::{self, Write},
    time::Instant,
};

// A deliberately tiny causal neural residual: 8 fixed nonlinear causal features,
// 8 trainable output weights, and one trainable bias.  No external weights/data.
const H: usize = 8;
const HISTORY: usize = 8;
const SR: usize = 16000;
const TRUE_W: [f32; H] = [0.18, -0.12, 0.09, 0.07, -0.05, 0.11, 0.06, -0.08];
#[derive(Clone)]
struct Model {
    w: [f32; H],
    b: f32,
}
#[derive(Clone)]
struct State {
    x: [f32; HISTORY],
}
impl State {
    fn new() -> Self {
        Self { x: [0.; HISTORY] }
    }
}
fn features(x: &[f32; HISTORY]) -> [f32; H] {
    let mut f = [0.; H];
    for j in 0..H {
        let a = x[j];
        let b = x[(j + 1) % HISTORY];
        f[j] = (1.4 * a - 0.45 * b).tanh();
    }
    f
}
impl Model {
    fn zero() -> Self {
        Self { w: [0.; H], b: 0. }
    }
    fn step(&self, state: &mut State, x: f32) -> f32 {
        state.x.copy_within(0..HISTORY - 1, 1);
        state.x[0] = x;
        let f = features(&state.x);
        x + self.b + self.w.iter().zip(f).map(|(w, v)| w * v).sum::<f32>()
    }
    fn run(&self, samples: &[f32], chunk: usize) -> Vec<f32> {
        let mut state = State::new();
        let mut result = Vec::with_capacity(samples.len());
        for part in samples.chunks(chunk) {
            for &x in part {
                result.push(self.step(&mut state, x));
            }
        }
        result
    }
    fn save(&self, path: &str) -> io::Result<()> {
        let mut s = format!("CAUSAL_RESIDUAL_V1 {}\n", H);
        s.push_str(&format!("{:.9}\n", self.b));
        for w in self.w {
            s.push_str(&format!("{:.9}\n", w));
        }
        fs::write(path, s)
    }
    fn load(path: &str) -> io::Result<Self> {
        let s = fs::read_to_string(path)?;
        let mut lines = s.lines();
        if lines.next() != Some("CAUSAL_RESIDUAL_V1 8") {
            return Err(io::Error::new(
                io::ErrorKind::InvalidData,
                "checkpoint header",
            ));
        }
        let mut parse = || -> io::Result<f32> {
            lines
                .next()
                .ok_or_else(|| io::Error::new(io::ErrorKind::InvalidData, "missing weight"))?
                .parse()
                .map_err(|_| io::Error::new(io::ErrorKind::InvalidData, "invalid weight"))
        };
        let b = parse()?;
        let mut w = [0.; H];
        for v in &mut w {
            *v = parse()?;
        }
        if !b.is_finite() || w.iter().any(|x| !x.is_finite()) || lines.next().is_some() {
            return Err(io::Error::new(
                io::ErrorKind::InvalidData,
                "invalid checkpoint",
            ));
        }
        Ok(Self { w, b })
    }
    // Symmetric INT8 storage; computation remains f32 after dequantization.
    fn quantized(&self) -> (Self, f32, [i8; H + 1]) {
        let max = self.w.iter().fold(self.b.abs(), |a, &v| a.max(v.abs()));
        let scale = if max == 0. { 1. } else { max / 127. };
        let mut q = [0i8; H + 1];
        for (i, &w) in self.w.iter().enumerate() {
            q[i] = (w / scale).round().clamp(-127., 127.) as i8;
        }
        q[H] = (self.b / scale).round().clamp(-127., 127.) as i8;
        let mut m = Self::zero();
        for (i, w) in m.w.iter_mut().enumerate() {
            *w = q[i] as f32 * scale;
        }
        m.b = q[H] as f32 * scale;
        (m, scale, q)
    }
}
struct Rng(u64);
impl Rng {
    fn next(&mut self) -> f32 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        ((self.0 >> 40) as f32 / (1u32 << 24) as f32) * 2. - 1.
    }
}
fn source(seed: u64, n: usize) -> Vec<f32> {
    let mut r = Rng(seed);
    let mut phase = 0f32;
    let mut smooth = 0f32;
    (0..n)
        .map(|i| {
            // Alternating oscillator and noise segments; no speech or outside content.
            let freq = 95. + ((i / 4800) % 7) as f32 * 29. + 9. * ((i as f32) * 0.0007).sin();
            phase += 2. * PI * freq / SR as f32;
            if phase > 2. * PI {
                phase -= 2. * PI;
            }
            let noise = r.next();
            smooth = 0.72 * smooth + 0.28 * noise;
            if (i / 4000) % 2 == 0 {
                0.45 * phase.sin() + 0.12 * (2. * phase).sin() + 0.03 * noise
            } else {
                0.42 * smooth + 0.12 * noise
            }
        })
        .collect()
}
fn target(x: &[f32]) -> Vec<f32> {
    Model {
        w: TRUE_W,
        b: 0.012,
    }
    .run(x, x.len().max(1))
}
fn mse(a: &[f32], b: &[f32]) -> f64 {
    a.iter()
        .zip(b)
        .map(|(&x, &y)| {
            let d = (x - y) as f64;
            d * d
        })
        .sum::<f64>()
        / a.len() as f64
}
fn train(x: &[f32], y: &[f32], epochs: usize) -> Model {
    let mut m = Model::zero();
    // Batch gradient for mean squared error; state resets at each epoch.
    for _ in 0..epochs {
        let mut s = State::new();
        let mut dw = [0f64; H];
        let mut db = 0f64;
        for (&v, &truth) in x.iter().zip(y) {
            s.x.copy_within(0..HISTORY - 1, 1);
            s.x[0] = v;
            let f = features(&s.x);
            let pred = v + m.b + m.w.iter().zip(f).map(|(a, b)| a * b).sum::<f32>();
            let d = (pred - truth) as f64;
            db += d;
            for j in 0..H {
                dw[j] += d * f[j] as f64;
            }
        }
        let factor = 2.0 / x.len() as f64 * 0.28;
        m.b -= (factor * db) as f32;
        for j in 0..H {
            m.w[j] -= (factor * dw[j]) as f32;
        }
    }
    m
}
fn wav(path: &str, x: &[f32]) -> io::Result<()> {
    let mut f = fs::File::create(path)?;
    let size = (x.len() * 2) as u32;
    f.write_all(b"RIFF")?;
    f.write_all(&(36 + size).to_le_bytes())?;
    f.write_all(b"WAVEfmt ")?;
    f.write_all(&16u32.to_le_bytes())?;
    f.write_all(&1u16.to_le_bytes())?;
    f.write_all(&1u16.to_le_bytes())?;
    f.write_all(&(SR as u32).to_le_bytes())?;
    f.write_all(&((SR * 2) as u32).to_le_bytes())?;
    f.write_all(&2u16.to_le_bytes())?;
    f.write_all(&16u16.to_le_bytes())?;
    f.write_all(b"data")?;
    f.write_all(&size.to_le_bytes())?;
    for &v in x {
        f.write_all(&((v.clamp(-1., 1.) * 32767.) as i16).to_le_bytes())?;
    }
    Ok(())
}
fn main() -> io::Result<()> {
    let wall = Instant::now();
    let x = source(0x123456789, SR * 4);
    let y = target(&x);
    let test = source(0x987654321, SR * 2);
    let gold = target(&test);
    let start = Instant::now();
    let m = train(&x, &y, 180);
    let train_time = start.elapsed();
    m.save("checkpoint.txt")?;
    let loaded = Model::load("checkpoint.txt")?;
    let output = loaded.run(&test, test.len());
    let streamed = loaded.run(&test, 127);
    let diff = output
        .iter()
        .zip(&streamed)
        .map(|(a, b)| (a - b).abs())
        .fold(0f32, f32::max);
    assert_eq!(diff, 0.);
    assert_eq!(loaded.w, m.w);
    assert_eq!(loaded.b, m.b);
    let (q, scale, bytes) = loaded.quantized();
    let qout = q.run(&test, 127);
    let qmax = output
        .iter()
        .zip(&qout)
        .map(|(a, b)| (a - b).abs())
        .fold(0f32, f32::max);
    let mut altered = test.clone();
    let cut = 10000;
    for x in &mut altered[cut..] {
        *x = -*x;
    }
    let changed = loaded.run(&altered, 127);
    assert_eq!(&output[..cut], &changed[..cut]);
    wav("synthetic-output.wav", &output)?;
    let bench = Instant::now();
    let mut checksum = 0f32;
    let reps = 100;
    for _ in 0..reps {
        let mut state = State::new();
        for &v in &test {
            checksum += black_box(loaded.step(&mut state, black_box(v)));
        }
    }
    let secs = bench.elapsed().as_secs_f64();
    let audio_secs = (test.len() * reps) as f64 / SR as f64;
    println!(
        "sample_rate={} train_samples={} heldout_samples={} epochs=180 train_seconds={:.6}",
        SR,
        x.len(),
        test.len(),
        train_time.as_secs_f64()
    );
    println!("architecture=fixed_tanh_8x8_causal_features_plus_8_trainable_weights_and_bias");
    println!("train_baseline_mse={:.9} train_model_mse={:.9} heldout_baseline_mse={:.9} heldout_model_mse={:.9}",mse(&x,&y),mse(&loaded.run(&x,127),&y),mse(&test,&gold),mse(&output,&gold));
    println!("chunk_size=127 offline_chunk_max_abs={:.9} causal_prefix_test=pass checkpoint_roundtrip=exact",diff);
    println!("int8_parameter_scale={:.9} quantized_params={:?} heldout_int8storage_mse={:.9} float_vs_dequantized_max_abs={:.9}",scale,bytes,mse(&qout,&gold),qmax);
    println!("benchmark_samples={} benchmark_compute_seconds={:.6} audio_seconds={:.3} rtf={:.6} checksum={:.6} total_seconds={:.6}",test.len()*reps,secs,audio_secs,secs/audio_secs,black_box(checksum),wall.elapsed().as_secs_f64());
    Ok(())
}

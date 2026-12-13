# Negative feedback in a two-stage BJT amplifier

**Electronics II Laboratory · Experiment 04 · Sharif University of Technology**  
Mohammad Mahdi Shamsaei

At 10 kHz, connecting the 10 kΩ feedback resistor reduces simulated gain from 2,173 to 191 V/V. The upper cutoff rises from 0.440 to 5.129 MHz, and the maximum output at 1% total harmonic distortion increases from 1.78 to 5.99 Vpp. The bench tests examine both 220 Ω and 10 kΩ feedback.

[Handout](docs/handout.pdf) · [Pre-lab](docs/prelab.pdf) · [Lab report](docs/report.pdf) · [Calculation notes](docs/prelab-calculations.pdf) · [Earlier pre-lab](docs/prelab-earlier.pdf)

[Reproduction](#reproduction) · [Raw data](#simulation-data) · [Complete file index](FILES.md)

| Circuit from the handout | Circuit used in the report |
| :--- | :--- |
| ![Circuit from the handout](docs/figures/handout-425.png) | ![Circuit used in the report](report/figures/circuit.png) |

## Circuit and analysis

Two 2N3904 common-emitter stages run from 12 V. Each stage inverts, so a rise in output drives the first emitter up through Rf and reduces the first base–emitter voltage. This is voltage sampling at the output with series mixing at the input. The amplifier has a single-ended input, so the pre-lab does not assign a common-mode rejection ratio.

| Function | Components in the pre-lab |
| :--- | :--- |
| Source and input coupling | 50 Ω source, C4 = 10 µF |
| Base dividers | Q1 uses 120 kΩ and 22 kΩ, Q2 uses 100 kΩ and 18 kΩ |
| Collector loads | R1 = 5.6 kΩ, R4 = 2.2 kΩ |
| Emitter networks | Q1 uses 47 Ω plus 1 kΩ, Q2 uses 470 Ω |
| AC bypass | C1 and C2 are 220 µF each. The 47 Ω resistor remains active at midband. |
| Interstage and output coupling | C3 and C5 are 22 µF each |

Hand calculations assume transistor current gain 100, thermal voltage 25 mV, base–emitter drop 0.7 V, Early voltage 100 V and saturation voltage 0.2 V. Open the capacitors for DC bias. For the small-signal model use gm = IC / VT, rπ = β / gm and ro ≈ VA / IC.

## Bias and operating-point checks

C3 isolates the DC bias networks. C5 blocks the collector DC level from the feedback network. The last plot below uses the operating-point sweep saved in LTspice. Each collector–emitter voltage stays effectively constant across the nine resistance settings.

| Open-loop bias circuit | Operating point without Rf |
| :--- | :--- |
| ![Open-loop bias circuit](prelab/images/OL-OP-Circuit.png) | ![Operating point without Rf](prelab/images/OL-OP-Simulation.png) |

| Closed-loop bias circuit | Operating point with Rf |
| :--- | :--- |
| ![Closed-loop bias circuit](prelab/images/FB-OP-Circuit.png) | ![Operating point with Rf](prelab/images/FB-OP-Simulation.png) |

![Collector–emitter voltages reconstructed from the LTspice feedback-resistance sweep.](analysis/bias.svg)

*Collector–emitter voltages reconstructed from the LTspice feedback-resistance sweep.*

### Bench bias

| Device | Simulated base (V) | Bench base (V) | Simulated VCE (V) | Bench VCE (V) | Simulated IC (mA) | Bench IC (mA) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Q1 | 1.686 | 1.766 | 5.500 | 5.04 | 0.976 | 1.055 |
| Q2 | 1.560 | 1.620 | 6.984 | 6.67 | 1.875 | 1.977 |

The report infers collector currents from 5.91 V / 5.6 kΩ and 4.35 V / 2.2 kΩ. Larger measured currents increase the collector resistor drops. This is consistent with the smaller measured VCE. Device and resistor tolerances are possible contributors.

| Q1 base | Q1 collector to emitter | Drop across 5.6 kΩ |
| :--- | :--- | :--- |
| ![Q1 base](report/figures/q1-base.jpg) | ![Q1 collector to emitter](report/figures/q1-vce.jpg) | ![Drop across 5.6 kΩ](report/figures/q1-collector-resistor.jpg) |

| Q2 base | Q2 collector to emitter | Drop across 2.2 kΩ |
| :--- | :--- | :--- |
| ![Q2 base](report/figures/q2-base.jpg) | ![Q2 collector to emitter](report/figures/q2-vce.jpg) | ![Drop across 2.2 kΩ](report/figures/q2-collector-resistor.jpg) |

## AC gain, impedance and bandwidth

The table uses the [ngspice numerical results](verification/results.json) supplied with the pre-lab. The adjacent captures record the corresponding LTspice tests. Gain is measured from the source unless the row specifies the base. The −3 dB frequencies refer to the passband of each configuration.

| Quantity | Open loop | Rf = 10 kΩ |
| :--- | ---: | ---: |
| Gain at 10 kHz (V/V) | 2,172.98 | 190.58 |
| Gain from Q1 base (V/V) | 2,192.95 | 191.22 |
| Phase at 10 kHz | −1.155° | −0.019° |
| Input resistance | 5.443 kΩ | 14.798 kΩ |
| Output resistance | 2,117.5 Ω | 185.15 Ω |
| Lower cutoff | 21.84 Hz | 16.28 Hz |
| Upper cutoff | 0.440 MHz | 5.129 MHz |
| Input at 1% THD | 0.412 mV peak | 15.94 mV peak |
| Output at 1% THD | 1.784 Vpp | 5.991 Vpp |

The [loaded open-loop calculation](verification/loaded_open_loop.json) gives 1,800.10 V/V and a 518.3 kHz upper corner. In that test the forward path sees the loading introduced by the feedback network. Using the unloaded gain in the loop expression would overestimate the return ratio.

| Open-loop AC circuit | Open-loop frequency response |
| :--- | :--- |
| ![Open-loop AC circuit](prelab/images/01-OpenLoop-AC.png) | ![Open-loop frequency response](prelab/images/01-OpenLoop-AC-Simulation.png) |

| Closed-loop AC circuit | Closed-loop frequency response |
| :--- | :--- |
| ![Closed-loop AC circuit](prelab/images/02-Feedback-AC.png) | ![Closed-loop frequency response](prelab/images/02-Feedback-AC-Simulation.png) |

| Open-loop input test | Input impedance without feedback |
| :--- | :--- |
| ![Open-loop input test](prelab/images/OL-RIN-Circuit.png) | ![Input impedance without feedback](prelab/images/OL-RIN-Simulation.png) |

| Closed-loop input test | Input impedance with feedback |
| :--- | :--- |
| ![Closed-loop input test](prelab/images/FB-RIN-Circuit.png) | ![Input impedance with feedback](prelab/images/FB-RIN-Simulation.png) |

| Open-loop output injection | Output impedance without feedback |
| :--- | :--- |
| ![Open-loop output injection](prelab/images/OL-ROUT-Circuit.png) | ![Output impedance without feedback](prelab/images/OL-ROUT-Simulation.png) |

| Closed-loop output injection | Output impedance with feedback |
| :--- | :--- |
| ![Closed-loop output injection](prelab/images/FB-ROUT-Circuit.png) | ![Output impedance with feedback](prelab/images/FB-ROUT-Simulation.png) |

### Bench impedance tests

For nearly in-phase readings across a series resistor Rx, estimate the unknown resistance as Rx × Vafter / (Vbefore − Vafter). The open-loop ratio of about 0.44 gives 0.79 Rx. With 10 kΩ feedback, 376/420 gives 8.55 Rx. An absolute input resistance also requires the actual series resistor in each test.

| Input divider · open loop | Input divider · 10 kΩ feedback |
| :--- | :--- |
| ![Input divider · open loop](report/figures/input-open-loop.jpg) | ![Input divider · 10 kΩ feedback](report/figures/input-10k.jpg) |

For an output test, ground the signal input for AC and inject through 180 Ω. Assigning the 336 and 84 mVpp readings to the source-side and amplifier-side nodes gives 60 Ω. The expected open-loop ratio is about 0.92, far above 84/336. The photo leaves the probe locations and load uncertain, so 60 Ω cannot establish the open-loop value.

| Output test traces | Output injection through 180 Ω |
| :--- | :--- |
| ![Output test traces](report/figures/output-test.jpg) | ![Output injection through 180 Ω](report/figures/output-series-180.jpg) |

## Transient response and swing

At midband the hand estimate gives about 3.97 V of upward collector headroom and 6.98 V downward. The smaller value limits a symmetric sine. Distortion begins well before the largest possible rail-to-rail excursion. See the [open-loop sweep](verification/OL_swing.csv) and [feedback sweep](verification/FB_swing.csv) for the numerical 1% criterion.

| Open-loop transient circuit | Input waveform | Output waveform |
| :--- | :--- | :--- |
| ![Open-loop transient circuit](prelab/images/OL-TRAN-Circuit.png) | ![Input waveform](prelab/images/OL-TRAN-Simulation-VIN.png) | ![Output waveform](prelab/images/OL-TRAN-Simulation-VOUT.png) |

| Feedback transient circuit | Input waveform | Output waveform |
| :--- | :--- | :--- |
| ![Feedback transient circuit](prelab/images/FB-TRAN-Circuit.png) | ![Input waveform](prelab/images/FB-TRAN-Simulation-VIN.png) | ![Output waveform](prelab/images/FB-TRAN-Simulation-VOUT.png) |

| Open-loop swing circuit | Open-loop amplitude sweep |
| :--- | :--- |
| ![Open-loop swing circuit](prelab/images/OL-SWING-Circuit.png) | ![Open-loop amplitude sweep](prelab/images/OL-SWING-Simulation.png) |

| Feedback swing circuit | Feedback amplitude sweep |
| :--- | :--- |
| ![Feedback swing circuit](prelab/images/FB-SWING-Circuit.png) | ![Feedback amplitude sweep](prelab/images/FB-SWING-Simulation.png) |

| Bench · open-loop gain | Bench · overdriven open loop |
| :--- | :--- |
| ![Bench · open-loop gain](report/figures/open-loop-gain.jpg) | ![Bench · overdriven open loop](report/figures/open-loop-swing.jpg) |

The bench gain capture uses 20 mV/div at the input and 5 V/div at the output. The overdriven trace spans about 10–11 Vpp with flattened peaks. A valid linear-gain measurement requires both traces in their undistorted range.

## Choosing the feedback resistor

At midband, βf ≈ 47 / (Rf + 47) with resistances in ohms. The first emitter sees 47 Ω in parallel with Rf. The second collector sees the parallel combination of 2.2 kΩ, ro2 and (Rf + 47 Ω). With loaded forward gain A, the loop gain is T = βf A. The closed-loop gain estimate is A / (1 + T) times the input divider factor Rin / (Rin + 50 Ω).

| Report calculation | Feedback fraction | Loop gain | Gain (V/V) | Rin (kΩ) | Rout (Ω) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 220 Ω | 0.1760 | 46.84 | 5.546 | 17.56 | 4.96 |
| 10 kΩ | 0.004678 | 8.17 | 189.80 | 14.60 | 190.65 |

### Bench checks with the two resistors

| 220 Ω · small drive | 220 Ω · distorted output at 3.20 Vpp |
| :--- | :--- |
| ![220 Ω · small drive](report/figures/gain-feedback-220.jpg) | ![220 Ω · distorted output at 3.20 Vpp](report/figures/swing-feedback-220.jpg) |

The small-drive output looks roughly sinusoidal with 220 Ω. The capture lacks a simultaneous calibrated input amplitude. The higher-drive 3.20 Vpp reading includes distortion and high-frequency components. The bench data therefore leave the 1% distortion threshold for this resistor undetermined.

| 10 kΩ · clipped gain test | 10 kΩ · output test with 180 Ω series resistor |
| :--- | :--- |
| ![10 kΩ · clipped gain test](report/figures/gain-feedback-10k.jpg) | ![10 kΩ · output test with 180 Ω series resistor](report/figures/output-feedback-10k-series-180.jpg) |

At 10 kΩ, 10.1 Vpp / 126 mVpp gives an apparent gain of 80.2. The linear estimate of 189.8 V/V would require a 23.9 Vpp output from a 12 V supply. Clipping explains why the photographed ratio is low.

The second photograph gives 180 × 158 / (352 − 158) = 146.6 Ω if the reference channel is just before the external resistor. If 352 mVpp is the generator's unloaded voltage, include its internal 50 Ω and obtain 187.3 Ω. The difference is large enough that probe placement should be recorded with the measurement.

### Stability and step response

The [resistance sweep](verification/rf_sweep.csv) shows how a lower Rf increases feedback. As gain falls and the passband expands, the high-frequency phase margin shrinks. The square-wave test checks for overshoot and ringing. The smallest resistances push the model well beyond the frequency range covered by the bench evidence.

| Rf | Gain at 10 kHz | Rin (kΩ) | Rout (Ω) | High-frequency phase margin |
| ---: | ---: | ---: | ---: | ---: |
| 47 kΩ | 674.55 | 10.44 | 656.90 | 118.16° |
| 22 kΩ | 378.54 | 12.73 | 368.37 | 102.46° |
| 10 kΩ | 190.58 | 14.80 | 185.15 | 94.23° |
| 4.7 kΩ | 94.42 | 16.13 | 91.42 | 88.55° |
| 2.2 kΩ | 45.75 | 16.91 | 43.98 | 82.13° |
| 1 kΩ | 21.56 | 17.32 | 20.41 | 73.21° |
| 470 Ω | 10.71 | 17.51 | 9.82 | 63.54° |
| 100 Ω | 3.07 | 17.65 | 2.37 | 48.22° |
| 10 Ω | 1.20 | 17.68 | 0.55 | 21.42° |

| Feedback sweep circuit | Gain versus frequency | Input impedance versus frequency |
| :--- | :--- | :--- |
| ![Feedback sweep circuit](prelab/images/FB-RF-SWEEP-Circuit.png) | ![Gain versus frequency](prelab/images/FB-RF-SWEEP-GAIN-Simulation.png) | ![Input impedance versus frequency](prelab/images/FB-RF-SWEEP-RIN-Simulation.png) |

| Output test for swept Rf | Output impedance family |
| :--- | :--- |
| ![Output test for swept Rf](prelab/images/FB-ROUT-RF-SWEEP-Circuit.png) | ![Output impedance family](prelab/images/FB-ROUT-RF-SWEEP-Simulation.png) |

| Loop injection circuit | Loop response |
| :--- | :--- |
| ![Loop injection circuit](prelab/images/FB-LOOP-GAIN-Circuit.png) | ![Loop response](prelab/images/FB-LOOP-GAIN-Simulation.png) |

| Square-wave input circuit | Transient response across the sweep |
| :--- | :--- |
| ![Square-wave input circuit](prelab/images/FB-RF-SQUARE-Circuit.png) | ![Transient response across the sweep](prelab/images/FB-RF-SQUARE-Simulation.png) |

## Supply sensitivity

Reducing the [supply](verification/supply.csv) from 12 V to 6 V reduces open-loop gain from 2,173 to 605 V/V and closed-loop gain from 191 to 149 V/V. At 4 V the two values fall to 23.74 and 17.86 V/V. Feedback loses effectiveness when the forward stage loses gain and voltage headroom.

![Gain versus feedback resistance at left and supply sensitivity at right. Both plots use the numerical verification tables.](analysis/feedback-sweeps.svg)

*Gain versus feedback resistance at left and supply sensitivity at right. Both plots use the numerical verification tables.*

| Open-loop DC supply sweep | Bias changes without feedback |
| :--- | :--- |
| ![Open-loop DC supply sweep](prelab/images/OL-OP-VCC-SWEEP-Circuit.png) | ![Bias changes without feedback](prelab/images/OL-OP-VCC-SWEEP-Simulation.png) |

| Feedback DC supply sweep | Bias changes with feedback |
| :--- | :--- |
| ![Feedback DC supply sweep](prelab/images/FB-OP-VCC-SWEEP-Circuit.png) | ![Bias changes with feedback](prelab/images/FB-OP-VCC-SWEEP-Simulation.png) |

| Open-loop response test | Gain at different supplies |
| :--- | :--- |
| ![Open-loop response test](prelab/images/OL-VCC-Circuit.png) | ![Gain at different supplies](prelab/images/OL-VCC-Simulation.png) |

| Feedback response test | Closed-loop gain at different supplies |
| :--- | :--- |
| ![Feedback response test](prelab/images/FB-VCC-Circuit.png) | ![Closed-loop gain at different supplies](prelab/images/FB-VCC-Simulation.png) |

## Noise

Integrating the [open-loop](verification/OL_Noise.csv) and [closed-loop](verification/FB_Noise.csv) spectra from 20 Hz to 20 kHz gives 464.0 and 40.67 µV RMS at the output. Both input-referred values are about 0.214 µV RMS. The reduction in output noise tracks the reduction in gain. Feedback alone gives almost no improvement in the equivalent noise referred to this source.

| Open-loop noise circuit | Input-referred noise | Output noise |
| :--- | :--- | :--- |
| ![Open-loop noise circuit](prelab/images/OL-NOISE-Circuit.png) | ![Input-referred noise](prelab/images/OL-NOISE-Simulation-inoise.png) | ![Output noise](prelab/images/OL-NOISE-Simulation-onoise.png) |

| Closed-loop noise circuit | Input-referred noise | Output noise |
| :--- | :--- | :--- |
| ![Closed-loop noise circuit](prelab/images/FB-NOISE-Circuit.png) | ![Input-referred noise](prelab/images/FB-NOISE-Simulation-inoise.png) | ![Output noise](prelab/images/FB-NOISE-Simulation-onoise.png) |

## Reproduction

1. Keep the 24 schematic and netlist pairs in [LTspice](LTspice) beside the [symbols](LTspice/symbols) and [transistor model](LTspice/2N3904_Edu.lib). Start with [open loop](LTspice/01_OpenLoop_AC.asc), [feedback](LTspice/02_Feedback_AC.asc) and [loaded open loop](LTspice/03_LoadedOpenLoop_MIDBAND.asc).
2. Run OP before AC. Use RIN and ROUT for port tests, TRAN and SWING for waveforms, RF and LOOP for stability, VCC for supply sensitivity and NOISE for noise spectra. See the [circuit manifest](LTspice/manifest.json), [connectivity check](verification/ASC_Connectivity_Check.json) and [hand calculations](verification/hand_calculations.json).
3. Restore the data below. Install NumPy and Matplotlib with `python -m pip install numpy matplotlib` and run [plot_feedback.py](plot_feedback.py) with `python plot_feedback.py` to regenerate the two additional plots.
4. Compile the [pre-lab source](prelab/Lab4_PreReport_Shamsaei.tex) and [bench report](report/report.tex) with XeLaTeX twice in their respective directories. The linked PDFs provide the prepared versions.

See the [measurement status table](MEASUREMENTS.md) for LTspice commands that returned no scalar result. The original logs and waveforms are retained for comparison. The tables above identify which readings came from other analyses.

## Simulation data

The [data directory](data) contains 58 files in lossless archives. From the repository root, use Python 3.9 or later.

```bash
python restore.py --check
python restore.py
```

The first command verifies the archives against the [SHA-256 manifest](data/extracted.sha256) in memory. The second restores the files beside their matching circuits or numerical results. It stops before overwriting a different local file. Open a restored `.raw` in LTspice and select a node or branch current. The companion `.op.raw` records the operating point.

Leave the numbered ZIP parts together. The restoration script joins them in order and checks the contents before extraction.

The PDFs retain the Persian explanations. The galleries include the original captures and figures extracted from the documents. Publication copies omit student numbers and personal file paths. The lab handout credits Abolfazl Rajaiyan and Soheil Moradi.

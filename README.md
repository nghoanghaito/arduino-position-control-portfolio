# Digital position control of a motor-driven lever arm

At a target angle of 188°, adding measured-disturbance feedforward to PI control reduced mean absolute tracking error **from 9.39° to 5.71° (39.16%)** in two 10-second trials with sinusoidal disturbance.

![Angle over time for PI alone and PI with feedforward](results/disturbance-comparison.png)

## Experiment

I tested discrete-time controllers on an Arduino Uno in the System Theory II laboratory at RWTH Aachen University. Python logged the measurements over USB serial. I used a proportional gain sweep to estimate the onset of sustained oscillation and selected initial gains using Ziegler–Nichols tuning.

With the tested gains, PI gave the lowest mean absolute error without injected disturbance. I kept its gains fixed (Kp = 1.0125, Ki = 4.710) for the disturbance trials. The feedforward term subtracts the measured disturbance from the command before applying the actuator limits of ±10 and rounding.

| Test at 188° | Mean absolute error |
| --- | ---: |
| P | 1.10° |
| PI | 0.51° |
| PID | 1.67° |
| PI under disturbance | 9.39° |
| PI with feedforward under disturbance | 5.71° |

![Recorded angles for P, PI and PID controllers](results/controller-comparison.png)

## Reading the results

The traces show the recorded startup response. For each run, the analysis retains the first record per sample index and averages the absolute difference between measured angle and target from 1 to 10 seconds inclusive. The percentage reduction uses the unrounded means. Feedforward reduced the oscillation amplitude, although periodic error remained. Each condition was tested once, so the comparison does not establish repeatability.

## Reproduce the analysis

Use Python 3.11 and run these commands from the repository root. No hardware connection is needed.

```sh
python -m pip install -r requirements.txt
python analysis/analyze_measurements.py
```

The script reads the [five recordings](data/) and regenerates both figures and the [metrics table](results/metrics.csv). It resolves paths relative to the script.

## Controller implementation

The [C++ module and desktop tests](firmware/) illustrate the control law independently of the laboratory hardware. The recordings come from the original experiment. The standalone reconstruction has only been tested on a desktop and omits the original acquisition and motor interface.

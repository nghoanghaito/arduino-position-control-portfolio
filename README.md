# Digital position control of a motor-driven lever arm

I programmed an Arduino Uno to hold a servo-driven lever arm at **188°**. I compared P, PI and PID controllers, then tested whether measuring the disturbance could help the arm stay closer to its target.

![My Arduino Uno, servo and lever arm alongside two measured traces. With feedforward, the mean absolute tracking error fell from 9.39° to 5.71°.](arduino-overview.png)

In two 10-second trials with the same sinusoidal disturbance, feedforward reduced mean absolute tracking error **from 9.39° to 5.71° (39.16%)**. The figure shows the 1–10 s evaluation window. [View both full recordings including startup](results/disturbance-comparison.png).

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

The plots in [results](results/) include the startup response. For each run, the analysis retains the first record per sample index and averages the absolute difference between measured angle and target from 1 to 10 seconds inclusive. The percentage reduction uses the unrounded means. Feedforward reduced the oscillation amplitude, although periodic error remained. Each condition was tested once, so the comparison does not establish repeatability.

## Reproduce the analysis

Use Python 3.11 and run these commands from the repository root. No hardware connection is needed.

```sh
python -m pip install -r requirements.txt
python analysis/analyze_measurements.py
```

The script reads the [five recordings](data/) and regenerates both figures and the [metrics table](results/metrics.csv). It resolves paths relative to the script.

## Controller implementation

The [C++ module and desktop tests](firmware/) illustrate the control law independently of the laboratory hardware. The recordings come from the original experiment. The standalone reconstruction has only been tested on a desktop and omits the original acquisition and motor interface.

# Lever-arm recordings

The target was 188 degrees in all five laboratory runs. The files p.csv, pi.csv and pid.csv compare feedback controllers without injected disturbance. The files pi_disturbed.csv and pi_feedforward.csv compare PI alone and PI with measured disturbance compensation under sinusoidal disturbance.

Each row contains the original sample index, elapsed seconds, measured angle in degrees, controller command and recorded disturbance in actuator units. Only the first row for each sample index is retained. The disturbance column reflects logging time. It may differ from the value available when computing a command.

For each run, average abs(188 - position_deg) over 1 through 10 seconds inclusive. Compare the two disturbed runs using unrounded means. Each condition has one trial. These measurements came from the laboratory setup, not the standalone C++ reconstruction.

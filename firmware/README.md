# Lever-arm position controller

This standalone C++11 reconstruction computes one discrete control command.
It uses an estimated 11.014 ms sampling interval, a bias of −2 actuator
units and limits of ±10. The output is rounded to the nearest integer.
The controller expects finite inputs and a bounded error sum maintained
by the caller. It does not implement sensor acquisition, anti-windup,
motor drivers or timing.

For a 188° target, use the signed difference between the target and the
measured angle in the local operating range. For PI control use
`lever::Gains pi{1.0125f, 4.710f, 0, 0};`. Set the fourth gain to 1
to subtract the available disturbance before saturation. Time-align sensor
and actuator samples before using recorded data for replay.

## Desktop checks

From the firmware directory, run the following with a C++11 compiler.

```sh
g++ -std=c++11 -Wall -Wextra controller.cpp tests/check.cpp -o check
./check
```

The tests use synthetic inputs. They exit silently on success. The experimental
results were obtained with the original laboratory setup. This reconstruction
has not been tested on the physical lever arm.

#pragma once
#include <stdint.h>

namespace lever {
struct Gains {
    float kp, ki, kd, feedforward;
};

// The caller owns the sample history. Use zero ki and kd for P, zero kd for PI.
struct Sample {
    float errorDeg;
    float sumErrorDeg;    // Unweighted sum through the current sample
    float deltaErrorDeg;  // Current error minus previous error
    float disturbance;   // Available at command time, in actuator units
};

int16_t command(const Gains& gains, const Sample& sample);
}

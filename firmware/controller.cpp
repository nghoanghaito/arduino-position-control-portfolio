#include "controller.h"
#include <math.h>

namespace lever {
int16_t command(const Gains& gains, const Sample& s) {
    constexpr float periodSec = 0.011014f;
    constexpr float bias = -2.0f;
    constexpr int16_t limit = 10;

    const float feedback = gains.kp * s.errorDeg
                         + gains.ki * (periodSec * s.sumErrorDeg)
                         + gains.kd * (s.deltaErrorDeg / periodSec);
    const float request = bias + feedback - gains.feedforward * s.disturbance;
    if (request >= limit) return limit;
    if (request <= -limit) return -limit;
    return static_cast<int16_t>(roundf(request));
}
}

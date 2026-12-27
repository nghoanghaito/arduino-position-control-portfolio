#include "../controller.h"
#include <cassert>

int main() {
    using namespace lever;
    const Gains p{1.125f, 0, 0, 0};
    const Gains pi{1.0125f, 4.710f, 0, 0};
    const Gains compensated{pi.kp, pi.ki, 0, 1};
    const Gains pid{1.35f, 10.425f, 0.0437f, 0};
    assert(command(p, {0, 100, 1, 5}) == -2);
    assert(command(p, {4, 0, 0, 0}) == 3);
    assert(command(p, {-4, 0, 0, 0}) == -7);
    assert(command(pi, {0, 100, 0, 0}) == 3);
    assert(command(pid, {0, 0, 1, 0}) == 2);
    assert(command(pi, {8, 145, 1, 8}) == 10);
    assert(command(compensated, {8, 145, 1, 8}) == 6);
    assert(command(compensated, {-20, 0, 0, 2}) == -10);
}

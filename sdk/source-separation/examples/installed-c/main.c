// SPDX-License-Identifier: MIT
#include <ostf_hpss.h>

int main(void)
{
    const float input[] = {0.25f};
    float harmonic[] = {0.0f};
    float percussive[] = {0.0f};
    if (ostf_hpss_v1(input, 1, 1, 48000, harmonic, percussive) != 0) {
        return 1;
    }
    const float sum = harmonic[0] + percussive[0];
    return !(sum >= 0.24999f && sum <= 0.25001f);
}

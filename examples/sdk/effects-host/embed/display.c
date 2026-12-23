// SPDX-License-Identifier: MIT
#include <duck_display.h>
#include <stdio.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"display line %d\n",__LINE__); return 1; } } while (0)

int main(void) {
    duck_display *d=NULL;
    CHECK(!duck_display_create(&d));
    duck_window w={0};
    duck_meter r={0};
    CHECK(!duck_display_take(d,&w));
    CHECK(duck_display_publish(d,&r)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    r=(duck_meter){1,.125f,.125f,{2,0},{.25f,0}};
    CHECK(!duck_display_publish(d,&r));
    r=(duck_meter){65536,1,1,{0,1},{0,1}};
    // A single short peak must survive even a very long consumer pause.
    for (unsigned i=0;i<65536;++i) CHECK(!duck_display_publish(d,&r));
    CHECK(duck_display_take(d,&w));
    CHECK(w.frames==UINT64_C(4294967297) && w.blocks==65537);
    CHECK(w.minimum_gain==.125f && w.final_gain==1);
    CHECK(w.input_peak[0]==2 && w.input_peak[1]==1);
    CHECK(w.output_peak[0]==.25f && w.output_peak[1]==1);
    CHECK(!duck_display_take(d,&w) && w.blocks==65537);
    CHECK(!duck_display_publish(d,&r) && duck_display_take(d,&w));
    CHECK(w.blocks==1 && w.minimum_gain==1 && w.input_peak[0]==0);
    CHECK(!duck_display_publish(d,&r));
    duck_display_reset(d);
    CHECK(!duck_display_take(d,&w));
    CHECK(!duck_display_publish(d,&r) && duck_display_take(d,&w) && w.blocks==1);
    duck_display_destroy(d);
    return 0;
}

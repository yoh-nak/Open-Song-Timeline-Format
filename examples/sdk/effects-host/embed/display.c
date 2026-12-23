// SPDX-License-Identifier: MIT
#include <duck_display.h>
#include <stdio.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"display line %d\n",__LINE__); return 1; } } while (0)

static int restore_check(duck_display *d, unsigned hz) {
    duck_insert *fx=NULL;
    const portable_dsp_c_compressor_settings cfg={0,2,0,0,0,0};
    CHECK(!duck_create_metered(hz,32,&cfg,1,&fx));
    uint8_t state[DUCK_SETTINGS_BYTES];
    CHECK(!duck_save_settings(fx,state,sizeof state));
    float audio[2]={4,0};
    duck_meter r;
    duck_window w;
    CHECK(!duck_process_interleaved(fx,audio,1,2,NULL,0,0,NULL,0));
    CHECK(!duck_read_meter(fx,&r) && !duck_display_publish(d,&r));
    // Only notify a transport change after a successful restore.
    state[0]^=1;
    int32_t rc=duck_restore_stopped(fx,state,sizeof state);
    if (!rc) duck_display_begin_segment(d);
    CHECK(rc==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(duck_display_take(d,&w) && !w.segment && w.minimum_gain==.5f);
    CHECK(!duck_display_publish(d,&r));
    state[0]^=1;
    rc=duck_restore_stopped(fx,state,sizeof state);
    if (!rc) duck_display_begin_segment(d);
    CHECK(!rc && duck_display_take(d,&w) && w.segment==1 && !w.blocks);
    audio[0]=.125f;
    CHECK(!duck_process_interleaved(fx,audio,1,2,NULL,0,0,NULL,0));
    CHECK(!duck_read_meter(fx,&r) && !duck_display_publish(d,&r));
    CHECK(duck_display_take(d,&w) && w.segment==1 && w.minimum_gain==1 &&
          w.frames==1 && w.input_peak[0]==.125f && w.output_peak[0]==.125f);
    duck_destroy(fx);
    duck_display_reset(d);
    return 0;
}

int main(void) {
    duck_display *d=NULL;
    CHECK(!duck_display_create(&d));
    CHECK(!restore_check(d,44100) && !restore_check(d,48000));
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
    // Seek while a high peak is pending. No new audio has arrived yet.
    CHECK(!duck_display_publish(d,&r));
    duck_display_begin_segment(d);
    CHECK(duck_display_take(d,&w) && w.segment==1 && !w.frames && !w.blocks);
    CHECK(w.minimum_gain==1 && w.final_gain==1 && !w.input_peak[1] && !w.output_peak[1]);
    CHECK(!duck_display_take(d,&w));
    // A second seek and new audio before the display tick coalesce.
    CHECK(!duck_display_publish(d,&r));
    duck_display_begin_segment(d);
    duck_display_begin_segment(d);
    r=(duck_meter){17,.75f,1,{.5f,0},{.25f,0}};
    CHECK(!duck_display_publish(d,&r) && duck_display_take(d,&w));
    CHECK(w.segment==3 && w.frames==17 && w.blocks==1);
    CHECK(w.minimum_gain==.75f && w.input_peak[0]==.5f && !w.input_peak[1]);
    CHECK(!duck_display_publish(d,&r) && duck_display_take(d,&w) && w.segment==3);
    duck_display_reset(d);
    CHECK(!duck_display_publish(d,&r) && duck_display_take(d,&w) && !w.segment);
    duck_display_destroy(d);
    return 0;
}

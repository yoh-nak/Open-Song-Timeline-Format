// SPDX-License-Identifier: MIT
// A fixed 32-voice saw chord. Time only the 128-frame DLL call.
#include "synth.h"
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>

static int compare(const void *a, const void *b) {
    double x=*(const double *)a, y=*(const double *)b;
    return (x>y)-(x<y);
}

int main(void) {
    LARGE_INTEGER hz, start, end;
    if (!QueryPerformanceFrequency(&hz)) return 1;
    for (int base=48; base<=112; base+=64) {
        ostf_synth *s=ostf_synth_create(48000,32);
        if (!s) return 1;
        synth_event notes[32];
        for (int i=0;i<32;i++)
            notes[i]=(synth_event){0,(uint8_t)(144+i%16),(uint8_t)(base+i%16),80,0};
        float l[128],r[128];
        double times[501];
        for (int i=-20;i<501;i++) {
            QueryPerformanceCounter(&start);
            int status=ostf_synth_process(s,l,r,128,notes,i==-20 ? 32 : 0);
            QueryPerformanceCounter(&end);
            if (status) return 1;
            if (i>=0) times[i]=1.e6*(end.QuadPart-start.QuadPart)/hz.QuadPart;
        }
        qsort(times,501,sizeof(double),compare);
        printf("%d %.3f %.3f\n",base,times[250],times[475]);
        ostf_synth_destroy(s);
    }
    return 0;
}

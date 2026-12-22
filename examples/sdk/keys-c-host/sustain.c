/* C11 consumer. Sustained playback against the installed Keys DLL. */
#define _CRT_SECURE_NO_WARNINGS
#include "keys_render.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#define COBJMACROS
#include <windows.h>
#include <avrt.h>
#include <mmdeviceapi.h>
#include <audioclient.h>
#include <ks.h>
#include <ksmedia.h>
#endif

#define CHECK(x) do { if (!(x)) { fprintf(stderr,"line %d: %s\n",__LINE__,#x); return 1; } } while (0)

static ostf_keys_event score[240];
static float reference[72000*2];
enum { frames=72000*12 };
static float expected[2][frames],actual[2][frames];
static ostf_keys *keys;
static keys_player player;

static int prepare(void) {
    unsigned char state[65536];
    FILE *f=fopen("keys.state","rb");
    CHECK(f);
    size_t bytes=fread(state,1,sizeof state,f);
    CHECK(bytes && bytes<sizeof state && !ferror(f));
    fclose(f);
    CHECK(ostf_keys_abi()==OSTF_KEYS_ABI);
    CHECK(ostf_keys_create(48000,512,state,(uint32_t)bytes,&keys)==OSTF_KEYS_OK);
    f=fopen("keys.events","rb");
    CHECK(f);
    char header[80];
    CHECK(fgets(header,sizeof header,f) && !strcmp(header,"KeysEvents 1 48000 72000\n"));
    for (unsigned i=0;i<20;i++) {
        unsigned at,t,s,a,b;
        CHECK(fscanf(f,"%u%u%u%u%u",&at,&t,&s,&a,&b)==5);
        CHECK(at<72000 && (!i || at>=score[i-1].frame) && t<3 && s>=128 && s<240 && a<128 && b<128);
        score[i]=(ostf_keys_event){at,(uint8_t)t,{(uint8_t)s,(uint8_t)a,(uint8_t)b}};
    }
    CHECK(fscanf(f," %c",header)==EOF);
    fclose(f);
    f=fopen("original.f32","rb");
    CHECK(f && fread(reference,1,sizeof reference,f)==sizeof reference && fgetc(f)==EOF);
    fclose(f);
    return 0;
}

static int compare(void) {
    CHECK(player.position==frames && player.next==240);
    for (uint32_t i=0;i<frames;i++)
        CHECK(expected[0][i]==actual[0][i] && expected[1][i]==actual[1][i]);
    return 0;
}

static int control(void) {
    for (unsigned k=1;k<12;k++) for (unsigned i=0;i<20;i++) {
        score[20*k+i]=score[i];
        score[20*k+i].frame+=72000*k;
    }
    /* Independent scheduler: rebase each event on a 127-frame grid. */
    CHECK(!ostf_keys_start(keys));
    unsigned next=0;
    for (unsigned at=0;at<frames;at+=127) {
        unsigned n=frames-at<127 ? frames-at : 127;
        ostf_keys_event events[64];
        unsigned used=0;
        while (next<240 && score[next].frame<at+n) {
            CHECK(used<64);
            events[used]=score[next++];
            events[used++].frame-=at;
        }
        CHECK(!ostf_keys_process(keys,expected[0]+at,expected[1]+at,n,events,used));
    }
    CHECK(next==240);
    for (unsigned i=0;i<72000;i++)
        CHECK(expected[0][i]==reference[2*i] && expected[1][i]==reference[2*i+1]);
    CHECK(!ostf_keys_stop(keys));
    const unsigned widths[]={1,511,512,513,960,1024,4096};
    CHECK(!player_start(&player,keys,512,score,240));
    for (unsigned j=0;player.position<frames;j++) {
        unsigned at=player.position,n=widths[j%7];
        if (n>frames-at) n=frames-at;
        CHECK(!player_render(&player,actual[0]+at,actual[1]+at,n));
    }
    CHECK(!compare() && !ostf_keys_stop(keys));
    return 0;
}

#ifdef _WIN32
#define HR(x) do { HRESULT hr_=(x); if (FAILED(hr_)) { \
    fprintf(stderr,"line %d HRESULT %08lx\n",__LINE__,(unsigned long)hr_); goto cleanup; } } while (0)
static int live(unsigned width, unsigned queue_ms, int compare_queues) {
    IMMDeviceEnumerator *devices=NULL;
    IMMDevice *device=NULL;
    IAudioClient *client=NULL;
    IAudioRenderClient *sink=NULL;
    WAVEFORMATEX *fmt=NULL;
    HANDLE ready=NULL,task=NULL;
    DWORD task_index=0;
    UINT32 capacity=0,queued=0;
    int result=1,started=0;
    unsigned blocks=0;
    LARGE_INTEGER hz,begin,end;
    struct Sample { unsigned queued,remaining,events; LONGLONG wait,dsp,transfer,interval; ULONG64 cycles; };
    static struct Sample trace[frames/480];
    LONGLONG waited=0,previous=0;
    /* C has no __uuidof. These are the interface IDs in the Windows SDK. */
    GUID enumeratorClass,enumeratorId,clientId,sinkId;
    HR(CLSIDFromString(L"{BCDE0395-E52F-467C-8E3D-C4579291692E}",&enumeratorClass));
    HR(CLSIDFromString(L"{A95664D2-9614-4F35-A746-DE8DB63617E6}",&enumeratorId));
    HR(CLSIDFromString(L"{1CB9AD4C-DBFA-4C32-B178-C2F568A703B2}",&clientId));
    HR(CLSIDFromString(L"{F294ACFC-3146-4483-A7BF-ADDCA7C260E2}",&sinkId));
    HR(CoCreateInstance(&enumeratorClass,NULL,CLSCTX_ALL,&enumeratorId,(void**)&devices));
    HR(IMMDeviceEnumerator_GetDefaultAudioEndpoint(devices,eRender,eConsole,&device));
    HR(IMMDevice_Activate(device,&clientId,CLSCTX_ALL,NULL,(void**)&client));
    HR(IAudioClient_GetMixFormat(client,&fmt));
    if (fmt->nSamplesPerSec!=48000 || fmt->nChannels!=2 || fmt->wBitsPerSample!=32 ||
        fmt->nBlockAlign!=8 || !(fmt->wFormatTag==WAVE_FORMAT_IEEE_FLOAT ||
        (fmt->wFormatTag==WAVE_FORMAT_EXTENSIBLE && fmt->cbSize>=22 &&
         IsEqualGUID(&((WAVEFORMATEXTENSIBLE*)fmt)->SubFormat,&KSDATAFORMAT_SUBTYPE_IEEE_FLOAT)))) {
        fputs("requires 48 kHz stereo float32\n",stderr); goto cleanup;
    }
    HR(IAudioClient_Initialize(client,AUDCLNT_SHAREMODE_SHARED,AUDCLNT_STREAMFLAGS_EVENTCALLBACK,
                                10000LL*queue_ms,0,fmt,NULL));
    HR(IAudioClient_GetBufferSize(client,&capacity));
    ready=CreateEventW(NULL,FALSE,FALSE,NULL);
    if (!ready || capacity<width || !QueryPerformanceFrequency(&hz)) goto cleanup;
    HR(IAudioClient_SetEventHandle(client,ready));
    HR(IAudioClient_GetService(client,&sinkId,(void**)&sink));
    if (compare_queues && capacity!=48*queue_ms) {
        fputs("endpoint did not grant requested queue size\n",stderr);
        goto cleanup;
    }
    if (player_start(&player,keys,512,score,240)) goto cleanup;
    memset(actual,0,sizeof actual);
    if (compare_queues==2) {
        task=AvSetMmThreadCharacteristicsW(L"Audio",&task_index);
        if (!task) { fprintf(stderr,"MMCSS Audio failed: %lu\n",GetLastError()); goto cleanup; }
    }
    const ULONGLONG deadline=GetTickCount64()+60000;
    while (player.position<frames) {
        if (GetTickCount64()>deadline) goto cleanup;
        HR(IAudioClient_GetCurrentPadding(client,&queued));
        if (queued>capacity) goto cleanup;
        if (capacity-queued<width) {
            if (!started) { HR(IAudioClient_Start(client)); started=1; }
            QueryPerformanceCounter(&begin);
            if (WaitForSingleObject(ready,1000)!=WAIT_OBJECT_0) goto cleanup;
            QueryPerformanceCounter(&end);
            waited+=end.QuadPart-begin.QuadPart;
            continue;
        }
        unsigned at=player.position,next=player.next;
        ULONG64 c0,c1;
        if (!QueryThreadCycleTime(GetCurrentThread(),&c0)) goto cleanup;
        QueryPerformanceCounter(&begin);
        if (player_render(&player,actual[0]+at,actual[1]+at,width)) goto cleanup;
        QueryPerformanceCounter(&end);
        if (!QueryThreadCycleTime(GetCurrentThread(),&c1) || c1<c0) goto cleanup;
        UINT32 remaining;
        HR(IAudioClient_GetCurrentPadding(client,&remaining));
        BYTE *data=NULL;
        LARGE_INTEGER acquired,submitted;
        QueryPerformanceCounter(&acquired);
        HR(IAudioRenderClient_GetBuffer(sink,width,&data));
        for (unsigned i=0;i<width;i++) {
            ((float*)data)[2*i]=actual[0][at+i];
            ((float*)data)[2*i+1]=actual[1][at+i];
        }
        HR(IAudioRenderClient_ReleaseBuffer(sink,width,AUDCLNT_BUFFERFLAGS_SILENT));
        QueryPerformanceCounter(&submitted);
        trace[blocks++]=(struct Sample){queued,remaining,player.next-next,waited,
            end.QuadPart-begin.QuadPart,submitted.QuadPart-acquired.QuadPart,
            previous ? submitted.QuadPart-previous : 0,c1-c0};
        previous=submitted.QuadPart;
        waited=0;
    }
    if (!started || blocks!=frames/width) goto cleanup;
    for (unsigned poll=0;poll<200;poll++) {
        HR(IAudioClient_GetCurrentPadding(client,&queued));
        if (!queued) break;
        if (WaitForSingleObject(ready,1000)!=WAIT_OBJECT_0) goto cleanup;
    }
    if (queued) goto cleanup;
    HR(IAudioClient_Stop(client));
    started=0;
    if (task) {
        if (!AvRevertMmThreadCharacteristics(task)) goto cleanup;
        task=NULL;
    }
    if (ostf_keys_stop(keys)) goto cleanup;
    if (compare()) goto cleanup;
    for (unsigned i=0;i<blocks;i++) {
        struct Sample *p=&trace[i];
        printf("%u\t%u\t%u\t%u\t%u\t%u\t%lld\t%lld\t%lld\t%lld\t%llu",
            width,capacity,i*width,p->events,p->queued,p->remaining,hz.QuadPart,
            p->wait,p->dsp,p->transfer,p->cycles);
        if (compare_queues) printf("\t%lld\t%d",p->interval,compare_queues==2);
        putchar('\n');
    }
    result=0;
cleanup:
    if (started) IAudioClient_Stop(client);
    if (task) AvRevertMmThreadCharacteristics(task);
    if (sink) IAudioRenderClient_Release(sink);
    if (client) IAudioClient_Release(client);
    if (ready) CloseHandle(ready);
    CoTaskMemFree(fmt);
    if (device) IMMDevice_Release(device);
    if (devices) IMMDeviceEnumerator_Release(devices);
    return result;
}
#endif

int main(int argc,char **argv) {
    int result=prepare();
    if (!result) result=control();
    if (!result && argc==1) puts("864000 stereo frames, 240 events, exact");
    else if (!result) {
        result=1;
#ifdef _WIN32
        int queues=0;
        if (argc==2 && !strcmp(argv[1],"--compare-queues")) queues=1;
        if (argc==2 && !strcmp(argv[1],"--compare-queues-mmcss")) queues=2;
        if (argc==2 && (queues || !strcmp(argv[1],"--wasapi")) &&
                SUCCEEDED(CoInitializeEx(NULL,COINIT_MULTITHREADED))) {
            printf("width\tcapacity\tat\tevents\tqueued\tremaining\thz\twait\tdsp\ttransfer\tcycles");
            puts(queues ? "\tinterval\tmmcss" : "");
            result=queues ? (live(480,30,queues) || live(480,60,queues))
                          : (live(480,60,0) || live(960,60,0));
            CoUninitialize();
        }
#endif
    }
    ostf_keys_destroy(keys);
    return result;
}

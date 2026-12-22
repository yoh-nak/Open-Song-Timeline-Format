/* C11 consumer. Only ostf_keys.h and the import library are needed. */
#define _CRT_SECURE_NO_WARNINGS
#include "ostf_keys.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#define COBJMACROS
#include <windows.h>
#include <mmdeviceapi.h>
#include <audioclient.h>
#include <ks.h>
#include <ksmedia.h>
#endif

#define CHECK(x) do { if (!(x)) { fprintf(stderr,"line %d: %s\n",__LINE__,#x); return 1; } } while (0)

static ostf_keys_event score[20];
static float reference[72000*2];
static float left[512],right[512];
static ostf_keys *keys;
static uint32_t cursor, next_event;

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

static int restart(void) {
    cursor=next_event=0;
    return ostf_keys_start(keys);
}

/* Translate absolute score positions to offsets in [0,n). Commit only on success. */
static int render(uint32_t n) {
    ostf_keys_event local[20];
    uint32_t count=0;
    while (next_event+count<20 && score[next_event+count].frame<cursor+n) {
        local[count]=score[next_event+count];
        local[count].frame-=cursor;
        ++count;
    }
    if (ostf_keys_process(keys,left,right,n,local,count)!=OSTF_KEYS_OK) return 1;
    next_event+=count;
    cursor+=n;
    return 0;
}

static int matches(uint32_t n) {
    for (uint32_t i=0;i<n;i++) {
        uint32_t offset=2*(cursor-n+i);
        if (left[i]!=reference[offset] || right[i]!=reference[offset+1]) return 0;
    }
    return 1;
}

static int offline(void) {
    const uint32_t widths[]={1,63,127,480,512};
    for (unsigned pass=0;pass<6;pass++) {
        CHECK(restart()==0);
        unsigned block=0;
        while (cursor<72000) {
            uint32_t n=widths[pass<5 ? pass : block++%5];
            if (n>72000-cursor) n=72000-cursor;
            CHECK(render(n)==0 && matches(n));
        }
        CHECK(next_event==20 && ostf_keys_stop(keys)==0);
    }
    puts("offline: 6 passes, 432000 stereo frames, max_abs_error=0");
    return 0;
}

#ifdef _WIN32
#define HR(x) do { HRESULT hr_=(x); if (FAILED(hr_)) { \
    fprintf(stderr,"line %d HRESULT %08lx\n",__LINE__,(unsigned long)hr_); goto cleanup; } } while (0)
static int live(void) {
    IMMDeviceEnumerator *devices=NULL;
    IMMDevice *device=NULL;
    IAudioClient *client=NULL;
    IAudioRenderClient *sink=NULL;
    WAVEFORMATEX *fmt=NULL;
    HANDLE ready=NULL;
    UINT32 capacity=0,queued=0;
    int result=1,started=0;
    unsigned empty=0,blocks=0;
    LARGE_INTEGER hz,begin,end;
    double times[150];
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
                                300000,0,fmt,NULL));
    HR(IAudioClient_GetBufferSize(client,&capacity));
    ready=CreateEventW(NULL,FALSE,FALSE,NULL);
    if (!ready || capacity<480 || !QueryPerformanceFrequency(&hz)) goto cleanup;
    HR(IAudioClient_SetEventHandle(client,ready));
    HR(IAudioClient_GetService(client,&sinkId,(void**)&sink));
    if (restart()!=0) goto cleanup;
    const ULONGLONG deadline=GetTickCount64()+10000;
    while (cursor<72000) {
        if (GetTickCount64()>deadline) goto cleanup;
        HR(IAudioClient_GetCurrentPadding(client,&queued));
        if (queued>capacity) goto cleanup;
        if (capacity-queued<480) {
            if (!started) { HR(IAudioClient_Start(client)); started=1; }
            if (WaitForSingleObject(ready,1000)!=WAIT_OBJECT_0) goto cleanup;
            continue;
        }
        if (started && !queued) ++empty;
        QueryPerformanceCounter(&begin);
        if (render(480)) goto cleanup;
        QueryPerformanceCounter(&end);
        times[blocks++]=1e6*(double)(end.QuadPart-begin.QuadPart)/(double)hz.QuadPart;
        if (!matches(480)) goto cleanup;
        BYTE *data=NULL;
        HR(IAudioRenderClient_GetBuffer(sink,480,&data));
        for (unsigned i=0;i<480;i++) {
            ((float*)data)[2*i]=left[i];
            ((float*)data)[2*i+1]=right[i];
        }
        HR(IAudioRenderClient_ReleaseBuffer(sink,480,AUDCLNT_BUFFERFLAGS_SILENT));
    }
    if (!started || next_event!=20 || blocks!=150) goto cleanup;
    for (unsigned poll=0;poll<200;poll++) {
        HR(IAudioClient_GetCurrentPadding(client,&queued));
        if (!queued) break;
        if (WaitForSingleObject(ready,1000)!=WAIT_OBJECT_0) goto cleanup;
    }
    if (queued) goto cleanup;
    HR(IAudioClient_Stop(client));
    started=0;
    if (ostf_keys_stop(keys)) goto cleanup;
    printf("capacity=%u blocks=%u empty=%u max_abs_error=0\n",capacity,blocks,empty);
    for (unsigned i=0;i<blocks;i++) printf("%u\t%.3f\n",i,times[i]);
    result=0;
cleanup:
    if (started) IAudioClient_Stop(client);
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
    if (!result) {
        if (argc==1) result=offline();
#ifdef _WIN32
        else if (argc==2 && !strcmp(argv[1],"--wasapi")) {
            result=1;
            if (SUCCEEDED(CoInitializeEx(NULL,COINIT_MULTITHREADED))) {
                result=live();
                CoUninitialize();
            }
        }
#endif
        else result=2;
    }
    ostf_keys_destroy(keys);
    return result;
}

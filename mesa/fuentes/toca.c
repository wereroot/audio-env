#include <alsa/asoundlib.h>
#include <stdio.h>
int main(void) { snd_pcm_t *p; static short b[2048]; int r; if ((r = snd_pcm_open(&p, "plughw:0,0", SND_PCM_STREAM_PLAYBACK, 0)) < 0) { fprintf(stderr, "%s\n", snd_strerror(r)); return 1; }
	snd_pcm_set_params(p, SND_PCM_FORMAT_S16_LE, SND_PCM_ACCESS_RW_INTERLEAVED, 2, 48000, 1, 200000); size_t n; while ((n = fread(b, 4, 1024, stdin)) > 0) { long w = snd_pcm_writei(p, b, n); if (w < 0) snd_pcm_recover(p, w, 1); } snd_pcm_drain(p); return 0; }

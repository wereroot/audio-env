/* yoshimi.c: Plays the notes that come in standard input ("time length pitch loudness channel") on Yoshimi through JACK, each at its sample, and writes what Yoshimi
   answers to standard output, stereo float 48000. yoshimi SECONDS */
#include <jack/jack.h>
#include <jack/midiport.h>
#include <jack/ringbuffer.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
typedef struct { long f; unsigned char b[3]; } Ev; static Ev e[16384]; static int n, k; static volatile long pos = -1, lost; static jack_port_t *m, *l, *r; static jack_ringbuffer_t *rb;
static int cmp(const void *a, const void *b) { const Ev *x = a, *y = b; return x->f != y->f ? (x->f < y->f ? -1 : 1) : x->b[0] - y->b[0]; }
static int go(jack_nframes_t N, void *u) { void *o = jack_port_get_buffer(m, N); jack_midi_clear_buffer(o); if (pos < 0) return 0; float *a = jack_port_get_buffer(l, N), *b = jack_port_get_buffer(r, N);
	while (k < n && e[k].f < pos + (long)N) { long at = e[k].f - pos; jack_midi_event_write(o, at < 0 ? 0 : at, e[k].b, 3); k++; } for (jack_nframes_t i = 0; i < N; i++) { float s[2] = {a[i], b[i]}; for (int w = 0; w < 4000 && jack_ringbuffer_write_space(rb) < sizeof s; w++) usleep(500); /* running free, the clock waits for us */ if (jack_ringbuffer_write_space(rb) >= sizeof s) jack_ringbuffer_write(rb, (char *)s, sizeof s); else lost++; } pos += N; return 0; }
int main(int c, char **v) { double t, d; int p, w, h; while (n < 16382 && scanf("%lf %lf %d %d %d", &t, &d, &p, &w, &h) == 5) { if (d < 0) { e[n++] = (Ev){t * 48000, {0xb0 | (h - 1), p, w}}; continue; } /* length -1: a knob (controller pitch, value loudness) */ e[n++] = (Ev){t * 48000, {0x90 | (h - 1), p, w}}; e[n++] = (Ev){(t + d) * 48000 - 1, {0x80 | (h - 1), p, 0}}; } qsort(e, n, sizeof *e, cmp);
	jack_client_t *j = 0; for (int w = 0; w < 40 && !(j = jack_client_open("toca", JackNoStartServer, NULL)); w++) usleep(250000); if (!j) return 1; rb = jack_ringbuffer_create(1 << 21); m = jack_port_register(j, "notas", JACK_DEFAULT_MIDI_TYPE, JackPortIsOutput, 0); l = jack_port_register(j, "izq", JACK_DEFAULT_AUDIO_TYPE, JackPortIsInput, 0); r = jack_port_register(j, "der", JACK_DEFAULT_AUDIO_TYPE, JackPortIsInput, 0); jack_set_process_callback(j, go, NULL); if (jack_activate(j)) return 2;
	const char **q = jack_get_ports(j, "yoshimi", JACK_DEFAULT_MIDI_TYPE, JackPortIsInput), **a = jack_get_ports(j, "yoshimi", JACK_DEFAULT_AUDIO_TYPE, JackPortIsOutput); if (!q || !a || !a[1]) { fprintf(stderr, "toca: yoshimi is not there\n"); return 3; } fprintf(stderr, "toca: %s %s %s\n", q[0], a[0], a[1]);
	if (jack_connect(j, jack_port_name(m), q[0]) | jack_connect(j, a[0], jack_port_name(l)) | jack_connect(j, a[1], jack_port_name(r))) return 4; long end = atof(v[1]) * 48000, out = 0; pos = 0; if (!getenv("DESPACIO")) jack_set_freewheel(j, 1); static float z[8192]; while (out < end) { size_t s = jack_ringbuffer_read(rb, (char *)z, sizeof z); if (!s) { usleep(5000); continue; } fwrite(z, 1, s, stdout); out += s / 8; } fprintf(stderr, "toca: %d events, %ld frames lost, load %.0f%%\n", k, lost, jack_cpu_load(j)); jack_set_freewheel(j, 0); jack_client_close(j); return 0; }

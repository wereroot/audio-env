// canta < MUSIC.s16: plays the music and mixes a live voice with it: microphone -> low cut -> compressor -> dry + echo + room (PlateX2, of CAPS) -> music.
// The levels are in voz.txt, read again every half second, so they move while it sounds. The microphone is open only while this runs and with the
// headphones in, because through the speaker it would howl; its switches go back to how they were. Nothing is recorded unless it is asked for: COPIA=file is the mix,
// GUARDA=file is the voice alone and dry (mono, f32), to sample it.
// PASO: frames a period (128). BPM: the echo falls every three sixteenths. To test without a card: PRUEBA=voice.f32 (mono) COPIA=file
#include <alsa/asoundlib.h>
#include <ladspa.h>
#include <dlfcn.h>
#include <math.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define FS 48000
static snd_hctl_t *h; static volatile sig_atomic_t fin; static void ya(int x) { (void)x; fin = 1; }
static snd_hctl_elem_t *el(const char *n) { if (h) for (snd_hctl_elem_t *e = snd_hctl_first_elem(h); e; e = snd_hctl_elem_next(e)) if (!strcmp(snd_hctl_elem_get_name(e), n)) return e; return 0; }
static long lee(const char *n) { snd_hctl_elem_t *e = el(n); snd_ctl_elem_value_t *v; snd_ctl_elem_value_alloca(&v); if (!e || snd_hctl_elem_read(e, v)) return -1; return snd_ctl_elem_value_get_integer(v, 0); }
static void pon(const char *n, long x) { snd_hctl_elem_t *e = el(n); snd_ctl_elem_value_t *v; snd_ctl_elem_value_alloca(&v); if (!e || x < 0 || snd_hctl_elem_read(e, v)) return; snd_ctl_elem_value_set_integer(v, 0, x); snd_ctl_elem_value_set_integer(v, 1, x); snd_hctl_elem_write(e, v); }
static struct { char n[12]; float v; } K[] = {{"VOZ", 0}, {"MUSICA", -2}, {"ECO", -17}, {"SALA", -13}, {"MUDO", 0}, {"ENTRADA", 50}, {"REFUERZO", 1}, {"TONO", 0}}; enum { VOZ, MUSICA, ECO, SALA, MUDO, ENTRADA, REFUERZO, TONO, NK };
static void perillas(void) { FILE *f = fopen("voz.txt", "r"); char l[200], n[20]; float v; if (!f) return; while (fgets(l, sizeof l, f)) if (sscanf(l, "%19s %f", n, &v) == 2) for (int i = 0; i < NK; i++) if (!strcmp(n, K[i].n)) K[i].v = v; fclose(f); }
static float db(float x) { return powf(10, x / 20); }
// the pitch: the voice is read from a ring slower (lower) or faster (higher) than it is written. When the reading is left too far behind or gets too near, it jumps
// to the place where the wave looks most like the one that was sounding, and crosses over in 8 ms: that way there is no tremble. It adds 5 to 30 ms
#define AR 8192
#define CR 384
static float an[AR]; static long aw; static double rd = 240, rv; static int cx;
static float ve(double d) { double p = aw - 1 - d; long i = (long)floor(p); float f = p - i; return an[i & (AR - 1)] * (1 - f) + an[(i + 1) & (AR - 1)] * f; }
static float tono(float x, float st) { an[aw++ & (AR - 1)] = x; if (fabsf(st) < .05f) { rd = 240; cx = 0; return x; } double q = pow(2, st / 12), k = 1 - q; rd += k; rv += k;
	if (!cx && (rd > 1440 || rd < 60)) { double a = rd > 1440 ? 100 : 620, best = -1e9, o = a; for (double c = a; c < a + 780; c += 2) { float s = 0, e = 1e-9f; for (int j = 0; j < 480; j += 4) { float u = ve(rd + j), w = ve(c + j); s += u * w; e += w * w; } s /= sqrtf(e); if (s > best) best = s, o = c; } rv = rd; rd = o; cx = CR; }
	float y = ve(rd); if (cx) { float g = (float)cx-- / CR; y = y * (1 - g) + ve(rv) * g; } return y; }
static snd_pcm_t *abre(snd_pcm_stream_t s, snd_pcm_uframes_t P, int k, unsigned ch) { snd_pcm_t *p; snd_pcm_hw_params_t *q; snd_pcm_hw_params_alloca(&q); unsigned r = FS; snd_pcm_uframes_t B = P * k; if (snd_pcm_open(&p, "plughw:0,0", s, 0) < 0) return 0;
	snd_pcm_hw_params_any(p, q); if (snd_pcm_hw_params_set_access(p, q, SND_PCM_ACCESS_RW_INTERLEAVED) || snd_pcm_hw_params_set_format(p, q, SND_PCM_FORMAT_S16) || snd_pcm_hw_params_set_channels(p, q, ch) || snd_pcm_hw_params_set_rate_near(p, q, &r, 0) || snd_pcm_hw_params_set_period_size_near(p, q, &P, 0) || snd_pcm_hw_params_set_buffer_size_near(p, q, &B) || snd_pcm_hw_params(p, q)) { snd_pcm_close(p); return 0; }
	snd_pcm_sw_params_t *w; snd_pcm_sw_params_alloca(&w); snd_pcm_sw_params_current(p, w); snd_pcm_sw_params_set_start_threshold(p, w, 1L << 30); snd_pcm_sw_params(p, w); fprintf(stderr, "canta: %s, period %lu, buffer %lu\n", s ? "microphone" : "output", P, B); return p; }
int main(void) {
	signal(SIGINT, ya); signal(SIGTERM, ya); signal(SIGPIPE, SIG_IGN); int P = getenv("PASO") ? atoi(getenv("PASO")) : 128, C = 4; if (P < 32 || P > 1024) P = 128; double bpm = getenv("BPM") ? atof(getenv("BPM")) : 120; const char *pr = getenv("PRUEBA"), *co = getenv("COPIA"), *gu = getenv("GUARDA");
	FILE *fv = pr ? fopen(pr, "rb") : 0, *fc = co ? fopen(co, "wb") : 0, *fg = gu ? fopen(gu, "wb") : 0; if ((pr && !fv) || (co && !fc) || (gu && !fg)) { perror("canta"); return 1; } perillas();
	// the room
	static float sL[1024], sR[1024], wL[1024], wR[1024]; float ctl[4] = {.55f, .55f, .6f, 1}; char cam[300]; snprintf(cam, sizeof cam, "%s/caps.so", getenv("CAPS") ? getenv("CAPS") : "/usr/lib/ladspa"); void *so = dlopen(cam, RTLD_NOW); const LADSPA_Descriptor *d = 0; LADSPA_Handle pl = 0;
	LADSPA_Descriptor_Function df = so ? (LADSPA_Descriptor_Function)dlsym(so, "ladspa_descriptor") : 0; for (int i = 0; df && (d = df(i)) && strcmp(d->Label, "PlateX2"); i++); if (!d) { fprintf(stderr, "canta: no PlateX2 in %s\n", cam); return 1; }
	pl = d->instantiate(d, FS); int ic = 0, ia = 0, oa = 0; for (unsigned i = 0; i < d->PortCount; i++) { LADSPA_PortDescriptor t = d->PortDescriptors[i]; if (LADSPA_IS_PORT_CONTROL(t)) { if (LADSPA_IS_PORT_INPUT(t) && ic < 4) d->connect_port(pl, i, &ctl[ic++]); } else if (LADSPA_IS_PORT_INPUT(t)) d->connect_port(pl, i, ia++ ? sR : sL); else d->connect_port(pl, i, oa++ ? wR : wL); } if (d->activate) d->activate(pl);
	// the card
	snd_pcm_t *o = 0, *m = 0; long sw = -1, vo = -1, bo = -1; int aur = 1;
	if (!pr) { if (snd_hctl_open(&h, "hw:0", 0) || snd_hctl_load(h)) h = 0; aur = lee("Headphone Jack") == 1; if (!(o = abre(SND_PCM_STREAM_PLAYBACK, P, C, 2))) { fprintf(stderr, "canta: the output does not open\n"); return 1; }
		sw = lee("Capture Switch"); vo = lee("Capture Volume"); bo = lee("Mic Boost Volume"); if (!(m = abre(SND_PCM_STREAM_CAPTURE, P, C, 2))) fprintf(stderr, "canta: no microphone, music only\n"); else { pon("Capture Volume", K[ENTRADA].v); pon("Mic Boost Volume", K[REFUERZO].v); pon("Capture Switch", 1); if (snd_pcm_link(m, o)) fprintf(stderr, "canta: the clocks do not link\n"); } }
	static short mu[2048], mi[2048]; short cero[2048] = {0}; static float eco[FS * 2]; int pe = 0, de = (int)(FS * 45 / bpm), cortes = 0; if (de >= FS * 2) de = FS * 2 - 1; float x1 = 0, x2 = 0, y1 = 0, y2 = 0, en = 0, lp = 0, gv = 0, gm = db(K[MUSICA].v), pico = 0; double e2 = 0; long n = 0, tot = 0, cola = FS * 3; double w = 2 * M_PI * 110 / FS, al = sin(w) / 1.414, a0 = 1 + al; float b0 = (1 + cos(w)) / 2 / a0, a1 = -2 * cos(w) / a0, a2 = (1 - al) / a0;
	#define LLENA() do { for (int i = 0; i < C; i++) snd_pcm_writei(o, cero, P); snd_pcm_start(m ? m : o); } while (0)
	if (o) LLENA();
	while (!fin) { size_t k = fread(mu, 4, P, stdin); if (k < (size_t)P) { memset(mu + 2 * k, 0, 4 * (P - k)); cola -= P; if (cola < 0) break; } // the room of the voice ends too
		static float v[1024]; if (fv) { size_t q = fread(v, 4, P, fv); memset(v + q, 0, 4 * (P - q)); }
		else if (m) { long r = snd_pcm_readi(m, mi, P); if (r < 0) { cortes++; snd_pcm_drop(m); snd_pcm_drop(o); snd_pcm_prepare(m); snd_pcm_prepare(o); LLENA(); memset(v, 0, sizeof v); } else for (int i = 0; i < P; i++) v[i] = i < r ? (mi[2 * i] + mi[2 * i + 1]) / 65536.f : 0; }
		if (fg) fwrite(v, 4, P, fg);
		if (n % (FS / 2 / P) == 0) { perillas(); if (!pr) aur = lee("Headphone Jack") == 1; } float qv = K[MUDO].v || !aur ? 0 : db(K[VOZ].v), qm = db(K[MUSICA].v), ge = db(K[ECO].v), gs = db(K[SALA].v); static float seco[1024];
		for (int i = 0; i < P; i++) { float x = v[i], y = b0 * (x - 2 * x1 + x2) - a1 * y1 - a2 * y2; x2 = x1; x1 = x; y2 = y1; y1 = y; e2 += y * y; pico = fmaxf(pico, fabsf(y)); // low cut at 110 Hz
			float a = y * y; en += (a - en) * (a > en ? .004f : .0002f); float L = 10 * log10f(en + 1e-10f), g = L > -42 ? (-42 - L) * .75f : L < -62 ? fmaxf(-18, (L + 62)) : 0; // 4:1 above -42 dB: near or far from the microphone, the voice stays in front; the breath of the room a little down
			gv += (qv - gv) * .001f; seco[i] = tono(y * db(g + 20), K[TONO].v) * gv; float q = eco[(pe - de + FS * 2) % (FS * 2)]; lp += (q - lp) * .3f; eco[pe] = seco[i] + lp * .28f; pe = (pe + 1) % (FS * 2); sL[i] = sR[i] = seco[i] + lp * ge; v[i] = lp * ge; }
		d->run(pl, P); for (int i = 0; i < P; i++) { gm += (qm - gm) * .001f; float s[2] = {mu[2 * i] / 32768.f * gm + seco[i] + v[i] + wL[i] * gs, mu[2 * i + 1] / 32768.f * gm + seco[i] + v[i] + wR[i] * gs}; for (int c = 0; c < 2; c++) { float z = fabsf(s[c]); if (z > .8f) z = .8f + .16f * tanhf((z - .8f) / .16f); mu[2 * i + c] = (short)lrintf(copysignf(z, s[c]) * 32767); } }
		if (fc) fwrite(mu, 4, P, fc); if (o) { long r = snd_pcm_writei(o, mu, P); if (r < 0) { cortes++; if (m) { snd_pcm_drop(m); snd_pcm_drop(o); snd_pcm_prepare(m); snd_pcm_prepare(o); LLENA(); } else snd_pcm_recover(o, r, 1); } }
		n++; tot += P; if (tot % (FS * 5) < P) { snd_pcm_sframes_t a = 0; if (o) snd_pcm_delay(o, &a); fprintf(stderr, "canta: %lds voice %.0f dB, peak %.0f dB%s, %d dropouts, %.1f ms from mouth to ear\n", tot / FS, 10 * log10(e2 / (FS * 5) + 1e-10), 20 * log10(pico + 1e-5), K[MUDO].v ? " (mute)" : aur ? "" : " (no headphones: closed)", cortes, (a + P) / 48.); e2 = pico = 0; } }
	if (m) { pon("Capture Switch", sw); pon("Capture Volume", vo); pon("Mic Boost Volume", bo); snd_pcm_close(m); } if (o) snd_pcm_close(o); if (fc) fclose(fc); if (fg) fclose(fg); return 0; }

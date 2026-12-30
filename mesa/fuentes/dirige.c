// dirige > MUSIC.s16: the players of work/dir/BPM, in a loop, and a person who conducts. The orders are lines added to work/dir/orden:
//   CHANNEL 1|0   comes in or goes out, at the next bar      CHANNEL +3|-3   louder or softer     todo 1|0     solo CHANNEL     tempo BPM|+4|-4
// The tempo walks one step a bar, over the tempos that are made; the place in the piece is kept. The kick moves the others while it is in. What goes out leaves its room behind
#include <ladspa.h>
#include <dlfcn.h>
#include <fcntl.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
#define N 9
#define P 256
static const char *C[N] = {"bombo", "caja", "chapa", "manos", "bajo", "teclas", "cuerdas", "figura", "efectos"};
static const float D[N] = {0, 0, 0, 0, .56f, .45f, .4f, .33f, .2f}, LA[N] = {0, 0, 0, .08f, 0, .56f, .56f, .22f, .4f}, CO[N] = {0, .18f, .1f, .28f, 0, 0, 0, .4f, 0}; // how much each one yields to the kick; how much goes to the long room and to the short one
typedef struct { short *s[N]; long l; } Cinta; static Cinta T[200];
static Cinta *cinta(int t) { if (t < 60 || t > 199) return 0; if (T[t].l) return &T[t]; for (int c = 0; c < N; c++) { char f[99]; snprintf(f, 99, "work/dir/%d/%s.s16", t, C[c]); int d = open(f, O_RDONLY); struct stat e; if (d < 0) return 0; fstat(d, &e); T[t].s[c] = mmap(0, e.st_size, PROT_READ, MAP_SHARED | MAP_POPULATE, d, 0); close(d); if (T[t].s[c] == MAP_FAILED) return 0; if (c == N - 1) T[t].l = e.st_size / 4; } return &T[t]; }
typedef struct { LADSPA_Handle h; const LADSPA_Descriptor *d; float c[4], iL[P], iR[P], oL[P], oR[P]; } Sala;
static void sala(Sala *r, float a, float b, float c) { void *so = dlopen("/usr/lib/ladspa/caps.so", RTLD_NOW); LADSPA_Descriptor_Function f = so ? (LADSPA_Descriptor_Function)dlsym(so, "ladspa_descriptor") : 0; for (int i = 0; f && (r->d = f(i)) && strcmp(r->d->Label, "PlateX2"); i++); if (!r->d) { fprintf(stderr, "dirige: no PlateX2\n"); exit(1); }
	r->c[0] = a; r->c[1] = b; r->c[2] = c; r->c[3] = 1; r->h = r->d->instantiate(r->d, 48000); int k = 0, i = 0, o = 0; for (unsigned p = 0; p < r->d->PortCount; p++) { LADSPA_PortDescriptor t = r->d->PortDescriptors[p]; if (LADSPA_IS_PORT_CONTROL(t)) { if (LADSPA_IS_PORT_INPUT(t) && k < 4) r->d->connect_port(r->h, p, &r->c[k++]); } else if (LADSPA_IS_PORT_INPUT(t)) r->d->connect_port(r->h, p, i++ ? r->iR : r->iL); else r->d->connect_port(r->h, p, o++ ? r->oR : r->oL); } if (r->d->activate) r->d->activate(r->h); }
int main(void) {
	int t = 120, quiere = 120; Cinta *z = cinta(t); if (!z) { fprintf(stderr, "dirige: work/dir/120 is not made\n"); return 1; } static Sala A, B; sala(&A, .6f, .82f, .5f); sala(&B, .5f, .4f, .6f);
	int on[N] = {0}, pide[N] = {0}; float db[N] = {0}, g[N] = {0}, env = 0, w1 = 0, w2 = 0; double pos = 0; long bar = 0, leido = 0; short o[2 * P]; float fin = 1; Cinta *viejo = 0; double pv = 0;
	{ FILE *f = fopen("work/dir/orden", "a"); if (f) { fseek(f, 0, SEEK_END); leido = ftell(f); fclose(f); } }
	for (;;) {
		FILE *f = fopen("work/dir/orden", "r"); if (f) { fseek(f, leido, SEEK_SET); char l[99], n[40], v[40]; while (fgets(l, 99, f) && strchr(l, '\n')) { leido = ftell(f); if (sscanf(l, "%39s %39s", n, v) != 2) continue; int sg = v[0] == '+' || v[0] == '-'; float x = atof(v);
				if (!strcmp(n, "tempo")) { quiere = sg ? quiere + (int)x : (int)x; quiere = quiere < 100 ? 100 : quiere > 140 ? 140 : quiere; } else if (!strcmp(n, "solo")) for (int c = 0; c < N; c++) pide[c] = !strcmp(v, C[c]); else for (int c = 0; c < N; c++) if (!strcmp(n, C[c]) || !strcmp(n, "todo")) { if (sg) db[c] = fmaxf(-18, fminf(9, db[c] + x)); else pide[c] = x > 0; } } fclose(f); }
		double B4 = z->l / 64.; long b = (long)(pos / B4);
		if (b != bar) { bar = b; int cam = memcmp(on, pide, sizeof on); memcpy(on, pide, sizeof on); if (quiere != t) { int s = quiere > t ? 1 : -1; for (int u = t + s; s * (quiere - u) >= 0; u += s) { Cinta *n = cinta(u); if (n) { viejo = z; pv = pos; pos = pos / z->l * n->l; z = n; t = u; fin = 0; cam = 1; break; } } }
			if (cam) { fprintf(stderr, "bar %ld, %d bpm:", bar + 1, t); for (int c = 0; c < N; c++) if (on[c]) fprintf(stderr, " %s", C[c]); fputc('\n', stderr); } }
		static float m[P][2]; memset(m, 0, sizeof m); memset(A.iL, 0, sizeof A.iL); memset(A.iR, 0, sizeof A.iR); memset(B.iL, 0, sizeof B.iL); memset(B.iR, 0, sizeof B.iR);
		for (int i = 0; i < P; i++) { long p = (long)pos % z->l, q = viejo ? (long)pv % viejo->l : 0; if (fin < 1) fin += 1 / 960.f; else viejo = 0;
			for (int c = 0; c < N; c++) { float to = on[c] ? powf(10, db[c] / 20) : 0; g[c] += (to - g[c]) * .003f; if (g[c] < 1e-5f) continue; float duck = 1 - D[c] * env;
				for (int k = 0; k < 2; k++) { float x = z->s[c][2 * p + k] / 24000.f; if (viejo && fin < 1) x = x * fin + viejo->s[c][2 * q + k] / 24000.f * (1 - fin); x *= g[c]; if (c == 0 && k == 0) { float a = fminf(1, fabsf(x) * 5); env += (a - env) * (a > env ? .006f : .00016f); } x *= duck; m[i][k] += x; (k ? A.iR : A.iL)[i] += x * LA[c]; (k ? B.iR : B.iL)[i] += x * CO[c]; } }
			pos += 1; if (pos >= z->l) pos -= z->l; pv += 1; }
		A.d->run(A.h, P); B.d->run(B.h, P); (void)w1; (void)w2;
		for (int i = 0; i < P; i++) for (int k = 0; k < 2; k++) { float x = (m[i][k] + (k ? A.oR : A.oL)[i] * .8f + (k ? B.oR : B.oL)[i]) * 1.8f, a = fabsf(x); if (a > .6f) a = .6f + .3f * tanhf((a - .6f) / .3f); o[2 * i + k] = (short)(copysignf(a, x) * 32767); }
		if (write(1, o, sizeof o) != sizeof o) return 0; } }

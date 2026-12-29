// render SF2 OUT.f32 < lines "start length pitch velocity": an instrument of a bank, here the drums, dry, stereo 48000
#include <fluidsynth.h>
#include <stdio.h>
#include <stdlib.h>
typedef struct { long t; int p, v; } E; static E e[20000]; static int n; static int cmp(const void *a, const void *b) { const E *x = a, *y = b; return x->t != y->t ? (x->t > y->t ? 1 : -1) : x->v - y->v; }
int main(int c, char **a) { fluid_settings_t *s = new_fluid_settings(); fluid_settings_setnum(s, "synth.sample-rate", 48000); fluid_settings_setint(s, "synth.reverb.active", 0); fluid_settings_setint(s, "synth.chorus.active", 0); fluid_settings_setnum(s, "synth.gain", .5); fluid_settings_setint(s, "synth.polyphony", 1024); fluid_settings_setint(s, "synth.cpu-cores", 1);
	fluid_synth_t *y = new_fluid_synth(s); if (fluid_synth_sfload(y, a[1], 1) < 0) return 1; fluid_synth_program_change(y, 0, 0); fluid_synth_set_interp_method(y, -1, 7);
	double t, l; int p, v; while (scanf("%lf %lf %d %d", &t, &l, &p, &v) == 4) { e[n++] = (E){(long)(t * 48000), p, v}; e[n++] = (E){(long)((t + l * .97) * 48000), p, 0}; } qsort(e, n, sizeof *e, cmp);
	FILE *o = fopen(a[2], "wb"); static float b[2 * 4096]; long now = 0; for (int i = 0; i <= n; i++) { long to = i < n ? e[i].t : now + 48000 * 3; while (now < to) { int k = to - now > 4096 ? 4096 : to - now; fluid_synth_write_float(y, k, b, 0, 2, b, 1, 2); fwrite(b, 8, k, o); now += k; }
		if (i < n) { if (e[i].v) fluid_synth_noteon(y, 0, e[i].p, e[i].v); else fluid_synth_noteoff(y, 0, e[i].p); } } return 0; }

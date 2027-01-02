/* conecta: the cables of JACK, in one program. Without arguments it lists the ports, each with its cables. With "-" it reads
   lines "OUTPUT INPUT" and plugs them; with -d it unplugs them. Names with spaces go between quotes. It waits up to ESPERA seconds (10)
   for a port that has not been born yet, and says which ones never came: that is the failure that jack_connect in a list hides */
#include <jack/jack.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
#include <unistd.h>
static char *palabra(char **s) {
	char *p = *s, *r; while (*p == ' ' || *p == '\t') p++;
	if (!*p || *p == '#' || *p == '\n') return 0;
	if (*p == '"') { r = ++p; while (*p && *p != '"') p++; } else { r = p; while (*p && !strchr(" \t\n", *p)) p++; }
	if (*p) *p++ = 0; *s = p; return r;
}
int main(int c, char **v) {
	int quita = c > 1 && !strcmp(v[1], "-d"), mal = 0, n = 0, espera = getenv("ESPERA") ? atoi(getenv("ESPERA")) * 10 : 100; char l[1024];
	jack_client_t *j = jack_client_open("conecta", JackNoStartServer, 0); if (!j) { fprintf(stderr, "conecta: there is no JACK server\n"); return 2; }
	jack_activate(j);
	if (c < 2) {
		const char **p = jack_get_ports(j, 0, 0, 0);
		for (int i = 0; p && p[i]; i++) {
			jack_port_t *q = jack_port_by_name(j, p[i]); const char **k = jack_port_get_all_connections(j, q); int sale = jack_port_flags(q) & JackPortIsOutput;
			printf("%s %s %s\n", sale ? "out" : "in ", strstr(jack_port_type(q), "midi") ? "midi " : "audio", p[i]);
			for (int m = 0; k && k[m]; m++) printf("            %s %s\n", sale ? "->" : "<-", k[m]);
			if (k) jack_free(k);
		}
		if (p) jack_free(p); jack_client_close(j); return 0;
	}
	while (fgets(l, sizeof l, stdin)) {
		char *s = l, *a = palabra(&s), *b = a ? palabra(&s) : 0; if (!a || !b) continue;
		while (espera > 0 && !(jack_port_by_name(j, a) && jack_port_by_name(j, b))) { usleep(100000); espera--; }
		int r = quita ? jack_disconnect(j, a, b) : jack_connect(j, a, b);
		if (r && r != EEXIST) { fprintf(stderr, "conecta: no %s -> %s\n", a, b); mal++; } else n++;
	}
	jack_client_close(j); fprintf(stderr, "conecta: %d cables, %d missing\n", n, mal); return mal > 0;
}

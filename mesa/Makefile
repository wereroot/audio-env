# The programs that make the sound and the bank of drums.
CFLAGS ?= -O2 -march=native -ffast-math
all: work/yoshimi work/gran work/grabados work/toca bata/bata.sf2
work/yoshimi: fuentes/yoshimi.c | work
	$(CC) $(CFLAGS) -o $@ $< -ljack
work/gran: fuentes/gran.c | work
	$(CC) $(CFLAGS) $(FLUID_CFLAGS) -o $@ $< $(FLUID_LIBS) -lfluidsynth
work/grabados: fuentes/grabados.c | work
	$(CC) $(CFLAGS) -o $@ $< -lm -lpthread
work/toca: fuentes/toca.c | work
	$(CC) $(CFLAGS) -o $@ $< -lasound
bata/bata.sf2: bata/kit.txt bata/banco.py
	python3 bata/banco.py
work:
	mkdir -p work
.PHONY: all

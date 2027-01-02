# The programs that make the sound and the bank of drums.
CFLAGS ?= -O2 -march=native -ffast-math
all: work/yoshimi work/gran work/toca work/canta work/dirige bata/bata-estudio.sf2 bata/bata-baile.sf2 bancos/mesa.sf2 bancos/yoshimi-estudio bancos/yoshimi-baile
work/yoshimi: fuentes/yoshimi.c | work
	$(CC) $(CFLAGS) -o $@ $< -ljack
work/gran: fuentes/gran.c | work
	$(CC) $(CFLAGS) $(FLUID_CFLAGS) -o $@ $< $(FLUID_LIBS) -lfluidsynth
work/toca: fuentes/toca.c | work
	$(CC) $(CFLAGS) -o $@ $< -lasound
work/canta: fuentes/canta.c | work
	$(CC) $(CFLAGS) -o $@ $< -lasound -ldl -lm
work/dirige: fuentes/dirige.c | work
	$(CC) $(CFLAGS) -o $@ $< -ldl -lm
bata/bata-%.sf2: bata/kit.%.txt bata/banco.py
	BANCO=$* python3 bata/banco.py
bancos/mesa.sf2: bancos/fluid.py bancos/programas.py
	python3 bancos/fluid.py $@
bancos/yoshimi-%: bancos/yoshimi.py bancos/programas.py
	BANCO=$* python3 bancos/yoshimi.py
work:
	mkdir -p work
.PHONY: all

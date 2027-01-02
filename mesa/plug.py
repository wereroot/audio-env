#!/usr/bin/env python3
"""plug.py ID name=value ...: the ecasound option for a LADSPA plugin of LSP. Every control starts at its default; only the ones named change. dB values end in dB"""
import subprocess, sys, re
t = subprocess.run(['analyseplugin', __import__('os').environ.get('LADSPA_PATH','/usr/lib/ladspa').split(':')[0]+'/lsp-plugins-ladspa.so'], capture_output=True, text=True).stdout
b = next(x for x in t.split('\n\n') if 'Plugin Unique ID: %s\n' % sys.argv[1] in x)
ports = [(m[0], m[1]) for m in re.findall(r'"([^"]+)" input, control(?:.*default (-?[\d.e-]+))?', b)]
want = dict(a.split('=', 1) for a in sys.argv[2:]); out = []
for n, d in ports:
    v = want.pop(n, d or '0'); out.append('%.8f' % (10 ** (float(v[:-2]) / 20) if v.endswith('dB') else float(v)))
if want: sys.exit('no such control: %s' % ', '.join(want))
print('-eli:%s,%s' % (sys.argv[1], ','.join(out)))

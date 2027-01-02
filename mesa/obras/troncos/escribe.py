import os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,".."))
from comun import escribir,REPARTO
# amapiano: soft kick, shakers all the way, the log drum talks, electric piano with air
E=dict(tonos=[-2,0,1,3],escala=[56,58,60,63,65,68,70,72,75],color=dict(reb=9,lab=9),
 acordes=dict(fam=([56,60,63,67],29),reb=([56,60,63,65],37),lab=([55,60,63,68],32),sibm=([56,58,61,65],34)),
 vueltas=dict(A=(['fam','reb','lab','sibm'],2),B=(['reb','lab','fam','fam'],1),C=(['lab','sibm'],4)),
 drums=dict(p_bombo=[36],p_caja=[45,43,44],p_chapa=[47,46,49],p_mano=[62,66,61,60,64]),
 bombo=['1...1...1...1...'],corte='1...1...........',caja=['...1..1....1..1.','......1...1..1..','....2..1....2.1.'],repique='...1..1.2..2.22.',
 chapa=['1.111.111.111.11','2.212.212.212.21','1121112111211121'],mano=['1..1..2...1.2...|1..1..2.3.3...4.','..5...5..5......|..5..5..5.......','3.3..4..3..3.4..|..3..4..3.......'],
 bajo=[['...1..1_..1.3_..','...1..1_..2.4.1_'],['1_....3.1.1_..2.','..1_..3.4.1_....'],['..1..1..1_..3.2.','..1..1..3_......']],
 teclas=[['1___..1_........','..1_....1___....'],['1_....1_....1_..','......1_..1_....'],['..1_..1_........','1_....1___......']],
 pregunta=['4_5_6___5_4_5___|3_______........','6__5__4_5_______|7__6__5_________','5_7_8_____7_6_5_|6_________......'],
 responde=['3_4_3_2_3_______|1_2_3_____......','8__7__6_5_______|4__5__3_________','5___4___3_4_5___|4_______........'],
 suena_bajo=['tronco'],suena_teclas=['rhodes','guitarra'],suena_pad=['sierras','organo'],suena_voz=['campana','guitarra','solo','acordeon'])
escribir(D,E)
open(D+"/reparto.py","w").write(REPARTO)

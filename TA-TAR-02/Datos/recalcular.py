# Reproducibilidad: python datos/recalcular.py
# Los CSV generados de cálculos se pueden regenerar ejecutando este script desde cualquier directorio.
from pathlib import Path
import csv, collections, math
p=Path(__file__).resolve().parent
def read(f):
 with (p/f).open(encoding="utf-8-sig",newline="") as h: return list(csv.DictReader(h))
def out(f,headers,items):
 with (p/f).open("w",encoding="utf-8-sig",newline="") as h:
  w=csv.writer(h);w.writerow(headers);w.writerows(items)
a={"Me gustaría que fuera así.":"L","Considero que debería ser así.":"E","Me es indiferente.":"N","Podría aceptarlo.":"T","No me gustaría que fuera así.":"D"}
m={"L":"QAAAO","E":"RIIIM","N":"RIIIM","T":"RIIIM","D":"RRRRQ"}; order="LENTD"
pairs=["RF-02","RF-04","RF-05","RF-06","RF-08","RF-10","RF-12","RF-11"]
c=collections.defaultdict(collections.Counter);details=[]
for r in read("kano_respuestas_anonimizadas.csv"):
 for j,req in enumerate(pairs,1):
  f,d=r[f"K{j:02d}_F"],r[f"K{j:02d}_D"];cat=m[a[f]][order.index(a[d])];c[req][cat]+=1;details.append([r["Participante"],f"K{j:02d}",req,f,d,cat])
out("kano_calculo_individual.csv",["Participante","Par_Kano","Requisito","Respuesta_funcional","Respuesta_disfuncional","Categoria_Kano"],details)
s=[]
for j,req in enumerate(pairs,1):
 v=c[req];maxv=max(v.values());s.append([f"K{j:02d}",req,*[v[x] for x in "MOAIRQ"],sum(v.values()),"/".join(x for x in "MOAIRQ" if v[x]==maxv)])
out("kano_resumen_frecuencias.csv",["Par_Kano","Requisito","M","O","A","I","R","Q","Total","Moda"],s)
rows=[r for r in read("votacion_ponderada.csv") if r["ID"]!="TOTAL"]
ids=[r["ID"] for r in rows];pts=[sum(int(r[x]) for x in ("P-01","P-02","P-03")) for r in rows]
assert len(ids)==20 and all(sum(int(r[x]) for r in rows)==100 for x in ("P-01","P-02","P-03"))
def ranks(v,reverse=False):
 d={};position=1
 for x in sorted(set(v),reverse=reverse):
  n=v.count(x);d[x]=(2*position+n-1)/2;position+=n
 return [d[x] for x in v]
M={x:"Must" for x in "RF-01 RF-02 RF-03 RF-04 RF-07 RF-09 RF-10 RC-03 RC-04 RC-05 RC-06".split()}
M.update({x:"Should" for x in "RF-12 RC-01 RC-07 RC-08".split()});M.update({x:"Could" for x in "RF-05 RF-06 RF-08 RC-02".split()});M["RF-11"]="Won't"
rm=ranks([{ "Must":1,"Should":2,"Could":3,"Won't":4}[M[x]] for x in ids]);rv=ranks(pts,True);mu=(len(ids)+1)/2
out("spearman_rangos_y_calculos.csv",["ID","MoSCoW","Rango_MoSCoW","Puntos","Rango_Votacion","Diferencia_rangos","Diferencia_cuadrado","Producto_desviaciones"],[[id,M[id],a,p,b,a-b,(a-b)**2,(a-mu)*(b-mu)] for id,a,p,b in zip(ids,rm,pts,rv)])
out("ranking_votacion.csv",["ID","Puntos","Posicion_con_empates"],[[ids[i],pts[i],rv[i]] for i in sorted(range(len(ids)),key=lambda i:(-pts[i],ids[i]))])
rho=sum((x-mu)*(y-mu) for x,y in zip(rm,rv))/math.sqrt(sum((x-mu)**2 for x in rm)*sum((y-mu)**2 for y in rv))
print(f"Kano: {len(read('kano_respuestas_anonimizadas.csv'))} participantes; {len(pairs)} requisitos; Spearman rho={rho:.6f}")

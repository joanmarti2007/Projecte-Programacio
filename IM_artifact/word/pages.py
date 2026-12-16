import json,subprocess,sys
pdf=sys.argv[1]; out=sys.argv[2]
n=int([l for l in subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout.splitlines() if l.startswith('Pages')][0].split()[1])
T={'sec01':'INTRODUCCIÓN','sec02':'DESCRIPCIÓN TEÓRICA','sec03':'GLOSARIO','sec04':'MÉTODOS Y HERRAMIENTAS','sec05':'CONCLUSIONES','sec06':'BIBLIOGRAFÍA'}
res={}
for pg in range(3,n+1):
    t=subprocess.run(['pdftotext','-f',str(pg),'-l',str(pg),pdf,'-'],capture_output=True,text=True).stdout
    for k,v in T.items():
        if k not in res and v in t: res[k]=str(pg)
json.dump(res,open(out,'w')); print(res)

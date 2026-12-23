import re
def parse(text,year):
    excerpt=text.split("2- MONTHLY TRAFFIC",1)[1].split('Total',1)
    rows=[]
    for line in excerpt[0].splitlines():
        if re.match(r'^\s*[A-Za-z]{3,4}\.?\s+\d',line):
            values=list(map(int,re.findall(r'\d+',line.replace(',',''))))
            if len(values)==4: rows.append(values)
    if len(rows)!=12: raise ValueError((year,len(rows)))
    totals=list(map(int,re.findall(r'\d+',excerpt[1].splitlines()[0].replace(',',''))))
    sums=[sum(col) for col in zip(*rows)]
    if sums[:2]!=totals[:2] or max(abs(a-b) for a,b in zip(totals,sums))>6:
        raise ValueError((sums,totals))
    return [[f'{year-1+j}-{i+1:02}',r[j],r[2+j],year] for j in range(2) for i,r in enumerate(rows)],dict(printed=totals,computed=sums)

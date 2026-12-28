# Паразитна гласна между „с“ и съгласна („несъвършено“): python3 parazit.py <wav> <от s> <до s>. Числата са сила през 10 ms спрямо гласната след „с“.
# Чисто: дълго ниско (-18 -17 …) и после 0. Паразит: качи се до около -3, падне до -25 и чак после 0. Мери, не пита модела (той греши тук).
import sys;sys.path.insert(0,'.')
from voice_tools import *
def contour(y,a,b):
    y=y[int(a*S):int(b*S)];n=480;h=120;w=np.hanning(n);fr=np.fft.rfftfreq(n,1/S);m=(fr>400)&(fr<2000);hi=fr>4000;o=[];q=[]
    for i in range(0,len(y)-n,h):
        p=abs(np.fft.rfft(y[i:i+n]*w))**2;o.append(10*np.log10(p[m].sum()+1));q.append(10*np.log10(p[hi].sum()+1))
    return np.array(o),np.array(q)
def show(name,y,a,b):
    # намери първото „с“: дълъг участък, където високите са над средните
    o,q=contour(y,a,b);f=q>o+3;runs=[];st=None
    for i,v in enumerate(list(f)+[False]):
        if v and st is None:st=i
        if not v and st is not None:
            if i-st>=8:runs.append((st,i))
            st=None
    for r,(s,e) in enumerate(runs[:-1]):
        nx=runs[r+1][0]
        if 25<nx-e<60:
            seg=o[e:nx];print(name,round(a+e*.005,2),'мс до „ш“',(nx-e)*5,' '.join(str(int(v-seg.max())) for v in seg[:34:2]));
show(sys.argv[1],load(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]))

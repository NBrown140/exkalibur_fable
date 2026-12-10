from math import *
R=6371.0
def d(a,b):
    la1,lo1,la2,lo2=map(radians,(a[0],a[1],b[0],b[1]))
    return 2*R*asin(sqrt(sin((la2-la1)/2)**2+cos(la1)*cos(la2)*sin((lo2-lo1)/2)**2))
def brg(a,b):
    la1,lo1,la2,lo2=map(radians,(a[0],a[1],b[0],b[1]))
    y=sin(lo2-lo1)*cos(la2); x=cos(la1)*sin(la2)-sin(la1)*cos(la2)*cos(lo2-lo1)
    return (degrees(atan2(y,x))+360)%360
def fbrg(a,b): return (brg(b,a)+180)%360
def merc_y(lat): return log(tan(pi/4+radians(lat)/2))
def rhumb(a,b):
    dy=merc_y(b[0])-merc_y(a[0]); dx=radians(b[1]-a[1])
    return (degrees(atan2(dx,dy))+360)%360
def dest(a,b,dist):
    la1,lo1=map(radians,a); t=radians(b); dd=dist/R
    la2=asin(sin(la1)*cos(dd)+cos(la1)*sin(dd)*cos(t)); lo2=lo1+atan2(sin(t)*sin(dd)*cos(la1),cos(dd)-sin(la1)*sin(la2))
    return (degrees(la2),degrees(lo2))
def xt(a,b,p):
    d13=d(a,p)/R; t13=radians(brg(a,p)); t12=radians(brg(a,b))
    return asin(sin(d13)*sin(t13-t12))*R
def at(a,b,p):
    d13=d(a,p)/R; x=xt(a,b,p)/R
    s=acos(max(-1,min(1,cos(d13)/cos(x))))*R
    return s if abs(((brg(a,p)-brg(a,b)+180)%360)-180)<90 else -s
def vec(p):
    la,lo=map(radians,p); return (cos(la)*cos(lo),cos(la)*sin(lo),sin(la))
def cross(u,v): return (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
def norm(u):
    n=sqrt(sum(x*x for x in u)); return tuple(x/n for x in u)
def ll(u): return (degrees(asin(u[2])),degrees(atan2(u[1],u[0])))
def inter(a,b,c,e):
    n1=cross(vec(a),vec(b)); n2=cross(vec(c),vec(e)); x=norm(cross(n1,n2)); p=ll(x); q=(-p[0],(p[1]+180+180)%360-180)
    return p if d(p,a)<d(q,a) else q
P=dict(
 Leon=(42.5994,-5.5669), Montsegur=(42.8756,1.8328), Valence=(39.4755,-0.3753), Urquhart=(57.3240,-4.4420),
 Tintagel=(50.6680,-4.7590), Silchester=(51.3570,-1.0820), Westminster=(51.4994,-0.1273), TourLondres=(51.5081,-0.0761),
 Battle=(50.9145,0.4872), SteChapelle=(48.8554,2.3450), Rennes=(48.1115,-1.6830), Lorient=(47.7483,-3.3667),
 Stonehenge=(51.1789,-1.8262), Carnac=(47.5930,-3.0810), Clermont=(45.7787,3.0857), Cluny=(46.4343,4.6590),
 Citeaux=(47.1281,5.0933), Clairvaux=(48.1467,4.7889), Chartres=(48.4477,1.4878), Payns=(48.3830,3.9780),
 Lincoln=(53.2344,-0.5360), EileanDonan=(57.2740,-5.5161), Machrie=(55.5406,-5.3130), StPalais=(43.3292,-1.0325),
 GdeChartreuse=(45.3647,5.7930), Bayard=(45.4234,6.0186), Tour=(45.4291,6.0308), GlastonburyTor=(51.1444,-2.6986))

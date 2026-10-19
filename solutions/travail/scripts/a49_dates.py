import sys,math
sys.argv=['x']
exec(open('a48_lever_soleil.py').read().split("lat=43.3292")[0])
lat=43.3292
def azs(y,m,D,jul):
    jd=jd_from_cal(y,m,D,jul)+0.25; dec=sun_dec_eqt(jd)
    return [rise_az(dec,lat,h) for h in (0,-0.567,-0.833)]
# (étiquette, a,m,j, julien?)  — dates historiques connues ; calendrier julien avant 1582, grégorien après
C=[('Bayard mort (Rebec)',1524,4,30,1),('Bayard Mézières levée du siège',1521,9,27,1),('Bayard Marignan 13 sept',1515,9,13,1),
('Bayard Marignan 14 sept',1515,9,14,1),('Bayard Marignan 15 sept (adoubé)',1515,9,15,1),('Bayard Fornoue',1495,7,6,1),
('Bayard pont du Garigliano',1503,12,29,1),('Bayard Brescia',1512,2,19,1),('Bayard Ravenne',1512,4,11,1),
('Bayard Guinegatte (journée des Éperons)',1513,8,16,1),('Bayard Agnadello',1509,5,14,1),('Bayard Thérouanne/Tournai ?',1513,9,24,1),
('Pavia (après Bayard)',1525,2,24,1),
('Hastings (E6)',1066,10,14,1),('Roncevaux',778,8,15,1),('Charlemagne couronné',800,12,25,1),('Charlemagne mort',814,1,28,1),
('Godefroi prend Jérusalem',1099,7,15,1),('Clermont (Urbain II)',1095,11,27,1),('Crucifixion trad. 3 avril 33',33,4,3,1),
('Camlann trad. 21 mai 537',537,5,21,1),('Camlann trad. 21 mai (alt.) 539',539,5,21,1),('Winchester Table accrochée ? 1540 (inconnu)',1540,6,1,1),
('Ogier mort trad. ? (Charlemagne 28 janv.)',814,1,28,1),('Jeanne d\'Arc Orléans 8 mai 1429',1429,5,8,1),('La Hire mort 11 janv 1443',1443,1,11,1),
('Jeanne d\'Arc bûcher 30 mai 1431',1431,5,30,1),('Du Guesclin mort 13 juil 1380',1380,7,13,1),('Bayard naissance (jour inconnu, 1476) 21 mars ?',1476,3,21,1)]
hits=0;rows=[]
for lab,y,m,D,j in C:
    a=azs(y,m,D,j); a2=azs(y,m,D,0)
    ok=[abs(x-65)<=0.6 for x in a]; ok2=[abs(x-65)<=0.6 for x in a2]
    rows.append((lab,a,a2,ok,ok2))
    print(f'{lab:46s} J:{a[0]:6.2f} {a[1]:6.2f} {a[2]:6.2f} {"HIT" if any(ok) else ""}   G:{a2[0]:6.2f} {a2[2]:6.2f} {"HIT" if any(ok2) else ""}')
# nul : proportion de jours de l'année avec az dans 65±0.6 (convention -0.833)
for h in (0,-0.567,-0.833):
    n=0
    for k in range(365):
        jd=2451545+k+0.25; dec=sun_dec_eqt(jd)
        n+= abs(rise_az(dec,lat,h)-65)<=0.6
    print('part des jours avec 65±0.6, h=',h,n,'/365 =',round(n/365*100,2),'%')

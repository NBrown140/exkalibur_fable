# a32_jours.py : jours de la semaine (calendrier julien) des dates de la biographie de Bayard et des jours de honte candidats

def jd_julian(y,m,d):
    if m<=2: y-=1; m+=12
    return int(365.25*(y+4716))+int(30.6001*(m+1))+d-1524.5
def dow_julian(y,m,d):
    jd=jd_julian(y,m,d)
    return ["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"][int(jd+1.5)%7]  # Meeus : (JD+1,5) mod 7, 0 = dimanche
def easter_julian(y):
    a=y%4;b=y%7;c=y%19;d=(19*c+15)%30;e=(2*a+4*b-d+34)%7;m=(d+e+114)//31;dd=(d+e+114)%31+1
    return (m,dd)
dates={
 "Crucifixion (trad.)":(33,4,3),"Crécy":(1346,8,26),"Poitiers":(1356,9,19),"Azincourt":(1415,10,25),
 "Templiers":(1307,10,13),"Guinegate 1479":(1479,8,7),"Montlhéry":(1465,7,16),"Courtrai (éperons d'or)":(1302,7,11),
 "Fornoue":(1495,7,6),"Garigliano (pont)":(1503,12,28),"Agnadel":(1509,5,14),"Brescia (blessé)":(1512,2,19),
 "Ravenne":(1512,4,11),"Novare":(1513,6,6),"Guinegatte (éperons)":(1513,8,16),"Dijon traité":(1513,9,13),
 "Marignan J1":(1515,9,13),"Marignan J2":(1515,9,14),"Adoubement (15)":(1515,9,15),
 "Mézières début siège":(1521,8,30),"Mézières levée":(1521,9,27),"Bourbon fuite":(1523,9,8),
 "Mort Bayard":(1524,4,30),"Pavie":(1525,2,24)}
for k,(y,m,d) in dates.items():
    print(f"{k:28s} {d:02d}/{m:02d}/{y}  {dow_julian(y,m,d)}")
print()
for y in range(1500,1526):
    m,d=easter_julian(y); 
    print(f"Pâques {y}: {d:02d}/{m:02d}  ; Vendredi saint: ", end="")
    jd=jd_julian(y,m,d)-2
    # convert jd back to julian calendar date
    z=int(jd+0.5); a=z; b=a+1524; c=int((b-122.1)/365.25); dd=int(365.25*c); e=int((b-dd)/30.6001)
    day=b-dd-int(30.6001*e); mon=e-1 if e<14 else e-13; yr=c-4716 if mon>2 else c-4715
    print(f"{day:02d}/{mon:02d}/{yr}")

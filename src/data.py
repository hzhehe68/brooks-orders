import json
def P(s):
    out=[]
    for t in s.split():
        out.append(100 if t=='+' else 0 if t in '-F' else int(t))
    return out
M15=[7,7.5,8,8.5,9,9.5,10,10.5,11,11.5,12,12.5,13,14,15]
W16=[5,5.5,6,6.5,7,7.5,8,8.5,9,9.5,10,10.5,11,11.5,12,13]
W15=[5,5.5,6,6.5,7,7.5,8,8.5,9,9.5,10,10.5,11,11.5,12]
T=[]
def table(shoe,gender,sizes,wsp,disc,rows,unavail=(),lm=None):
    cols={}
    order=[]
    for code,name,width,s in rows:
        k=code
        if k not in cols:
            cols[k]={'code':code,'name':name,'w':{}}; order.append(k)
        v=P(s)
        assert len(v)==len(sizes),(shoe,gender,code,width,len(v),len(sizes))
        if any(v): cols[k]['w'][width]=v
    T.append({'shoe':shoe,'gender':gender,'sizes':sizes,'wsp':wsp,'disc':disc,
      'lm':lm,'colors':[cols[k] for k in order],'unavail':[{'code':c,'name':n,'next':d} for c,n,d in unavail]})
# Ghost Max 4 Men
table('Ghost Max 4','Men',M15,90.75,0,[
('227','Arctic Wolf/Navy/Coconut','D','43 47 + + + + + + + + + + + + +'),
('004','Black/Folkstone/Open Air','D','13 - 83 + + + + + + + + + + 69 16'),
('015','Grey/Grey/Ebony','D','42 38 95 + + + + + + + + + + 62 95'),
('015','Grey/Grey/Ebony','2E','F F 2 4 31 23 + 41 96 61 32 + 49 F F'),
('015','Grey/Grey/Ebony','4E','1 F 2 F 11 3 55 9 F 9 13 F F F 1'),
('020','Black/Black/Ebony','D','F F - - - 82 57 76 32 F 52 + 14 19 F'),
('020','Black/Black/Ebony','2E','4 F F F F F F F F 8 F F F F F'),
('063','Black/CharcoalArt/Yellow','D','F F 14 38 86 + + + + + + 31 + 23 2'),
('151','White/Navy/Blue','D','- 10 19 - - - 13 - - 47 - 96 - 23 -'),
('162','White/Orange/Red','D','- - 1 2 20 21 35 64 64 82 22 13 22 10 2'),
('162','White/Orange/Red','2E','- - - - - - - - - 3 - - - - -'),
('463','Navy/Navy/Biscuit','D','17 - 20 65 + + + + + + + + + F 32'),
('463','Navy/Navy/Biscuit','2E','F 1 4 F + 53 + + + + + 27 43 25 F'),
('485','NavyBlazer/FoggyDew/BlueNights','D','F F 40 60 90 + + + + + + 73 + 49 F'),
],[('277','Tofu/BlueNights/CoconutMilk','May 1, 2027')])
# Ghost Max 4 Women
table('Ghost Max 4','Women',W16,90.75,0,[
('595','Raisin/Purple/Metallic','B','- - - - - - - - - - - - - 1 - -'),
('020','Black/Black/Ebony','B','16 23 63 70 + + + + + + + + + 43 53 -'),
('020','Black/Black/Ebony','D','F 2 11 2 42 64 82 88 84 93 + 20 44 20 19 -'),
('026','Black/Folkstone/Cyber Peach','B','14 7 67 + + + + + + + + 91 90 19 8 -'),
('037','Grey/Nantucket/Rain Washed','B','2 3 8 30 + + + + + + + + 94 67 50 F'),
('037','Grey/Nantucket/Rain Washed','D','F F 19 2 12 + + 72 + 92 49 1 18 2 F F'),
('043','Black/Black/Rose Gold','B','F 16 55 + + + + + + + + + + 45 43 F'),
('043','Black/Black/Rose Gold','D','5 F F F F F F F F F F F F F F -'),
('173','White/Rose/Rutabaga','B','12 44 + + + + + + + + + + + 96 90 1'),
('173','White/Rose/Rutabaga','D','10 10 19 26 60 + + + + + + 88 + F 17 5'),
('173','White/Rose/Rutabaga','2E','- 12 18 F 38 94 + + + + + 62 60 7 32 F'),
('238','Arctic Wolf/Rose/Coconut','B','- F F F F F + + + 32 23 + F 40 39 F'),
('465','Blue/Blue/Chrome','B','- - - - - - - - - 61 - - - - - -'),
('577','Purple/Cornflower/BrightWhite','B','- F 38 85 + + + + + + + 45 69 2 F 14'),
('625','CameoBrown/CameoRose/OrangePop','B','F 1 F F F F F F F F F F F F F 2'),
('868','Cyber Peach/Grape/Bluewash','B','5 4 39 44 + + + + + + + 43 68 23 10 3'),
],[('171','Tofu/CharcoalArt/Yellow','May 1, 2027')])
# Ghost 18 Men
table('Ghost 18','Men',M15,82.50,0,[
('287','Tofu/Eucalyptus/Lemonade','D','F F F F F F F F 6 F 4 F 15 F F'),
('006','FoggyDew/BlueNights/StormGrey','D','F 13 + + + + 96 + + + + F + 29 F'),
('020','Black/Black/Ebony','D','17 1 + 83 + + + F + + F + 21 F -'),
('020','Black/Black/Ebony','2E','F F 9 F 1 10 20 2 10 2 12 14 1 1 F'),
('036','Primer Grey/Oyster Mushroom','D','F 5 6 10 F F F F F F F 12 F 5 F'),
('036','Primer Grey/Oyster Mushroom','2E','F F 1 1 F F 11 F F 5 F 32 F F F'),
('069','Grey/Spruce/Tan','D','- - - - - - - - - 13 - - - - -'),
('090','Black/Grey/White','D','F F F F F F F F 24 61 F 15 F F 5'),
('090','Black/Grey/White','2E','1 F 34 51 + 98 9 F 47 + 72 8 100 F F'),
('090','Black/Grey/White','4E','F F F F F F F F F 2 F 1 F F 1'),
('172','White/Black/Open Air','D','4 13 F 63 35 + + + + + + + + 65 41'),
('172','White/Black/Open Air','2E','1 2 6 16 50 75 + 30 + + + 34 87 19 35'),
('183','White/Spring Bud/Spruce','D','- 12 24 29 63 + + + + + + 23 88 58 17'),
('205','Chateau/Black/Morel','D','- - - - - - - - - - - 5 - - -'),
('281','Rutabaga/Tigerlily/Orange','D','- - 31 60 + + + + + + + 93 + 73 20'),
('292','Coconut/Pearl/Tigerlily','B','9 1 6 1 F F 7 3 1 7 F 5 F F 7'),
('292','Coconut/Pearl/Tigerlily','D','F 36 F 16 + + + + + + + + + F 55'),
('292','Coconut/Pearl/Tigerlily','2E','34 16 + + + + + + + + + + + 94 23'),
('292','Coconut/Pearl/Tigerlily','4E','1 F F F 23 F F 71 35 F F F 44 F F'),
('429','Navy Blazer/Red Earth/Blue','D','2 F + + + 59 + 40 + + + 96 + 15 8'),
('462','Rain Washed/Navy/Coconut','D','- - 11 14 78 39 + 50 + + + 49 + 77 -'),
('846','Tigerlily/Orange/Pearl','D','- - 26 9 35 23 58 35 + 64 22 - 27 18 3'),
])
# Ghost 18 Women
table('Ghost 18','Women',W16,82.50,0,[
('047','Grey/Morganite/Coconut','B','+ - - - - - - - - - - 17 - + 68 +'),
('020','Black/Black/Ebony','B','F F 21 36 + + + + + + + + 17 91 49 -'),
('020','Black/Black/Ebony','D','F F 19 13 35 F F F F F F + F 6 18 F'),
('058','Ebony/Folkstone/Metallic','B','11 F 11 F F F F F F F F F F 20 F F'),
('058','Ebony/Folkstone/Metallic','D','F F 5 42 75 + + + + + + + 82 6 15 6'),
('080','Black/Mulled Grape/Peach','B','- - 4 33 99 + + + + + 17 - 22 20 10 -'),
('087','Silver/Cornflower/Bluewash','B','+ + F F F F F F F F F F + + + +'),
('090','Black/Grey/White','B','F F 10 F F F F F F + + + F + + F'),
('090','Black/Grey/White','D','1 1 F F F 23 F F + + + + 78 56 38 1'),
('090','Black/Grey/White','2E','- 8 91 53 + + + + + + + + + 39 46 39'),
('105','White/Black/Rose Gold','2A','F F F 8 F 2 13 13 11 8 F 6 3 6 5 F'),
('105','White/Black/Rose Gold','B','F F F F F + + + + + + + + + + 8'),
('105','White/Black/Rose Gold','D','F F 2 4 F F - - - F F + 61 - 6 -'),
('105','White/Black/Rose Gold','2E','F 1 15 F 35 69 87 77 75 51 44 5 24 17 11 7'),
('107','Coconut/Coffee/Fuchsia','B','F F 9 19 F F + + + + + + + 91 61 -'),
('161','Star White/Cyber Peach/Grey','B','36 7 + + + + + + + + + + + + + 5'),
('161','Star White/Cyber Peach/Grey','D','F F 33 69 + + + + + + + + 96 36 16 4'),
('231','Coconut/Red/Blue','B','- - - - - - - - - - - 1 - - - -'),
('298','CoconutMilk/Tofu/CameoBrown','B','F F F F F F + 93 F F F F F F F F'),
('440','Navy/Rain Washed/Coconut','B','F F 77 74 + + + 5 F + + F 45 F F F'),
('473','Nantucket/Tigerlily/Coconut','B','- - - - - - - - - - - 34 - - 18 -'),
('857','Peach/Grape/Coconut','B','39 23 58 3 31 32 4 4 6 3 3 - - 44 29 21'),
])
# Glycerin 23 Men
table('Glycerin 23','Men',M15,96.25,20,[
('177','White/Navy/Orange','D','+ + + + + + + + + + + + + + +'),
('020','Black/Black/Ebony','D','- - + + 42 + + - + + 48 + - - -'),
('020','Black/Black/Ebony','2E','- - 5 10 23 75 + - 44 + + + - - -'),
('039','Black/Cyber Yellow/Nightlife','D','75 + + + + + + + + + + + + + +'),
('050','Weathervane/Bombay Brown/Clear','D','9 4 21 2 65 64 + + + + + 66 47 - 1'),
('061','Turbulence/Ebony/Clear','D','- - 1 - 38 27 46 - 19 12 - 28 - - -'),
('090','Black/Grey/White','D','- 95 - 92 + + + + + + + 23 + - -'),
('090','Black/Grey/White','2E','- - - - - - 84 5 + + 100 - - - 3'),
('096','Grey/Blackened Pearl/Black','D','- - + + + + + + + + + + + - -'),
('096','Grey/Blackened Pearl/Black','2E','- - + + + + + + + + + + + 35 -'),
('096','Grey/Blackened Pearl/Black','4E','- - 8 - 4 24 24 - 1 20 19 - - - -'),
('154','White/Phantom/Green Gecko','D','6 99 - + - + 1 + - + 89 10 - 3 -'),
('163','White/Rain/Baltic Sea','D','+ + + 21 + + + - - + + + 91 + +'),
('176','Coconut/Bleached Sand/Grey','D','8 - + + 93 + + + + + + + + + -'),
('187','White/Black/Gum','D','- - - + + + + + + + + + + 17 14'),
('187','White/Black/Gum','2E','- - - - 21 18 36 36 46 80 74 - 48 - -'),
('420','Blue/Spellbound/Starfish','D','9 - - - - - - - - - - - - - -'),
])
# Glycerin 23 Women
table('Glycerin 23','Women',W15,96.25,20,[
('822','Coral/Peach/Spellbound','B','1 - - - - - - - - - - - - - -'),
('020','Black/Black/Ebony','B','- - - - - - + + + + 56 - - - -'),
('020','Black/Black/Ebony','D','- - 13 - 7 - - - 7 - - - - - -'),
('072','Black/Peach/Nightlife','B','1 2 1 - 1 - - - - - 1 7 94 3 4'),
('090','Black/Grey/White','B','- - + + + + + + + + + + + + +'),
('090','Black/Grey/White','D','- - - - 2 - - 2 - - - - - - -'),
('111','White/Phantom/Cyber Pink','B','- - 75 - + 100 - 21 - - - - - - -'),
('133','White/Harbor Mist/Metallic','B','- - + + + + + + + + + + + 5 70'),
('133','White/Harbor Mist/Metallic','D','- - + + + + + + + + + + + 72 55'),
('174','White/Mulled Grape/Clear','B','- - 3 - 6 - - - - - - - - - 46'),
('192','White/Black/Biscuit','B','- - - - - - - - - - 6 3 - - 4'),
('192','White/Black/Biscuit','D','- - - - - - - 3 4 2 3 - 2 - -'),
('198','Coconut/Sand/Skyway','B','- - - - 6 - - 14 - - - - - 2 -'),
('453','Spellbound/Yucca/Pink','B','- - - + - - - - - + + - + 4 -'),
('453','Spellbound/Yucca/Pink','D','- - - - - - - - - + + - 54 2 -'),
('453','Spellbound/Yucca/Pink','2E','- - - - - - - - - - - - - - 4'),
])
# Launch 12 Women
table('Launch 12','Women',W15,66.00,25,[
('018','Black/Luminary/Oyster','B','- - 35 + + + + + + + + - 26 - -'),
('090','Black/Grey/White','B','- - 1 - - - - - - - - 4 - - -'),
('103','Bluewash/Pink','B','- - 8 66 20 86 + + + 23 61 - 19 - -'),
('175','White/Open Air/Nightlife','B','- - 3 - - - - - - - - - 4 - 1'),
('198','Coconut/Sand/Skyway','B','10 2 F - - - - - - - + 62 29 40 5'),
('443','Rainwashed/Nantucket/Chrome','B','2 - - - - - - - - - - - - - -'),
('834','Peach/Coconut/Peach Echo','B','- - 69 + + + + + + + + 1 + - -'),
])
# Launch 12 Men
table('Launch 12','Men',M15,66.00,25,[
('007','Black/Cyber Yellow/Oyster','D','- - - - - - 64 82 59 - - - - - -'),
('090','Black/Grey/White','D','- - - - + + + + + + 2 - + - -'),
('164','White/Rainwashed/Nightlife','D','2 3 4 2 - 1 - 6 - 2 - 2 6 - 2'),
('190','Oyster/White/Phantom','D','F F F F F + + + + + + - 2 F -'),
('306','Gray Mist/Green','D','- - 2 6 94 + + + + + + - 68 - -'),
('433','Moonlight/Black/Orange','D','- 7 34 51 - - - - - - - F - - -'),
('697','Tigerlily/Blackened Pearl','D','- - - - - - - - 5 - - - - - -'),
])
# Adrenaline GTS 26 Men
table('Adrenaline GTS 26','Men',M15,85.25,0,[
('286','Tofu/Lemonade/FieryCoral','D','- - 13 6 F - - - - - - 3 F 18 F'),
('020','Black/Black/Ebony','B','- - 33 18 32 23 21 24 26 1 3 - 1 - -'),
('020','Black/Black/Ebony','D','4 57 + + + + + + + 4 + + F 6 -'),
('020','Black/Black/Ebony','2E','F F + + + + + + + + + 84 + + F'),
('020','Black/Black/Ebony','4E','15 - 33 44 49 90 + + + + + 29 + 19 -'),
('025','Primer/Marlin/Ebony','B','- - 16 14 18 22 24 28 58 33 60 14 44 F F'),
('025','Primer/Marlin/Ebony','D','2 83 + + + + + + + + + + + + 19'),
('025','Primer/Marlin/Ebony','2E','F 25 + + + + + + + + + + + + F'),
('025','Primer/Marlin/Ebony','4E','42 21 52 42 2 17 21 25 42 F 47 61 F F 14'),
('079','Blanc/Mist/TechnoBlue','D','1 15 + + + + + + + + + + + + 29'),
('079','Blanc/Mist/TechnoBlue','2E','49 23 9 6 F F F F F F F F F F 19'),
('090','Black/Grey/White','D','F 2 + + + + + + + + + + + 70 3'),
('090','Black/Grey/White','2E','21 20 13 23 81 + + + + 72 + F 45 7 6'),
('187','White/Black/Gum','D','19 81 + + + + + + + + + + + + 66'),
('187','White/Black/Gum','2E','40 52 + + + + + + + + + 18 + + 46'),
('449','Navy/Marlin/PatinaGreen','D','F 4 + + + + + + + + + + + F 18'),
('449','Navy/Marlin/PatinaGreen','2E','F F 41 42 100 + + + + + + F + 41 10'),
],[('083','Ebony/Saltwater/AcidLime','Jul 1, 2027'),('095','WhiteSand/Orange/Ebony','Jun 1, 2027'),('124','White/ChateauGrey/Mahogany','Jun 1, 2027'),('252','Coconut/Demitasse/Green','Jul 15, 2027')])
# Adrenaline GTS 26 Women
table('Adrenaline GTS 26','Women',W16,85.25,0,[
('460','Cornflower/Silver/Purple','B','F F F F F F F 60 F F F + F F 9 F'),
('460','Cornflower/Silver/Purple','D','- F 23 39 61 89 + 91 + 64 86 1 21 F F 1'),
('020','Black/Black/Ebony','B','F 19 14 + + + + + + + + + + 44 65 20'),
('020','Black/Black/Ebony','D','F F 37 25 28 23 63 73 62 + + F F F F -'),
('090','Black/Grey/White','2A','- - F F F F F F F F 7 F F F F -'),
('090','Black/Grey/White','B','F F + + + + + + + + + F + F F F'),
('090','Black/Grey/White','D','6 F 77 83 + + + + + + + 6 60 F 28 7'),
('090','Black/Grey/White','2E','1 F 2 1 36 41 87 78 94 86 53 34 25 F F -'),
('136','Blanc/VioletIce/HyperIris','2A','- - 4 4 14 24 60 70 50 76 72 13 29 8 25 8'),
('136','Blanc/VioletIce/HyperIris','B','- F + + + + + + + + + + + - 43 -'),
('136','Blanc/VioletIce/HyperIris','D','F F + 47 + + + + + + + 7 + 2 8 -'),
('136','Blanc/VioletIce/HyperIris','2E','2 2 27 33 58 + + + + + 100 51 42 2 5 22'),
('187','White/Black/Gum','B','F F 43 69 + + + + + + + + + 14 + 6'),
('187','White/Black/Gum','D','- 11 + + + + + + + + + + 72 37 40 12'),
('471','Navy/Cornflower/Pink','B','F F F F + + + + + + + F 11 F F -'),
('471','Navy/Cornflower/Pink','D','F F 57 26 + + + + + + + F F F F F'),
('667','Cameo/Cameo/Orange','B','2 1 7 24 + + + + + + + 40 75 12 17 F'),
],[('263','Coconut/Demitasse/Pink','Jul 15, 2027'),('458','Saltwater/White/BlueRadiance','Jun 1, 2027'),('641','Carinaria/Mahogany/Coconut','Jul 1, 2027')])
# Hyperion 3 Men: last-minute sale, stock checked Dec 11, 2026 (FastTrack screenshot; sizes beyond 12.0 were off-screen, treated as none)
table('Hyperion 3','Men',M15,77.00,35,[
('767','Luminary/Black/Yellow','D','- 12 - 22 - 11 - 4 - - - - - - -'),
],lm='Dec 11')

# price-only list from Bobby's "Popular shoes" PDF (WSP, discount %)
PRICES=[
("Launch 12",66.00,25),("Ghost Max 4",90.75,0),("Ghost 18",82.50,0),("Glycerin 23",96.25,20),
("Adrenaline GTS 26",85.25,0),("Adrenaline GTS 25",85.25,35),("Glycerin GTS 23",99.00,25),("Glycerin Max 2",110.00,35),
("Ghost Amp",82.50,0),("Ghost Trail",82.50,25),("Hyperion 3",77.00,35),("Hyperion Max 4",110.00,0),("Hyperion Max 3",110.00,35),("Glycerin Max 3",110.00,0),
("Hyperion Elite 5",151.25,35),("Hyperion Elite 6",151.25,0),("Hyperion Elite MD",99.00,35),
("Revel 9",55.00,0),("Glycerin Flex",93.50,30),("Cascadia 19",82.50,35),("Cascadia 20",88.00,0)]
RRP={"Launch 12":120,"Glycerin Max 2":200,"Adrenaline GTS 25":155,"Adrenaline GTS 26":155,"Hyperion Max 3":200,"Hyperion Max 4":200,"Glycerin Max 3":200,"Glycerin 23":175,
"Ghost 18":150,"Glycerin GTS 23":180,"Ghost Amp":150,"Hyperion 3":140,"Ghost Trail":150,"Hyperion Elite 6":275,"Hyperion Elite 5":275,"Hyperion Elite MD":180,
"Revel 9":100,"Glycerin Flex":170,"Cascadia 19":150,"Cascadia 20":160,"Ghost Max 4":165}  # RRP USD from the weekly Popular Shoes PDF
# Shoes shown on the site but marked out of stock and not orderable (stock tab, Any other shoe, sales strip).
# Remove a name from this set to make it orderable again; its stock table, price, photo and description stay as they are.
OUT_OF_STOCK={"Hyperion 3"}  # Dec 11, 2026: Henry says Hyperion 3 is out of stock
def net(w,d): return round(w*(1-d/100)+1e-9,2)
if __name__=='__main__':
    for x in T: x['rrp']=RRP.get(x['shoe']); x['oos']=x['shoe'] in OUT_OF_STOCK
    out={'asof':'Nov 29, 2026','tables':T,
      'prices':[{'shoe':s,'wsp':w,'disc':d,'net':net(w,d),'rrp':RRP.get(s),'oos':s in OUT_OF_STOCK} for s,w,d in PRICES]}
    json.dump(out,open('stock.json','w'),separators=(',',':'))
    import os; print(os.path.getsize('stock.json'),'bytes')
    for t in T: print(t['shoe'],t['gender'],len(t['colors']),'colors',net(t['wsp'],t['disc']))

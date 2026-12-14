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
('227','Arctic Wolf/Navy/Coconut','D','35 50 75 + + + + + + + + + + 63 +'),
('004','Black/Folkstone/Open Air','D','7 - 76 100 + + + + + + + + + 66 13'),
('015','Grey/Grey/Ebony','D','32 29 31 46 + + + + + + + + + 47 75'),
('015','Grey/Grey/Ebony','2E','F F 4 F 12 F F 25 50 81 19 + F F F'),
('015','Grey/Grey/Ebony','4E','F 3 F F F F 24 F 17 F F 19 F F F'),
('020','Black/Black/Ebony','D','3 8 F 20 F 84 8 F + 12 F + F F F'),
('063','Black/CharcoalArt/Yellow','D','F F 14 35 84 98 + + + + + 25 + 20 2'),
('151','White/Navy/Blue','D','- - 1 - - - 3 - - 42 - 88 - 21 -'),
('162','White/Orange/Red','D','- - - 1 16 17 30 57 61 80 18 13 14 5 -'),
('463','Navy/Navy/Biscuit','D','15 - 19 68 + + + + + + + + + F 43'),
('463','Navy/Navy/Biscuit','2E','F F F F 90 17 + 12 + + + 21 38 F F'),
('485','NavyBlazer/FoggyDew/BlueNights','D','- F 23 39 57 97 86 86 + 97 + 57 + 35 F'),
],[('277','Tofu/BlueNights/CoconutMilk','May 1, 2027')])
# Ghost Max 4 Women
table('Ghost Max 4','Women',W16,90.75,0,[
('020','Black/Black/Ebony','B','14 23 78 87 + + + + + + + + + 46 48 -'),
('020','Black/Black/Ebony','D','1 1 6 F 1 30 18 F 4 52 71 F 21 15 10 -'),
('026','Black/Folkstone/Cyber Peach','B','10 7 61 95 + + + + + + + 85 70 12 5 -'),
('037','Grey/Nantucket/Rain Washed','B','9 14 F 20 42 F 76 + + + + + 63 68 49 F'),
('037','Grey/Nantucket/Rain Washed','D','1 1 12 F F 19 + 10 + 45 29 F 10 F F F'),
('043','Black/Black/Rose Gold','B','2 19 61 + + + + + + + + + 86 35 35 F'),
('043','Black/Black/Rose Gold','D','3 F F F F F F F F F F F F F F -'),
('173','White/Rose/Rutabaga','B','10 29 + + + + + + + + + + + 95 89 -'),
('173','White/Rose/Rutabaga','D','1 19 18 1 37 + + + + + + 92 + 4 15 3'),
('173','White/Rose/Rutabaga','2E','F 8 19 2 31 87 + + + + + 60 53 7 33 F'),
('238','Arctic Wolf/Rose/Coconut','B','- F F F F F 27 + + F F + F 41 29 F'),
('465','Blue/Blue/Chrome','B','- - - - - - - - - 24 - - - - - -'),
('577','Purple/Cornflower/BrightWhite','B','- F 51 + + + + + + + + 61 + 2 F 10'),
('625','CameoBrown/CameoRose/OrangePop','B','1 7 F 8 21 18 F 19 F 12 10 F F F F 2'),
('868','Cyber Peach/Grape/Bluewash','B','3 4 37 44 + + + + + + + 42 67 22 8 3'),
],[('171','Tofu/CharcoalArt/Yellow','May 1, 2027')])
# Ghost 18 Men
table('Ghost 18','Men',M15,82.50,0,[
('287','Tofu/Eucalyptus/Lemonade','D','F F F 14 37 39 55 52 47 52 25 8 21 F F'),
('006','FoggyDew/BlueNights/StormGrey','D','F 6 + + + + 55 92 92 + + F + 12 F'),
('020','Black/Black/Ebony','D','16 F + 100 + + + F + + 37 + 3 F -'),
('020','Black/Black/Ebony','2E','F F 8 1 13 F 4 F F 4 F F F 1 F'),
('036','Primer Grey/Oyster Mushroom','D','F 9 7 74 34 4 33 F F 8 F 12 10 21 1'),
('036','Primer Grey/Oyster Mushroom','2E','F F 2 3 7 F 18 F F 10 5 28 F 3 F'),
('090','Black/Grey/White','D','18 29 + + + + + + + + + + + 81 17'),
('090','Black/Grey/White','2E','F F 11 15 79 5 F F F + F F 49 F F'),
('090','Black/Grey/White','4E','F F F F F F 29 22 F F F F F F F'),
('172','White/Black/Open Air','D','11 33 68 + + + + + + + + + + + 48'),
('172','White/Black/Open Air','2E','2 F 23 31 70 71 + 18 + + + 51 71 37 22'),
('183','White/Spring Bud/Spruce','D','- 4 22 22 60 + + + + + + 24 83 58 16'),
('281','Rutabaga/Tigerlily/Orange','D','- - 24 48 + + + + + + + 84 + 62 17'),
('292','Coconut/Pearl/Tigerlily','B','9 - 7 2 3 10 12 7 7 2 7 6 6 3 5'),
('292','Coconut/Pearl/Tigerlily','D','F 41 F 29 + + + + + + + + + F 54'),
('292','Coconut/Pearl/Tigerlily','2E','16 1 85 93 + + + + + + + + + 84 14'),
('292','Coconut/Pearl/Tigerlily','4E','1 F F F 19 1 F 29 31 F 8 F 1 F F'),
('429','Navy Blazer/Red Earth/Blue','D','11 13 + + + 18 + 11 + + + 57 + 13 1'),
('462','Rain Washed/Navy/Coconut','D','- - 1 - 35 - 91 - + 85 94 33 + 53 -'),
('846','Tigerlily/Orange/Pearl','D','- - 6 - - - 16 - 58 33 - - 20 - -'),
])
# Ghost 18 Women
table('Ghost 18','Women',W16,82.50,0,[
('047','Grey/Morganite/Coconut','B','97 - - - - - - - - - - - - + 54 +'),
('020','Black/Black/Ebony','B','F 7 29 34 + + + + + + + + 1 87 42 -'),
('020','Black/Black/Ebony','D','F F F F F F F F F 1 F + F 5 8 F'),
('058','Ebony/Folkstone/Metallic','B','F F F F F F F F F F F F F 5 F F'),
('058','Ebony/Folkstone/Metallic','D','F 1 F F F 6 F F F F 23 F F F F 1'),
('080','Black/Mulled Grape/Peach','B','- - 4 19 74 + + 85 20 + - - 1 14 - -'),
('087','Silver/Cornflower/Bluewash','B','+ + F F F F + + + + 1 2 + + + +'),
('090','Black/Grey/White','B','F F F F F F F F F + + + F + + F'),
('090','Black/Grey/White','D','3 F F F F F F F 89 + 89 + 62 53 29 F'),
('090','Black/Grey/White','2E','- 9 89 42 + + + + + + + + + 40 47 37'),
('105','White/Black/Rose Gold','2A','F F F 5 F F 4 5 F 4 5 F F 1 1 F'),
('105','White/Black/Rose Gold','B','F F F F F 67 + + + + + + + + + 8'),
('105','White/Black/Rose Gold','D','6 45 75 66 27 F - - - F F + + - 1 -'),
('105','White/Black/Rose Gold','2E','F 2 14 F 29 67 84 77 74 50 39 8 20 17 13 7'),
('107','Coconut/Coffee/Fuchsia','B','5 28 + + 30 80 + + + + + + + 89 63 -'),
('161','Star White/Cyber Peach/Grey','B','13 - 72 + + + + + + + + + + + + 5'),
('161','Star White/Cyber Peach/Grey','D','F F 42 97 + + + + + + + + 96 35 13 3'),
('298','CoconutMilk/Tofu/CameoBrown','B','F F F F F F 15 F F F F F F F F 1'),
('440','Navy/Rain Washed/Coconut','B','F F 55 17 + + 13 F F + 83 F F F F -'),
('473','Nantucket/Tigerlily/Coconut','B','- - - - - - - - - - - - - - 8 -'),
('857','Peach/Grape/Coconut','B','38 19 54 - 1 - - - - - - - - 38 27 20'),
])
# Glycerin 23 Men
table('Glycerin 23','Men',M15,96.25,20,[
('177','White/Navy/Orange','D','+ + 51 79 + 99 + 7 + + + 34 + 53 +'),
('020','Black/Black/Ebony','D','- - 4 2 1 - - 3 10 7 - + - - -'),
('020','Black/Black/Ebony','2E','- - - - 1 - 2 2 - - 1 + - - -'),
('039','Black/Cyber Yellow/Nightlife','D','70 67 + + + + + + + + + + + + +'),
('090','Black/Grey/White','D','- - 1 54 + + + + + + + 2 + - -'),
('096','Grey/Blackened Pearl/Black','D','- - + + - + + - + + + + - - -'),
('096','Grey/Blackened Pearl/Black','2E','- - + - + + + + + + 100 + - - -'),
('154','White/Phantom/Green Gecko','D','- 85 - 79 - 52 - - - 29 22 - - - -'),
('163','White/Rain/Baltic Sea','D','+ + - - - - - - - - - - - - +'),
('176','Coconut/Bleached Sand/Grey','D','5 43 + + - + + + + + + + + + -'),
('187','White/Black/Gum','D','- - 3 - + - 27 - - + - + - - 1'),
('420','Blue/Spellbound/Starfish','D','- - 8 5 15 14 18 16 13 21 - - 16 - -'),
])
# Glycerin 23 Women
table('Glycerin 23','Women',W15,96.25,20,[
('020','Black/Black/Ebony','B','- - - - - 11 - - 2 - - - - - -'),
('072','Black/Peach/Nightlife','B','- - 2 - 1 1 - 2 - - - - - 2 -'),
('090','Black/Grey/White','B','- - - 98 + + - + - + + - + 73 18'),
('111','White/Phantom/Cyber Pink','B','- - 36 - - - - - - - - - - - -'),
('133','White/Harbor Mist/Metallic','B','- - - + + + + + + + + + + 2 60'),
('133','White/Harbor Mist/Metallic','D','- - + - + + + + + + + + + 15 -'),
('174','White/Mulled Grape/Clear','B','- - - - 4 4 - 9 1 2 - - - - -'),
('198','Coconut/Sand/Skyway','B','- - - - - - - - - 2 - - - - -'),
('453','Spellbound/Yucca/Pink','2E','- - - - - - - - - - - - - - 1'),
('519','Elderberry/Peppercorn/Clear','B','- - - - - - 2 - - - - - - - -'),
])
# Launch 12 Women
table('Launch 12','Women',W15,66.00,35,[
('018','Black/Luminary/Oyster','B','- - 34 + + + + + + + + - 25 - -'),
('103','Bluewash/Pink','B','- - 8 61 22 85 + + + 26 62 - 20 - -'),
('198','Coconut/Sand/Skyway','B','16 42 73 - - - - - - 24 + 66 36 44 7'),
('443','Rainwashed/Nantucket/Chrome','B','4 4 49 - - - - - - - - - - - -'),
('834','Peach/Coconut/Peach Echo','B','- - 68 + + + + + + + + - + - -'),
])
# Launch 12 Men
table('Launch 12','Men',M15,66.00,35,[
('306','Gray Mist/Green','D','- - - - 82 + + + + + + - 67 - -'),
('090','Black/Grey/White','D','- - - - + + + + + 89 + - + - -'),
('164','White/Rainwashed/Nightlife','D','- 1 5 2 1 3 - - - 6 - - 8 - -'),
('190','Oyster/White/Phantom','D','F + F 13 11 + + + + 84 96 12 7 F -'),
('433','Moonlight/Black/Orange','D','- F 32 47 23 32 34 - - 28 - F - - -'),
])
# Adrenaline GTS 26 Men
table('Adrenaline GTS 26','Men',M15,85.25,0,[
('286','Tofu/Lemonade/FieryCoral','D','4 3 18 7 F F F F F F F 4 9 22 F'),
('020','Black/Black/Ebony','B','- - 30 18 28 23 22 20 30 4 10 F 7 F 2'),
('020','Black/Black/Ebony','D','7 46 49 F F 22 F F F F F + F F 1'),
('020','Black/Black/Ebony','2E','F F 58 36 + + + + + + + - + - F'),
('020','Black/Black/Ebony','4E','9 2 26 42 + + + + + + + 27 36 F -'),
('025','Primer/Marlin/Ebony','B','- - 18 29 55 62 74 73 87 55 83 9 45 F F'),
('025','Primer/Marlin/Ebony','D','2 66 + + + + + + + + + + + + 3'),
('025','Primer/Marlin/Ebony','2E','4 20 + + + + + + + + + + + + F'),
('025','Primer/Marlin/Ebony','4E','44 22 43 60 68 + + + + 75 + 53 63 4 3'),
('079','Blanc/Mist/TechnoBlue','D','6 - + + + + + + + + + + + 89 25'),
('079','Blanc/Mist/TechnoBlue','2E','42 16 11 10 F F F F F F F 1 F 3 6'),
('090','Black/Grey/White','D','3 14 + + + + + + + + + + + 70 2'),
('090','Black/Grey/White','2E','34 28 F F 27 + 82 + + 59 96 F 47 F 11'),
('187','White/Black/Gum','D','23 67 + + + + + + + + + + + + 58'),
('187','White/Black/Gum','2E','37 37 + + + + + + + 44 + + 32 F F'),
('449','Navy/Marlin/PatinaGreen','D','F F 48 72 + + + + + + 96 53 F F F'),
('449','Navy/Marlin/PatinaGreen','2E','F F 29 31 85 97 + 80 + + + F + 33 -'),
],[('083','Ebony/Saltwater/AcidLime','Jul 1, 2027'),('095','WhiteSand/Orange/Ebony','Jun 1, 2027'),('124','White/ChateauGrey/Mahogany','Jun 1, 2027'),('252','Coconut/Demitasse/Green','Jul 15, 2027')])
# Adrenaline GTS 26 Women
table('Adrenaline GTS 26','Women',W16,85.25,0,[
('460','Cornflower/Silver/Purple','B','F F F F F F 22 + + F F 63 F F 2 F'),
('460','Cornflower/Silver/Purple','D','- F 29 38 78 81 + 59 74 71 67 F F F F -'),
('020','Black/Black/Ebony','B','F 12 + + + + + + + + + + + 29 52 15'),
('020','Black/Black/Ebony','D','F F 56 71 + + + + + + + 16 26 F F -'),
('090','Black/Grey/White','2A','- - F 5 24 38 50 50 35 38 34 19 7 15 20 -'),
('090','Black/Grey/White','B','F - 53 + + + + + + + + F 99 F F F'),
('090','Black/Grey/White','D','F F 68 74 + + + + + + + 3 38 1 13 4'),
('090','Black/Grey/White','2E','1 1 10 30 74 + + + + + + 51 44 11 6 F'),
('136','Blanc/VioletIce/HyperIris','2A','- - 5 3 20 33 34 62 25 42 58 F 10 6 22 5'),
('136','Blanc/VioletIce/HyperIris','B','F F + + + + + + + + + + + F 40 -'),
('136','Blanc/VioletIce/HyperIris','D','F F + 2 23 + + + + + + F F 7 5 -'),
('136','Blanc/VioletIce/HyperIris','2E','4 5 26 47 83 + + + + + + 65 51 19 8 17'),
('187','White/Black/Gum','B','1 11 68 + + + + + + + + + + 8 94 F'),
('187','White/Black/Gum','D','F 2 + + + + + + + + + + + 37 35 11'),
('471','Navy/Cornflower/Pink','B','3 F 49 F + + + + + + + F 51 F 19 -'),
('471','Navy/Cornflower/Pink','D','F F 56 5 44 F 92 F F F F F F F F F'),
('667','Cameo/Cameo/Orange','B','F F 2 17 + + + + + + + 13 66 - 12 F'),
],[('263','Coconut/Demitasse/Pink','Jul 15, 2027'),('458','Saltwater/White/BlueRadiance','Jun 1, 2027'),('641','Carinaria/Mahogany/Coconut','Jul 1, 2027')])
# Hyperion 3 Men: last-minute sale, stock checked Dec 11, 2026 (FastTrack screenshot; sizes beyond 12.0 were off-screen, treated as none)
table('Hyperion 3','Men',M15,77.00,35,[
('767','Luminary/Black/Yellow','D','- 12 - 22 - 11 - 4 - - - - - - -'),
],lm='Dec 11')

# price-only list from Bobby's "Popular shoes" PDF (WSP, discount %)
PRICES=[
("Launch 12",66.00,35),("Ghost Max 4",90.75,0),("Ghost 18",82.50,0),("Glycerin 23",96.25,20),
("Adrenaline GTS 26",85.25,0),("Adrenaline GTS 25",85.25,35),("Glycerin GTS 23",99.00,20),("Glycerin Max 2",110.00,35),
("Ghost Amp",82.50,0),("Ghost Trail",82.50,25),("Hyperion 3",77.00,35),("Hyperion Max 4",110.00,0),("Hyperion Max 3",110.00,35),("Glycerin Max 3",110.00,0),
("Hyperion Elite 5",151.25,35),("Hyperion Elite 6",151.25,0),("Hyperion Elite MD",99.00,35),
("Revel 9",55.00,0),("Glycerin Flex",93.50,35),("Cascadia 19",82.50,35),("Cascadia 20",88.00,0)]
RRP={"Launch 12":120,"Glycerin Max 2":200,"Adrenaline GTS 25":155,"Adrenaline GTS 26":155,"Hyperion Max 3":200,"Hyperion Max 4":200,"Glycerin Max 3":200,"Glycerin 23":175,
"Ghost 18":150,"Glycerin GTS 23":180,"Ghost Amp":150,"Hyperion 3":140,"Ghost Trail":150,"Hyperion Elite 6":275,"Hyperion Elite 5":275,"Hyperion Elite MD":180,
"Revel 9":100,"Glycerin Flex":170,"Cascadia 19":150,"Cascadia 20":160,"Ghost Max 4":165}  # RRP USD from the weekly Popular Shoes PDF
# Shoes shown on the site but marked out of stock and not orderable (stock tab, Any other shoe, sales strip).
# Remove a name from this set to make it orderable again; its stock table, price, photo and description stay as they are.
OUT_OF_STOCK={"Hyperion 3"}  # Dec 11, 2026: Henry says Hyperion 3 is out of stock
def net(w,d): return round(w*(1-d/100)+1e-9,2)
if __name__=='__main__':
    for x in T: x['rrp']=RRP.get(x['shoe']); x['oos']=x['shoe'] in OUT_OF_STOCK
    import os as _os
    _cd='../img/colors'
    out={'asof':'Dec 14, 2026','cimg':sorted(f[:-4] for f in _os.listdir(_cd)) if _os.path.isdir(_cd) else [],'tables':T,
      'prices':[{'shoe':s,'wsp':w,'disc':d,'net':net(w,d),'rrp':RRP.get(s),'oos':s in OUT_OF_STOCK} for s,w,d in PRICES]}
    json.dump(out,open('stock.json','w'),separators=(',',':'))
    import os; print(os.path.getsize('stock.json'),'bytes')
    for t in T: print(t['shoe'],t['gender'],len(t['colors']),'colors',net(t['wsp'],t['disc']))

"""Durchstanzen, Skript Teil 5 „Platten mit Durchstanzbewehrung – Bemessung nach Norm“, Teil 6 „Berechnungsbeispiel mit
Durchstanzbewehrung nach Norm“, Teil 7 „Durchstanzbewehrung nach Zulassung – Dübelleisten“ und das Vorlesungsbeispiel
„Tiefgarage – Nachweis von Flachdecken bei Biege- und Querkraftbeanspruchung“ (hier Teil 8).

Quellen: Vorlesungsskripte Betonbau IV (nach Finckh, Stahlbetonkonstruktion, Abschn. 7.6–7.8, S. 308–336; DIN EN 1992-1-1
mit NA; ETA-13/0076, EOTA TR060). Folien wie im Skript; Texte eigene Formulierungen. Läuft nach durchstanzen_teil34.py.
"""
import json
from pathlib import Path

ZIEL = Path(__file__).resolve().parent.parent / "content" / "03_durchstanzen.json"
TEILE = [{"id": "5", "titel": "Teil 5 · Durchstanzbewehrung nach Norm", "quelle": "Skript Durchstanzen Teil 5"},
         {"id": "6", "titel": "Teil 6 · Beispiel Eckstütze mit Bügeln", "quelle": "Skript Durchstanzen Teil 6"},
         {"id": "7", "titel": "Teil 7 · Dübelleisten nach Zulassung", "quelle": "Skript Durchstanzen Teil 7"},
         {"id": "8", "titel": "Teil 8 · Beispiel Tiefgarage", "quelle": "Vorlesungsbeispiel Tiefgarage"}]

KARTEN = {
    "5": [
        ("3–4", "Wann braucht man Durchstanzbewehrung?",
         "Wenn $v_{Ed} > v_{Rd,c}$ ist. Die Bewehrung nimmt die Zugkräfte aus den Schubrissen auf. Bügelartige Bewehrung ist in DIN EN 1992-1-1 geregelt (Platte mindestens 200 mm dick); Dübelleisten und Gitterträger brauchen eine Zulassung."),
        ("6–9", "Drei Versagensarten mit Durchstanzbewehrung",
         "1. Betondruckzone am Stützenanschnitt versagt: $v_{Rd,max}$. 2. Die Durchstanzbewehrung versagt: $v_{Rd,cs}$. 3. Durchstanzen außerhalb des bewehrten Bereichs: $v_{Rd,c}$. Alle drei sind nachzuweisen."),
        ("8", "Grenze der Tragfähigkeitssteigerung",
         "$v_{Rd,max}$ lässt sich durch mehr Bewehrung nicht erhöhen. Gegenüber der Platte ohne Durchstanzbewehrung bringen Bügel etwa +50 %, Gitterträger bis etwa +110 %."),
        ("10", "Hochhängefachwerk",
         "Grundlage des Normmodells: Druckstreben laufen von der Stütze schräg nach oben, die Durchstanzbewehrung hängt die Last in die Druckzone hoch. Am Stützenanschnitt versagt der Beton auf Druck ($v_{Rd,max}$), außerhalb der Bewehrung auf Zug ($v_{Rd,c}$)."),
        ("11–12", "Ablauf mit Durchstanzbewehrung",
         "$V_{Ed}$ und $\\beta$ → $u_1$ in $2d$ → $v_{Ed}$ mit $v_{Rd,c}$ vergleichen → falls nicht erfüllt: $v_{Ed} \\le v_{Rd,max}$ prüfen → äußeren Rundschnitt $u_{out}$ → Bewehrungsreihen festlegen → $A_{sw}$ je Reihe → Konstruktionsregeln."),
        ("13–14", "Maximaler Durchstanzwiderstand",
         "Bügel nach Norm: $v_{Ed,u1} \\le v_{Rd,max} = 1{,}4\\,v_{Rd,c}$. Bei Überschreitung hilft keine zusätzliche Durchstanzbewehrung – Längsbewehrung, Betongüte oder Abmessungen anpassen. Bei Zulassungen gelten deren Faktoren."),
        ("15–16", "Äußerer Rundschnitt",
         "$u_{out} = \\beta\\,V_{Ed}/(d\\,v_{Rd,c})$: Ab hier ist keine Durchstanzbewehrung mehr nötig. Aus $u_{out}$ wird sein Abstand zur Stütze geometrisch zurückgerechnet; die äußerste Reihe liegt höchstens $1{,}5\\,d$ innerhalb von $u_{out}$."),
        ("17–19", "Abstände der Bewehrungsreihen",
         "Erste Reihe $0{,}3d$ bis $0{,}5d$ vom Stützenrand (zu weit: der Riss läuft innen vorbei; zu nah: Bügel nicht verankert). Radialer Reihenabstand $s_r \\le 0{,}75d$. Äußerste Reihe höchstens $1{,}5d$ vor $u_{out}$."),
        ("21", "Bügelartige Durchstanzbewehrung",
         "Geschlossene Bügel oder offene Hutbügel, die die Druckzone und die Zuglängsbewehrung umfassen. Die Reihen werden vor der Mengenermittlung festgelegt."),
        ("22–23", "Nachweis der Durchstanzbügel",
         "$v_{Rd,cs} = 0{,}75\\,v_{Rd,c} + 1{,}5\\,\\dfrac{d}{s_r}\\,\\dfrac{A_{sw}\\,f_{ywd,ef}\\,\\sin\\alpha}{u_1\\,d}$ mit $f_{ywd,ef} = 250 + 0{,}25\\,d \\le f_{ywd}$ ($d$ in mm). Vertikale Bügel: $\\sin\\alpha = 1$."),
        ("24–25", "Anpassung der ersten beiden Reihen",
         "Der Grundwert $A_{sw}$ gilt in jeder erforderlichen Reihe. Reihe 1 (bei $0{,}3d \\le s_0 \\le 0{,}5d$): $\\kappa_{sw,1} = 2{,}5$. Reihe 2 (bei $s_r \\le 0{,}75d$): $\\kappa_{sw,2} = 1{,}4$. Ab Reihe 3: $1{,}0$."),
        ("26–28", "Aufgebogene Stäbe",
         "Alternative zu Bügeln im Bereich $0{,}5d$ bis $1{,}5d$; Nachweis $v_{Rd,cs} = 0{,}75\\,v_{Rd,c} + 1{,}5 \\cdot 0{,}53\\,A_{sw}\\,f_{ywd}\\,\\sin\\alpha/(u_1\\,d)$. Eine Reihe genügt, Neigung 45°–60°, Ø ≤ $0{,}08d$."),
        ("29–30", "Konstruktionsregeln für Bügel",
         "Bügel umschließen mindestens 50 % der Zuglängsbewehrung; Ø ≤ $0{,}05d$; mindestens zwei Reihen. S-Haken und Unterstützungsböcke zählen nicht. Tangentialer Abstand innerhalb $2d$: ≤ $1{,}5d$, außerhalb: ≤ $2{,}0d$."),
        ("31–32", "Konstruktionsregeln für Schrägstäbe",
         "Ø ≤ $0{,}08d$, empfohlen 45° ≤ α ≤ 60°. Angerechnet werden Stäbe, die die Lasteinleitungsfläche kreuzen oder höchstens $0{,}25d$ von ihrem Rand liegen."),
    ],
    "6": [
        ("4", "Beispiel Teil 6: Eckstütze",
         "Runde Eckstütze $D = 35\\,\\mathrm{cm}$, $A = 20\\,\\mathrm{cm}$ vom Rand, Decke $h = 28\\,\\mathrm{cm}$, C30/37, XC3. $V_{Ed} = 230\\,\\mathrm{kN}$, $V_{Ek} = 165\\,\\mathrm{kN}$, oben $15\\,\\mathrm{cm^2/m}$ je Richtung."),
        ("5–7", "Rundschnitt an der runden Eckstütze",
         "$d = 22{,}9\\,\\mathrm{cm}$. $u_1 = (2d + D/2)\\,\\pi/2 + 2\\,(D/2 + A) = 174{,}4\\,\\mathrm{cm}$. Konstant $\\beta = 1{,}5$, $v_{Ed} = 1{,}5 \\cdot 230/(1{,}74 \\cdot 0{,}229) = 0{,}866\\,\\mathrm{MN/m^2}$."),
        ("8–12", "Widerstände im Beispiel",
         "$k = 1{,}93$, $\\rho_l = 0{,}0066$, $v_{min} = 0{,}51$, $v_{Rd,c} = 0{,}627 < 0{,}866$ – Bewehrung nötig. $v_{Rd,max} = 1{,}4 \\cdot 0{,}627 = 0{,}878 \\ge 0{,}866$ – Bügel möglich."),
        ("13–16", "Äußerer Rundschnitt und Reihen",
         "$u_{out} = 1{,}5 \\cdot 0{,}230/(0{,}229 \\cdot 0{,}51) = 2{,}95\\,\\mathrm{m}$, $r_{out} = 1{,}23\\,\\mathrm{m}$. $n = 1 + (r_{out} - 2d)/(0{,}75d) = 5{,}5 \\to 6$ Reihen; $s_0 = 0{,}5d = 11{,}4\\,\\mathrm{cm}$, $s_r = 15{,}4\\,\\mathrm{cm}$."),
        ("17–22", "Bügelbemessung im Beispiel",
         "$f_{ywd,ef} = 307\\,\\mathrm{N/mm^2}$, $v_{Rd,cs} = 0{,}47 + 1720\\,A_{sw}$ ⇒ $A_{sw} = 2{,}3\\,\\mathrm{cm^2}$. Reihe 1: $2{,}5 \\cdot 2{,}3 = 5{,}8\\,\\mathrm{cm^2}$ auf $u = 1{,}21\\,\\mathrm{m}$ (4,8 cm²/m), Reihe 2: 3,2 cm², ab Reihe 3: 2,3 cm²."),
        ("23–27", "Mindestmoment, Kollaps und Bügelwahl",
         "Eckstütze $\\eta = 0{,}5$: $m_{Ed} = \\pm 115\\,\\mathrm{kNm/m}$. Kollaps $165/50 = 3{,}3\\,\\mathrm{cm^2}$ → 4 Ø12. Bügel Ø8 ($\\le 0{,}05d = 11{,}5\\,\\mathrm{mm}$), tangential 10 bis 40 cm."),
    ],
    "7": [
        ("3–5", "Dübelleisten und Doppelkopfbolzen",
         "Stahlleisten mit aufgeschweißten Bolzen mit Köpfen an beiden Enden. Sie verankern sehr gut und erlauben deutlich höhere Durchstanzlasten als Bügel; bemessen wird nach Zulassung (hier ETA-13/0076, EOTA TR060)."),
        ("5–10", "Beispiel Teil 7: Belastung",
         "Innenstütze 30 × 40 cm, $h = 30\\,\\mathrm{cm}$, C30/37. $e_d = 1{,}35\\,(7{,}5 + 2{,}15) + 1{,}5 \\cdot 12{,}5 = 31{,}78\\,\\mathrm{kN/m^2}$, $V_{Ed} = 879\\,\\mathrm{kN}$. Mit $\\beta = 1{,}424$: $\\beta V_{Ed} = 1{,}252\\,\\mathrm{MN}$, $v_{Ed} = 1{,}11\\,\\mathrm{MN/m^2}$."),
        ("11–13", "Ohne Bewehrung im Beispiel",
         "Mit $\\rho_l = 0{,}014$: $v_{Rd,c} = 0{,}793\\,\\mathrm{MN/m^2}$, $V_{Rd,c} = v_{Rd,c}\\,u_1\\,d = 0{,}894\\,\\mathrm{MN} < 1{,}252\\,\\mathrm{MN}$ – Durchstanzbewehrung erforderlich."),
        ("14", "Maximaler Widerstand nach Zulassung",
         "$v_{Rd,max} = k_{max}\\,v_{Rd,c}$ mit $k_{max} = 1{,}96$ im Beispiel: $1{,}554\\,\\mathrm{MN/m^2}$ bzw. $V_{Rd,max} = 1{,}753\\,\\mathrm{MN} \\ge 1{,}252\\,\\mathrm{MN}$. Deutlich mehr als 1,4 bei Bügeln."),
        ("15–18", "Bereich C: Bolzen nahe der Stütze",
         "Bereich C reicht bis $1{,}125d$ vom Stützenrand. Nachweis $\\beta V_{Ed} \\le V_{Rd,sy} = m_c\\,n_c\\,A_A\\,f_{yd}/\\eta$ mit $m_c$ Leisten, $n_c$ Bolzen je Leiste. Im Beispiel $\\eta \\approx 1{,}05$, Ø16 → mindestens 16 Bolzen: 8 Leisten × 2 Bolzen, $V_{Rd,sy} = 1{,}332\\,\\mathrm{MN}$."),
        ("19–21", "Äußerer Rundschnitt bei Dübelleisten",
         "Außen gilt der kleinere Vorfaktor: $v_{Rd,c,out} = 0{,}10\\,k\\,(100\\,\\rho_l\\,f_{ck})^{1/3} = 0{,}660\\,\\mathrm{MN/m^2}$. $u_{out} = \\beta V_{Ed}/(v_{Rd,c,out}\\,d) = 7{,}62\\,\\mathrm{m}$, $r_{out} = (u_{out} - u_0)/(2\\pi) = 0{,}99\\,\\mathrm{m}$."),
        ("22–24", "Reihen und Abstände der Bolzen",
         "Erste Reihe $0{,}35d$ bis $0{,}5d$, radial ≤ $0{,}75d$, tangential bis $1{,}0d$ Abstand ≤ $1{,}7d$, außerhalb ≤ $3{,}5d$. Im Beispiel 4 Reihen; $s_0 = 0{,}45d$, $s_r = 16{,}8\\,\\mathrm{cm}$, damit die zweite Reihe noch im Bereich C liegt."),
        ("25–26", "Mindestmoment und Kollaps im Beispiel",
         "$m_{Ed} = 0{,}125 \\cdot 879 = 109\\,\\mathrm{kNm/m} \\to 11{,}2\\,\\mathrm{cm^2/m}$ (maßgebend). Kollaps: $V_{Ek} = 22{,}15 \\cdot 6{,}05 \\cdot 4{,}572 = 613\\,\\mathrm{kN}$, $A_s = 12{,}3\\,\\mathrm{cm^2}$ → 4 Ø20."),
    ],
    "8": [
        ("4", "Tiefgarage: System",
         "Flachdecke $h = 30\\,\\mathrm{cm}$, Raster $7{,}0 \\times 6{,}0\\,\\mathrm{m}$, Stützen 30/30, $c_{nom} = 35\\,\\mathrm{mm}$, C25/30. $g_k = 7{,}5 + 2{,}0 = 9{,}5$, $q_k = 2{,}5\\,\\mathrm{kN/m^2}$ (Parkfläche F2, Einzugsfläche > 20 m²)."),
        ("5–6", "Streifen nach DAfStb-Heft 240",
         "Anwendungsgrenze $3/4 \\le l_x/l_y \\le 4/3$ (hier 1,17). Je Richtung: Stützstreifen $2 \\times 0{,}1\\,l$, Gurtstreifen $2 \\times 0{,}1\\,l$, Feldstreifen $0{,}6\\,l$."),
        ("7–10", "Momente am Durchlaufträger mit unendlich vielen Feldern",
         "Streckenlasten je Streifenbreite, Tabellenwerte nach Zellerer: $m_S = l^2\\,(-0{,}114\\,\\bar q - 0{,}083\\,\\bar g)$, $m_F = l^2\\,(0{,}083\\,\\bar q + 0{,}042\\,\\bar g)$. In $x$: $-438$ / $249{,}6\\,\\mathrm{kNm}$, in $y$: $-375{,}5$ / $213{,}9\\,\\mathrm{kNm}$."),
        ("12–14", "Verteilung und Mindestmoment",
         "Stütze: Stützstreifen 2,1, Gurtstreifen 1,4, Feldstreifen 0,5; Feld: 1,25 / 0,84 – jeweils mal $M/l$. In $y$ wird im Gurtstreifen das Mindestmoment $0{,}125 \\cdot 696{,}1 = 87\\,\\mathrm{kNm/m}$ maßgebend (statt 75,1)."),
        ("16–20", "Tiefgarage: Durchstanzen",
         "$V_{Ed} = 696{,}1\\,\\mathrm{kN}$, $\\beta = 1{,}1$, $d = 24{,}9\\,\\mathrm{cm}$, $u_1 = 432{,}9\\,\\mathrm{cm}$, $v_{Ed} = 0{,}710\\,\\mathrm{MN/m^2}$. $\\rho_l = 0{,}005$ aus der gemittelten Stütz- und Gurtstreifenbewehrung, $v_{Rd,c} = 0{,}529 < 0{,}710$."),
        ("22–29", "Tiefgarage: Bügelbewehrung",
         "$v_{Rd,max} = 1{,}4 \\cdot 0{,}529 = 0{,}741 \\ge 0{,}710$. $s_r = 0{,}75d = 18{,}7\\,\\mathrm{cm}$, $f_{ywd,ef} = 312\\,\\mathrm{N/mm^2}$, $A_{sw} = 5{,}4\\,\\mathrm{cm^2}$. Reihe 1: 13,5 cm² (6 Bügel Ø12), Reihe 2: 7,6 cm², Reihen 3 und 4: 5,4 cm²."),
        ("27", "Tiefgarage: äußerer Rundschnitt",
         "Für $u_{out}$ wird $v_{Rd,c}$ im Verhältnis $0{,}15/0{,}18$ abgemindert (Querkraft- statt Durchstanzbeiwert): $u_{out} = 6{,}98\\,\\mathrm{m}$, Abstand $0{,}92\\,\\mathrm{m}$ → 4 Bewehrungsreihen."),
    ],
}

FORMELN = {
    "5": [
        {"name": "Maximaler Durchstanzwiderstand (Bügel)", "gl": "29", "f": "v_{Ed,u1} \\le v_{Rd,max} = 1{,}4\\,v_{Rd,c}", "e": "im kritischen Rundschnitt $u_1$", "folie": "13"},
        {"name": "Äußerer Rundschnitt", "gl": "30", "f": "u_{out} = \\dfrac{\\beta\\,V_{Ed}}{d\\,v_{Rd,c}}", "e": "ab hier keine Durchstanzbewehrung nötig", "folie": "15"},
        {"name": "Widerstand mit Bügeln", "gl": "31", "f": "v_{Rd,cs} = 0{,}75\\,v_{Rd,c} + 1{,}5\\,\\dfrac{d}{s_r}\\,\\dfrac{A_{sw}\\,f_{ywd,ef}\\,\\sin\\alpha}{u_1\\,d}", "e": "$A_{sw}$ je Reihe, $s_r$ radialer Abstand", "folie": "22"},
        {"name": "Wirksame Streckgrenze der Bügel", "gl": "32", "f": "f_{ywd,ef} = 250 + 0{,}25\\,d \\le f_{ywd}", "e": "$d$ in mm, Ergebnis in N/mm²", "folie": "23"},
        {"name": "Anpassung der inneren Reihen", "f": "A_{sw,1} = 2{,}5\\,A_{sw}, \\quad A_{sw,2} = 1{,}4\\,A_{sw}, \\quad A_{sw,i \\ge 3} = A_{sw}", "e": "$\\kappa_{sw,1}$, $\\kappa_{sw,2}$", "folie": "24–25"},
        {"name": "Widerstand mit Schrägstäben", "gl": "33", "f": "v_{Rd,cs} = 0{,}75\\,v_{Rd,c} + 1{,}5 \\cdot 0{,}53\\,\\dfrac{A_{sw}\\,f_{ywd}\\,\\sin\\alpha}{u_1\\,d}", "e": "aufgebogene Stäbe, eine Reihe", "folie": "28"},
        {"name": "Reihenabstände", "f": "0{,}3d \\le s_0 \\le 0{,}5d, \\qquad s_r \\le 0{,}75d", "e": "äußerste Reihe ≤ $1{,}5d$ vor $u_{out}$", "folie": "17–18"},
        {"name": "Bügeldurchmesser", "f": "\\varnothing \\le 0{,}05\\,d \\ \\ (\\text{Bügel}), \\qquad \\varnothing \\le 0{,}08\\,d \\ \\ (\\text{Schrägstäbe})", "e": "mindestens zwei Bügelreihen", "folie": "29, 31"},
    ],
    "6": [
        {"name": "Rundschnitt runde Eckstütze", "gl": "34", "f": "u_1 = \\left(2d + \\dfrac{D}{2}\\right)\\dfrac{\\pi}{2} + 2\\left(\\dfrac{D}{2} + A\\right)", "e": "$A$ Abstand der Stütze zum Rand", "folie": "6"},
        {"name": "Anzahl der Bügelreihen", "gl": "37", "f": "n = 1 + \\dfrac{r_{out} - 0{,}5d - 1{,}5d}{0{,}75d}", "e": "aufrunden", "folie": "15"},
        {"name": "Radialer Reihenabstand", "gl": "38", "f": "s_r = \\dfrac{r_{out} - 0{,}5d - 1{,}5d}{n - 1}", "e": "erste Reihe bei $s_0 = 0{,}5d$", "folie": "16"},
        {"name": "Mindestbügelbewehrung", "f": "A_{sw,min} = \\dfrac{0{,}08\\,\\sqrt{f_{ck}}}{1{,}5\\,f_{yk}}\\,s_r\\,s_t", "e": "$s_t$ tangentialer Abstand", "folie": "25"},
    ],
    "7": [
        {"name": "Maximaler Widerstand nach Zulassung", "f": "v_{Rd,max} = k_{max}\\,v_{Rd,c}", "e": "Beispiel ETA-13/0076: $k_{max} = 1{,}96$", "folie": "14"},
        {"name": "Bolzen im Bereich C", "f": "\\beta\\,V_{Ed} \\le V_{Rd,sy} = m_c\\,n_c\\,\\dfrac{A_A\\,f_{yd}}{\\eta}", "e": "$A_A = \\pi d_A^2/4$, $\\eta$ nach Zulassung", "folie": "16–18"},
        {"name": "Mindestanzahl der Bolzen", "f": "x = \\dfrac{4\\,\\gamma_s\\,\\eta\\,\\beta V_{Ed}}{d_A^2\\,\\pi\\,f_{yk}}", "e": "aufrunden, auf Leisten verteilen", "folie": "17"},
        {"name": "Äußerer Widerstand (Dübelleisten)", "f": "v_{Rd,c,out} = 0{,}10\\,k\\,(100\\,\\rho_l\\,f_{ck})^{1/3}, \\quad u_{out} = \\dfrac{\\beta V_{Ed}}{v_{Rd,c,out}\\,d}", "e": "Vorfaktor $0{,}15/\\gamma_C$", "folie": "19"},
        {"name": "Abstand des äußeren Rundschnitts (Innenstütze)", "f": "r_{out} = \\dfrac{u_{out} - u_0}{2\\pi}", "e": "Rechteckstütze mit gerundeten Ecken", "folie": "20"},
    ],
    "8": [
        {"name": "Momente am Durchlaufträger (unendlich viele Felder)", "f": "m_S = l^2\\,(-0{,}114\\,\\bar q - 0{,}083\\,\\bar g), \\qquad m_F = l^2\\,(0{,}083\\,\\bar q + 0{,}042\\,\\bar g)", "e": "$\\bar g$, $\\bar q$ je Streifenbreite", "folie": "8–10"},
        {"name": "Anwendungsgrenze Heft 240", "f": "\\dfrac{3}{4} \\le \\dfrac{l_x}{l_y} \\le \\dfrac{4}{3}", "e": "Feld- und Gurtstreifenverfahren", "folie": "5"},
        {"name": "Erforderliche Bügel (Grundwert)", "f": "A_{sw} = \\dfrac{v_{Ed} - 0{,}75\\,v_{Rd,c}}{1{,}5\\,\\dfrac{d}{s_r}\\,f_{ywd,ef}\\,\\dfrac{1}{u_1\\,d}\\,\\sin\\alpha}", "e": "aus $v_{Rd,cs} = v_{Ed}$", "folie": "23"},
        {"name": "Äußerer Rundschnitt mit abgemindertem Widerstand", "f": "u_{out} = \\dfrac{\\beta\\,V_{Ed}}{\\frac{0{,}15}{0{,}18}\\,v_{Rd,c}\\,d}", "e": "Querkraft- statt Durchstanzbeiwert", "folie": "27"},
    ],
}

PAARE = {
    "5": [
        ("$v_{Rd,max}$", "Versagen der Druckzone am Stützenanschnitt", "6–7"),
        ("$v_{Rd,cs}$", "Versagen der Durchstanzbewehrung", "6–7"),
        ("$v_{Rd,c}$ außen", "Durchstanzen außerhalb der Bewehrung", "6–7"),
        ("$1{,}4\\,v_{Rd,c}$", "Maximalwiderstand mit Bügeln", "13"),
        ("$\\kappa_{sw,1} = 2{,}5$", "Anpassung der ersten Bügelreihe", "24"),
        ("$\\kappa_{sw,2} = 1{,}4$", "Anpassung der zweiten Bügelreihe", "24"),
        ("$0{,}75\\,d$", "größter radialer Reihenabstand", "17"),
        ("$250 + 0{,}25\\,d$", "wirksame Streckgrenze der Bügel", "23"),
        ("Hochhängefachwerk", "Modell der Normbemessung", "10"),
        ("$\\varnothing \\le 0{,}05\\,d$", "größter Bügeldurchmesser", "29"),
    ],
    "6": [("$\\beta = 1{,}5$", "Eckstütze, konstanter Faktor", "7"), ("6 Reihen", "Bügelreihen im Beispiel Eckstütze", "15")],
    "7": [
        ("Doppelkopfbolzen", "Element einer Dübelleiste", "15"),
        ("$k_{max} = 1{,}96$", "Maximalwiderstand der Dübelleisten im Beispiel", "14"),
        ("Bereich C", "bis $1{,}125\\,d$ vom Stützenrand", "24"),
        ("$1{,}7\\,d$", "tangentialer Bolzenabstand bis $1{,}0\\,d$", "24"),
        ("$3{,}5\\,d$", "tangentialer Bolzenabstand außerhalb", "24"),
    ],
    "8": [("$0{,}1\\,l$", "Breite von Stütz- bzw. Gurtstreifen je Seite", "6"), ("$0{,}15/0{,}18$", "Abminderung von $v_{Rd,c}$ für $u_{out}$", "27")],
}

MINDMAP = [
    {"t": "Teil 5 · Bewehrung nach Norm", "folie": "3–33", "c": [
        {"t": "Versagensarten", "folie": "6–10", "c": [{"t": "$v_{Rd,max}$: Druckzone"}, {"t": "$v_{Rd,cs}$: Bewehrung"}, {"t": "$v_{Rd,c}$: außerhalb"}, {"t": "Hochhängefachwerk"}]},
        {"t": "Ablauf", "folie": "11–16", "c": [{"t": "$v_{Ed} \\le 1{,}4\\,v_{Rd,c}$"}, {"t": "$u_{out} = \\beta V_{Ed}/(d\\,v_{Rd,c})$"}, {"t": "Reihen festlegen"}]},
        {"t": "Bügel", "folie": "20–25", "c": [{"t": "$v_{Rd,cs} = 0{,}75 v_{Rd,c} + 1{,}5 (d/s_r) \\dots$"}, {"t": "$f_{ywd,ef} = 250 + 0{,}25 d$"}, {"t": "Reihe 1: 2,5 · Reihe 2: 1,4"}]},
        {"t": "Regeln", "folie": "17–19, 29–32", "c": [{"t": "$s_0$: $0{,}3d$–$0{,}5d$"}, {"t": "$s_r \\le 0{,}75d$"}, {"t": "Ø ≤ $0{,}05d$, ≥ 2 Reihen"}, {"t": "Schrägstäbe: eine Reihe"}]},
    ]},
    {"t": "Teil 6 · Eckstütze mit Bügeln", "folie": "3–30", "c": [
        {"t": "Einwirkung", "c": [{"t": "$u_1 = 1{,}74\\,\\mathrm{m}$, $\\beta = 1{,}5$"}, {"t": "$v_{Ed} = 0{,}866$"}]},
        {"t": "Widerstand", "c": [{"t": "$v_{Rd,c} = 0{,}627$"}, {"t": "$v_{Rd,max} = 0{,}878$"}]},
        {"t": "Bewehrung", "c": [{"t": "$u_{out} = 2{,}95\\,\\mathrm{m}$, 6 Reihen"}, {"t": "$A_{sw} = 2{,}3\\,\\mathrm{cm^2}$"}, {"t": "Bügel Ø8"}]},
    ]},
    {"t": "Teil 7 · Dübelleisten", "folie": "3–28", "c": [
        {"t": "Zulassung", "c": [{"t": "Doppelkopfbolzen"}, {"t": "$k_{max} = 1{,}96$"}]},
        {"t": "Bereich C", "c": [{"t": "bis $1{,}125\\,d$"}, {"t": "$V_{Rd,sy} = m_c n_c A_A f_{yd}/\\eta$"}, {"t": "16 Bolzen Ø16"}]},
        {"t": "Bereich D", "c": [{"t": "$v_{Rd,c,out}$ mit 0,10"}, {"t": "$u_{out} = 7{,}62\\,\\mathrm{m}$"}, {"t": "4 Reihen"}]},
    ]},
    {"t": "Teil 8 · Beispiel Tiefgarage", "folie": "4–29", "c": [
        {"t": "Biegung", "c": [{"t": "Heft 240, unendlich viele Felder"}, {"t": "Stütz-, Gurt-, Feldstreifen"}, {"t": "Mindestmoment in $y$ maßgebend"}]},
        {"t": "Durchstanzen", "c": [{"t": "$v_{Ed} = 0{,}710 > v_{Rd,c} = 0{,}529$"}, {"t": "$\\le v_{Rd,max} = 0{,}741$"}, {"t": "4 Bügelreihen"}]},
    ]},
]


def q(t, d, folie, f, r, leicht, mittel, schwer, tipp, erkl):
    return {"d": d, "teil": t, "folie": folie, "f": f, "r": r,
            "falsch": {k: v for k, v in (("leicht", leicht), ("mittel", mittel), ("schwer", schwer)) if v}, "tipp": tipp, "erkl": erkl}


QUIZ = [
    q("5", 1, "4", "Welche Mindestplattendicke gilt für bügelartige Durchstanzbewehrung?", "$200\\,\\mathrm{mm}$",
      ["$50\\,\\mathrm{mm}$"], ["$160\\,\\mathrm{mm}$", "$300\\,\\mathrm{mm}$"], ["$180\\,\\mathrm{mm}$", "$250\\,\\mathrm{mm}$"],
      "Wie bei Querkraftbewehrung.", "Bügelartige Durchstanzbewehrung nach Norm setzt eine Plattendicke von mindestens 200 mm voraus."),
    q("5", 1, "13", "Wie groß ist $v_{Rd,max}$ bei Bügeln nach Norm?", "$1{,}4\\,v_{Rd,c}$",
      ["$10\\,v_{Rd,c}$"], ["$2{,}5\\,v_{Rd,c}$", "$1{,}0\\,v_{Rd,c}$"], ["$1{,}96\\,v_{Rd,c}$", "$0{,}75\\,v_{Rd,c}$"],
      "Etwa +40 %.", "Für Durchstanzbewehrung nach DIN EN 1992-1-1 gilt $v_{Rd,max} = 1{,}4\\,v_{Rd,c}$."),
    q("5", 1, "6", "Welcher Widerstand beschreibt das Versagen der Durchstanzbewehrung?", "$v_{Rd,cs}$",
      ["$f_{ck}$"], ["$v_{Rd,max}$", "$v_{min}$"], ["$v_{Rd,c}$", "$v_{Rd,s}$"],
      "c + s.", "$v_{Rd,cs}$ – Beton- und Stahlanteil zusammen."),
    q("5", 1, "17", "Wie groß darf der radiale Abstand der Bügelreihen höchstens sein?", "$0{,}75\\,d$",
      ["$5\\,d$"], ["$1{,}5\\,d$", "$2{,}0\\,d$"], ["$0{,}5\\,d$", "$1{,}0\\,d$"],
      "Kleiner als $d$.", "Radialer Reihenabstand $s_r \\le 0{,}75\\,d$."),
    q("5", 2, "17", "Wo liegt die erste Bügelreihe?", "$0{,}3\\,d$ bis $0{,}5\\,d$ vom Stützenrand",
      [], ["Direkt am Stützenrand", "$2\\,d$ vom Stützenrand"], ["$0{,}5\\,d$ bis $1{,}0\\,d$ vom Stützenrand", "Genau $0{,}75\\,d$ vom Stützenrand"],
      "Nicht zu weit, nicht zu nah.", "Zu weit: der Riss läuft innen vorbei; zu nah: der Bügel ist im Riss nicht verankert."),
    q("5", 2, "14", "Was hilft, wenn $v_{Ed} > v_{Rd,max}$ ist?", "Beton, Platte oder Längsbewehrung ändern",
      [], ["Mehr Durchstanzbügel je Reihe einlegen", "Eine zusätzliche äußere Bügelreihe"], ["Kleinerer radialer Reihenabstand", "Größere Bügeldurchmesser wählen"],
      "$v_{Rd,max}$ hängt nicht von der Bügelmenge ab.", "Die Druckzone am Anschnitt wird durch Bügel nicht stärker – Platte, Beton oder Längsbewehrung müssen angepasst werden."),
    q("5", 2, "24", "Mit welchem Faktor wird der Grundwert $A_{sw}$ in der ersten Reihe erhöht?", "$\\kappa_{sw,1} = 2{,}5$",
      [], ["$\\kappa_{sw,1} = 1{,}4$", "$\\kappa_{sw,1} = 1{,}0$"], ["$\\kappa_{sw,1} = 1{,}5$", "$\\kappa_{sw,1} = 2{,}0$"],
      "Die erste Reihe trägt am meisten.", "Reihe 1: 2,5, Reihe 2: 1,4, danach 1,0."),
    q("5", 2, "23", "Wie groß ist $f_{ywd,ef}$ bei $d = 200\\,\\mathrm{mm}$?", "$300\\,\\mathrm{N/mm^2}$",
      [], ["$435\\,\\mathrm{N/mm^2}$", "$500\\,\\mathrm{N/mm^2}$"], ["$250\\,\\mathrm{N/mm^2}$", "$350\\,\\mathrm{N/mm^2}$"],
      "$250 + 0{,}25\\,d$.", "$250 + 0{,}25 \\cdot 200 = 300\\,\\mathrm{N/mm^2} \\le 435$."),
    q("5", 2, "15", "Was beschreibt der äußere Rundschnitt $u_{out}$?", "Ab dort ist keine Durchstanzbewehrung mehr nötig",
      [], ["Den Rand des Bruchkegels", "Die Lage der ersten Reihe"], ["Den Nachweisschnitt für $v_{Rd,max}$", "Den Plattenrand"],
      "$v_{Ed} = v_{Rd,c}$.", "$u_{out} = \\beta V_{Ed}/(d\\,v_{Rd,c})$ – außerhalb trägt die Platte ohne Bewehrung."),
    q("5", 3, "16", "Wie weit darf die äußerste Reihe höchstens vor $u_{out}$ liegen?", "$1{,}5\\,d$",
      [], ["$0{,}75\\,d$", "$2{,}0\\,d$"], ["$0{,}5\\,d$", "$3{,}0\\,d$"],
      "Wie die Bügelreihe beim Querkraftfachwerk.", "Zwischen äußerster Reihe und $u_{out}$ liegen höchstens $1{,}5\\,d$."),
    q("5", 3, "29", "Was ist als Durchstanzbewehrung unzulässig?", "S-Haken und Unterstützungsböcke",
      [], ["Geschlossene Bügel", "Offene Hutbügel"], ["Aufgebogene Stäbe unter 45°", "Zwei geschlossene Bügelreihen"],
      "Schlechte Verankerung.", "S-Haken und Unterstützungsböcke sind keine zulässige Durchstanzbewehrung."),
    q("5", 3, "31", "Wie viele Reihen aufgebogener Stäbe genügen?", "Eine Reihe",
      [], ["Mindestens zwei Reihen", "Mindestens vier Reihen"], ["Drei Reihen", "So viele wie Bügelreihen"],
      "Anders als bei Bügeln.", "Bei Schrägstäben darf eine Bewehrungsreihe als ausreichend angesehen werden."),
    q("6", 2, "6", "Wie groß ist $u_1$ an der runden Eckstütze im Beispiel?", "$1{,}74\\,\\mathrm{m}$",
      [], ["$4{,}53\\,\\mathrm{m}$", "$2{,}95\\,\\mathrm{m}$"], ["$1{,}21\\,\\mathrm{m}$", "$0{,}87\\,\\mathrm{m}$"],
      "Viertelkreis plus zwei Geraden zum Rand.", "$u_1 = (2 \\cdot 22{,}9 + 17{,}5)\\,\\pi/2 + 2\\,(17{,}5 + 20) = 174{,}4\\,\\mathrm{cm}$."),
    q("6", 2, "12", "Darf die Eckstütze im Beispiel mit Bügeln ausgeführt werden?", "Ja: $v_{Ed} = 0{,}866 \\le v_{Rd,max} = 0{,}878$",
      [], ["Nein: $v_{Ed} = 0{,}866 > v_{Rd,max}$", "Ja: $v_{Ed} \\le v_{Rd,c} = 0{,}627$"], ["Nein: die Platte ist dünner als 200 mm", "Nur mit Dübelleisten nach Zulassung"],
      "Knapp.", "$v_{Rd,max} = 1{,}4 \\cdot 0{,}627 = 0{,}878\\,\\mathrm{MN/m^2}$ – gerade eingehalten."),
    q("6", 2, "15", "Wie viele Bügelreihen sind im Beispiel nötig?", "6",
      [], ["2", "4"], ["5", "8"],
      "$n = 5{,}5$.", "$n = 1 + (1{,}23 - 2 \\cdot 0{,}229)/(0{,}75 \\cdot 0{,}229) = 5{,}5 \\to 6$."),
    q("6", 3, "19", "Warum ist $a_{sw}$ der ersten Reihe am größten?", "Faktor 2,5 auf kleinem Umfang",
      [], ["Weil dort $v_{Ed}$ am kleinsten ist", "Weil dort Ø12 gilt"], ["Wegen des Mindestmoments", "Weil $s_r$ dort größer ist"],
      "$A_{sw,1}/u_{As1}$.", "$2{,}5 \\cdot 2{,}3 = 5{,}8\\,\\mathrm{cm^2}$ verteilt auf nur $1{,}21\\,\\mathrm{m}$ Umfang ergibt 4,8 cm²/m."),
    q("7", 1, "15", "Woraus bestehen Dübelleisten?", "Doppelkopfbolzen auf einer Leiste",
      [], ["Geschlossenen Bügeln je Reihe", "Aufgebogenen Längsstäben"], ["Gitterträgern mit Diagonalen", "Stahlpilzen am Stützenkopf"],
      "Köpfe an beiden Enden.", "Doppelkopfbolzen sind auf Leisten geschweißt und werden radial um die Stütze verlegt."),
    q("7", 2, "14", "Wie groß ist $k_{max}$ der Dübelleisten im Beispiel?", "$1{,}96$",
      [], ["$1{,}4$", "$2{,}5$"], ["$1{,}5$", "$1{,}1$"],
      "Deutlich mehr als bei Bügeln.", "Nach Zulassung im Beispiel $k_{max} = 1{,}96$ – Bügel nach Norm nur 1,4."),
    q("7", 2, "24", "Bis wohin reicht der Bereich C?", "$1{,}125\\,d$ vom Stützenrand",
      [], ["$2{,}0\\,d$ vom Stützenrand", "Bis $u_{out}$"], ["$0{,}5\\,d$ vom Stützenrand", "$1{,}5\\,d$ vom Stützenrand"],
      "Etwas mehr als $d$.", "Bereich C: bis $1{,}125\\,d$; dahinter Bereich D."),
    q("7", 2, "19", "Welcher Vorfaktor gilt im Beispiel für den Widerstand am äußeren Rundschnitt?", "$0{,}10$",
      [], ["$0{,}12$", "$0{,}15$"], ["$0{,}18$", "$0{,}0525$"],
      "$0{,}15/\\gamma_C$.", "$v_{Rd,c,out} = 0{,}10\\,k\\,(100\\rho_l f_{ck})^{1/3} = 0{,}660\\,\\mathrm{MN/m^2}$."),
    q("7", 3, "17–18", "Wie viele Doppelkopfbolzen Ø16 braucht der Bereich C im Beispiel mindestens?", "16",
      [], ["8", "4"], ["12", "24"],
      "$x = 15{,}03$.", "$x = 15{,}03 \\to 16$ Bolzen, gewählt 8 Leisten × 2 Bolzen."),
    q("8", 1, "4", "Welche Nutzlast wird für die Tiefgarage angesetzt?", "$2{,}5\\,\\mathrm{kN/m^2}$",
      [], ["$5{,}0\\,\\mathrm{kN/m^2}$", "$3{,}5\\,\\mathrm{kN/m^2}$"], ["$1{,}5\\,\\mathrm{kN/m^2}$", "$12{,}5\\,\\mathrm{kN/m^2}$"],
      "Kategorie F2, Einzugsfläche > 20 m².", "Parkfläche für Pkw: $q_k = 2{,}5\\,\\mathrm{kN/m^2}$."),
    q("8", 2, "5", "Welche Anwendungsgrenze gilt für das Streifenverfahren nach Heft 240?", "$3/4 \\le l_x/l_y \\le 4/3$",
      [], ["$0{,}5 \\le l_x/l_y \\le 2$", "$l_x = l_y$"], ["$0{,}8 \\le l_x/l_y \\le 1{,}5$", "$1 \\le l_x/l_y \\le 2$"],
      "Hier 1,17.", "$0{,}75 \\le 1{,}17 \\le 1{,}33$ – Verfahren anwendbar."),
    q("8", 2, "14", "Was wird im Gurtstreifen der $y$-Richtung maßgebend?", "Das Mindestmoment",
      [], ["Das Feldmoment", "Das Randmoment"], ["Der Feldstreifen", "Das Torsionsmoment"],
      "87 > 75,1.", "$m_{Ed} = 0{,}125 \\cdot 696{,}1 = 87\\,\\mathrm{kNm/m}$ ist größer als $m_{SG} = 75{,}1\\,\\mathrm{kNm/m}$."),
    q("8", 3, "27", "Warum wird $v_{Rd,c}$ für $u_{out}$ mit $0{,}15/0{,}18$ abgemindert?", "Außen gilt der Querkraftbeiwert",
      [], ["Wegen der Kollapsbewehrung unten", "Wegen des Faktors $\\beta = 1{,}1$"], ["Wegen der Anzahl der Bügelreihen", "Wegen der Streckgrenze $f_{ywd,ef}$"],
      "$C_{Rd,c}$ 0,15 statt 0,18.", "Am äußeren Rundschnitt gilt der Vorfaktor des Querkraftnachweises, nicht der des Durchstanznachweises."),
]

AUFGABEN = [
    {"titel": "Durchstanzbügel an einer Innenstütze", "teil": "5",
     "text": "Innenstütze $#c:0#/#c:0#\\,\\mathrm{cm}$, $V_{Ed} = #V:0#\\,\\mathrm{kN}$, $\\beta = 1{,}10$, $d = #d:0#\\,\\mathrm{mm}$, Widerstand ohne Durchstanzbewehrung $v_{Rd,c} = #vRc:3#\\,\\mathrm{MN/m^2}$. Prüfen Sie, ob Bügel nach Norm ausreichen, und bemessen Sie die Bügel mit $s_r = 0{,}75\\,d$.",
     "params": {"c": {"werte": [30, 35, 40, 45]}, "V": {"min": 550, "max": 950, "step": 10}, "d": {"min": 220, "max": 300, "step": 5}, "vRc": {"werte": [0.50, 0.52, 0.55, 0.58, 0.60, 0.62]}},
     "schritte": [
         {"titel": "Einwirkung", "folie": "11", "formel": ["u_1 = 4c + 4\\pi d, \\qquad v_{Ed} = \\dfrac{\\beta V_{Ed}}{u_1\\,d}"],
          "einsetzen": [r"u_1 = 4 \cdot #c:0# + 4\pi \cdot #dcm:1# = #u1:1#\,\mathrm{cm}, \qquad v_{Ed} = \dfrac{1{,}1 \cdot #VMN:3#}{#u1m:3# \cdot #dm:3#} = #vEd:3#\,\mathrm{MN/m^2}"],
          "werte": [{"id": "dcm", "expr": "d/10", "d": 1}, {"id": "dm", "expr": "d/1000", "d": 3}, {"id": "u1", "expr": "4*c + 4*Math.PI*dcm", "d": 1}, {"id": "u1m", "expr": "u1/100", "d": 3},
                    {"id": "VMN", "expr": "V/1000", "d": 3}, {"id": "vEd", "expr": "1.1*VMN/(u1m*dm)", "d": 3, "frage": True, "label": "v_{Ed}", "einheit": "MN/m²"}]},
         {"titel": "Maximaler Widerstand", "folie": "13–14", "formel": ["v_{Ed} \\le v_{Rd,max} = 1{,}4\\,v_{Rd,c}"],
          "einsetzen": [r"v_{Rd,max} = 1{,}4 \cdot #vRc:3# = #vmax:3#\,\mathrm{MN/m^2}",
                        {"wenn": "vEd <= vRc", "t": r"\quad v_{Ed} \le v_{Rd,c}\text{ – keine Durchstanzbewehrung nötig}"},
                        {"wenn": "vEd > vRc && vEd <= vmax", "t": r"\quad v_{Rd,c} < v_{Ed} \le v_{Rd,max}\ \checkmark\ \text{Bügel möglich}"},
                        {"wenn": "vEd > vmax", "t": r"\quad v_{Ed} > v_{Rd,max}\text{ – Platte, Beton oder Längsbewehrung ändern}"}],
          "werte": [{"id": "vmax", "expr": "1.4*vRc", "d": 3, "frage": True, "label": "v_{Rd,max}", "einheit": "MN/m²"}]},
         {"titel": "Grundwert der Bügelbewehrung", "folie": "22–23", "text": "$s_r = 0{,}75\\,d$, vertikale Bügel ($\\sin\\alpha = 1$).",
          "formel": ["f_{ywd,ef} = 250 + 0{,}25\\,d, \\qquad A_{sw} = \\dfrac{v_{Ed} - 0{,}75\\,v_{Rd,c}}{1{,}5\\,(d/s_r)\\,f_{ywd,ef}/(u_1\\,d)}"],
          "einsetzen": [r"f_{ywd,ef} = 250 + 0{,}25 \cdot #d:0# = #fy:1#\,\mathrm{N/mm^2}",
                        r"A_{sw} = \dfrac{#vEd:3# - 0{,}75 \cdot #vRc:3#}{1{,}5 \cdot \frac{1}{0{,}75} \cdot #fy:1# / (#u1m:3# \cdot #dm:3#)} = #Asw:2#\,\mathrm{cm^2}"],
          "werte": [{"id": "fy", "expr": "Math.min(435, 250 + 0.25*d)", "d": 1},
                    {"id": "Asw", "expr": "Math.max(0, vEd - 0.75*vRc)/(1.5/0.75*fy/(u1m*dm))*1e4", "d": 2, "frage": True, "label": "A_{sw}", "einheit": "cm²"}]},
         {"titel": "Erste und zweite Reihe", "folie": "24", "formel": ["A_{sw,1} = 2{,}5\\,A_{sw}, \\qquad A_{sw,2} = 1{,}4\\,A_{sw}"],
          "einsetzen": [r"A_{sw,1} = 2{,}5 \cdot #Asw:2# = #A1:2#\,\mathrm{cm^2}, \qquad A_{sw,2} = 1{,}4 \cdot #Asw:2# = #A2:2#\,\mathrm{cm^2}"],
          "werte": [{"id": "A1", "expr": "2.5*Asw", "d": 2, "frage": True, "label": "A_{sw,1}", "einheit": "cm²"}, {"id": "A2", "expr": "1.4*Asw", "d": 2}]},
     ]},
    {"titel": "Äußerer Rundschnitt und Bügelreihen", "teil": "5",
     "text": "Innenstütze $#c:0#/#c:0#\\,\\mathrm{cm}$ mit $\\beta V_{Ed} = #bV:0#\\,\\mathrm{kN}$, $d = #d:0#\\,\\mathrm{mm}$ und $v_{Rd,c} = #vRc:3#\\,\\mathrm{MN/m^2}$. Bestimmen Sie $u_{out}$, seinen Abstand zum Stützenrand und die Anzahl der Bügelreihen ($s_0 = 0{,}5d$, $s_r \\le 0{,}75d$, äußerste Reihe $1{,}5d$ vor $u_{out}$).",
     "params": {"c": {"werte": [30, 35, 40, 45]}, "bV": {"min": 550, "max": 1100, "step": 10}, "d": {"min": 200, "max": 300, "step": 5}, "vRc": {"werte": [0.48, 0.50, 0.52, 0.55, 0.58]}},
     "schritte": [
         {"titel": "Äußerer Rundschnitt", "folie": "15", "formel": ["u_{out} = \\dfrac{\\beta V_{Ed}}{d\\,v_{Rd,c}}"],
          "einsetzen": [r"u_{out} = \dfrac{#bVMN:3#}{#dm:3# \cdot #vRc:3#} = #uo:2#\,\mathrm{m}"],
          "werte": [{"id": "dm", "expr": "d/1000", "d": 3}, {"id": "bVMN", "expr": "bV/1000", "d": 3}, {"id": "uo", "expr": "bVMN/(dm*vRc)", "d": 2, "frage": True, "label": "u_{out}", "einheit": "m"}]},
         {"titel": "Abstand zum Stützenrand", "folie": "15", "text": "Rechteckstütze mit gerundeten Ecken: $u_{out} = 4c + 2\\pi\\,r_{out}$.", "formel": ["r_{out} = \\dfrac{u_{out} - 4c}{2\\pi}"],
          "einsetzen": [r"r_{out} = \dfrac{#uo:2# - 4 \cdot #cm:2#}{2\pi} = #ro:3#\,\mathrm{m}"],
          "werte": [{"id": "cm", "expr": "c/100", "d": 2}, {"id": "ro", "expr": "(uo - 4*cm)/(2*Math.PI)", "d": 3, "frage": True, "label": "r_{out}", "einheit": "m"}]},
         {"titel": "Anzahl der Reihen", "folie": "16–17", "formel": ["n = 1 + \\dfrac{r_{out} - 0{,}5d - 1{,}5d}{0{,}75d} \\ \\ (\\text{aufrunden, mindestens } 2)"],
          "einsetzen": [r"n = 1 + \dfrac{#ro:3# - 2 \cdot #dm:3#}{0{,}75 \cdot #dm:3#} = #n0:2# \;\Rightarrow\; n = #n:0#"],
          "werte": [{"id": "n0", "expr": "1 + (ro - 2*dm)/(0.75*dm)", "d": 2}, {"id": "n", "expr": "Math.max(2, Math.ceil(n0 - 1e-9))", "d": 0, "frage": True, "label": "n", "einheit": "Reihen"}]},
     ]},
    {"titel": "Doppelkopfbolzen im Bereich C", "teil": "7",
     "text": "Für eine Innenstütze ist $\\beta V_{Ed} = #bV:0#\\,\\mathrm{kN}$. Doppelkopfbolzen B500 mit Schaftdurchmesser $d_A = #dA:0#\\,\\mathrm{mm}$, Beiwert der Zulassung $\\eta = #eta:2#$, $\\gamma_s = 1{,}15$. Bestimmen Sie die Mindestanzahl der Bolzen im Bereich C und weisen Sie die Wahl mit 8 Leisten nach.",
     "params": {"bV": {"min": 700, "max": 1600, "step": 10}, "dA": {"werte": [12, 14, 16, 20, 25]}, "eta": {"werte": [1.0, 1.05, 1.1, 1.15]}},
     "schritte": [
         {"titel": "Mindestanzahl", "folie": "17", "formel": ["x = \\dfrac{4\\,\\gamma_s\\,\\eta\\,\\beta V_{Ed}}{d_A^2\\,\\pi\\,f_{yk}}"],
          "einsetzen": [r"x = \dfrac{4 \cdot 1{,}15 \cdot #eta:2# \cdot #bV:0# \cdot 10^3}{#dA:0#^2 \cdot \pi \cdot 500} = #x:2# \;\Rightarrow\; #nb:0#\ \text{Bolzen}"],
          "werte": [{"id": "x", "expr": "4*1.15*eta*bV*1000/(dA*dA*Math.PI*500)", "d": 2, "frage": True, "label": "x", "einheit": "Bolzen"},
                    {"id": "nb", "expr": "Math.ceil(x - 1e-9)", "d": 0}]},
         {"titel": "Verteilung auf 8 Leisten", "folie": "17", "formel": ["n_c = \\lceil x/8 \\rceil, \\quad V_{Rd,sy} = 8\\,n_c\\,A_A\\,f_{yd}/\\eta"],
          "einsetzen": [r"n_c = #nc:0#, \quad A_A = \pi \cdot #dA:0#^2/4 = #AA:2#\,\mathrm{cm^2}",
                        r"V_{Rd,sy} = 8 \cdot #nc:0# \cdot #AA:2# \cdot 43{,}5 / #eta:2# = #VRd:0#\,\mathrm{kN} \ge #bV:0#\,\mathrm{kN}\ \checkmark"],
          "werte": [{"id": "nc", "expr": "Math.ceil(nb/8 - 1e-9)", "d": 0}, {"id": "AA", "expr": "Math.PI*dA*dA/400", "d": 2},
                    {"id": "VRd", "expr": "8*nc*AA*43.5/eta", "d": 0, "frage": True, "label": "V_{Rd,sy}", "einheit": "kN"}]},
     ]},
]


def main():
    d = json.loads(ZIEL.read_text(encoding="utf-8"))
    neu = {x["id"] for x in TEILE}
    alt = lambda L: [x for x in L if x.get("teil") not in neu]
    d["teile"] = [x for x in d.get("teile", []) if x["id"] not in neu] + TEILE
    d["karten"] = alt(d.get("karten", [])) + [{"v": v, "r": r, "folie": f, "teil": t} for t, L in KARTEN.items() for f, v, r in L]
    d["formeln"] = alt(d.get("formeln", [])) + [{**x, "teil": t} for t, L in FORMELN.items() for x in L]
    d["paare"] = alt(d.get("paare", [])) + [{"a": a, "b": b, "folie": f, "teil": t} for t, L in PAARE.items() for a, b, f in L]
    d["quiz"] = alt(d.get("quiz", [])) + QUIZ
    d["aufgaben"] = alt(d.get("aufgaben", [])) + AUFGABEN
    d["mindmap"]["c"] = [c for c in d["mindmap"]["c"] if not c["t"].startswith(("Teil 5", "Teil 6", "Teil 7", "Teil 8"))] + MINDMAP
    d["statusText"] = "Skript Teil 1 bis 7 und das Beispiel Tiefgarage sind eingearbeitet – Folien wie im Skript."
    ZIEL.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Durchstanzen Teil 5–8: {len(QUIZ)} Quizfragen, {sum(map(len, KARTEN.values()))} Karten, {sum(map(len, FORMELN.values()))} Formeln, "
          f"{sum(map(len, PAARE.values()))} Paare, {len(AUFGABEN)} Aufgaben")


if __name__ == "__main__":
    main()

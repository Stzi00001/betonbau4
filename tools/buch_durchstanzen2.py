"""Weitere Rechenbeispiele Durchstanzen mit Durchstanzbewehrung (Thema 3), angehängt an die Buchbeispiele:

1. Eckstütze mit Bügeln nach Norm – Finckh, Stahlbetonkonstruktion, Abschn. 7.7, S. 322–330 (Skript Durchstanzen Teil 6)
2. Innenstütze mit Dübelleisten nach Zulassung – Finckh, Abschn. 7.8, S. 330–336 (Skript Durchstanzen Teil 7)
3. Tiefgarage: Innenstütze mit Bügeln – Vorlesungsbeispiel „Nachweis von Flachdecken bei Biege- und Querkraftbeanspruchung“

Texte eigene Formulierungen. Läuft nach buch_durchstanzen.py.
"""
import json
from pathlib import Path

ZIEL = Path(__file__).resolve().parent.parent / "content" / "03_durchstanzen.json"
MN2 = r"\,\mathrm{MN/m^2}"
kN2 = r"\,\mathrm{kN/m^2}"
NMAX = 8


def vrdc_schritte(ab, seite, skr, rho_txt, rho_werte, notiz=None):
    """C_Rd,c, k, rho_l, v_min, v_Rd,c und v_Rd,max (gemeinsam für die Beispiele)"""
    st = [
        {"abschnitt": ab, "seite": seite, "titel": "Längsbewehrungsgrad und Maßstabsfaktor", "skript": skr,
         "frage": "Bestimme den Maßstabsfaktor $k$ und den Längsbewehrungsgrad $\\rho_l$.",
         "formel": [r"k = 1 + \sqrt{200/d} \le 2{,}0, \qquad \rho_l = \sqrt{\rho_{lx}\,\rho_{ly}} \le \min(0{,}02;\ 0{,}5\,f_{cd}/f_{yd})"],
         "einsetzen": [r"k = 1 + \sqrt{\dfrac{200}{#dmm:0#}} = #k:3#", rho_txt],
         "pruefen": [{"id": "k", "label": "k", "einheit": ""}, {"id": "rho", "label": "\\rho_l", "einheit": ""}],
         "werte": [{"id": "dmm", "expr": "dcm*10", "d": 0}, {"id": "k", "expr": "Math.min(2, 1 + Math.sqrt(200/dmm))", "d": 3}, *rho_werte]},
        {"abschnitt": ab, "seite": seite, "titel": "Durchstanzwiderstand ohne Durchstanzbewehrung", "skript": skr,
         "frage": "Berechne $v_{min}$ und $v_{Rd,c}$ und vergleiche mit $v_{Ed}$.",
         "formel": [r"v_{Rd,c} = C_{Rd,c}\,k\,(100\,\rho_l\,f_{ck})^{1/3} \ge v_{min} = \dfrac{0{,}0525}{1{,}5}\,k^{3/2}\,f_{ck}^{1/2}"],
         "einsetzen": [r"v_{min} = 0{,}035 \cdot #k:3#^{3/2} \cdot #fck:0#^{1/2} = #vmin:3#" + MN2,
                       r"v_{Rd,c} = #CRd:3# \cdot #k:3# \cdot (100 \cdot #rho:4# \cdot #fck:0#)^{1/3} = #vRc0:3# \;\Rightarrow\; v_{Rd,c} = #vRc:3#" + MN2,
                       {"wenn": "vEd <= vRc", "t": r"v_{Ed} = #vEd:3# \le v_{Rd,c} \quad\checkmark\ \text{keine Durchstanzbewehrung nötig}"},
                       {"wenn": "vEd > vRc", "t": r"v_{Ed} = #vEd:3# > v_{Rd,c} = #vRc:3# \;\Rightarrow\; \text{Durchstanzbewehrung erforderlich}"}],
         "pruefen": [{"id": "vRc", "label": "v_{Rd,c}", "einheit": "MN/m²"}],
         "werte": [{"id": "vmin", "expr": "0.035*Math.pow(k, 1.5)*Math.sqrt(fck)", "d": 3},
                   {"id": "vRc0", "expr": "CRd*k*Math.cbrt(100*rho*fck)", "d": 3}, {"id": "vRc", "expr": "Math.max(vRc0, vmin)", "d": 3}]},
    ]
    if notiz:
        st[0]["notiz"] = notiz
    return st


def reihen_tabelle(u_expr, u_txt):
    """Bügelmenge je Reihe: A_sw,i = kappa_i A_sw, Umfang u_i nach u_expr(r), a_sw,i = A_sw,i/u_i"""
    werte, zeilen = [], []
    for i in range(1, NMAX + 1):
        kap = 2.5 if i == 1 else 1.4 if i == 2 else 1.0
        werte += [{"id": f"r{i}", "expr": f"s0 + {i - 1}*sr", "d": 3},
                  {"id": f"A{i}", "expr": f"{kap}*Asw", "d": 2},
                  {"id": f"uR{i}", "expr": u_expr.replace("r", f"r{i}"), "d": 3},
                  {"id": f"a{i}", "expr": f"A{i}/uR{i}", "d": 2}]
        zeilen.append({"wenn": f"n >= {i}", "t": rf"\text{{Reihe {i}: }} r = #r{i}:3#\,\mathrm{{m}},\ A_{{sw}} = {str(kap).replace('.', '{,}')} \cdot #Asw:2# = #A{i}:2#\,\mathrm{{cm^2}},\ u = #uR{i}:3#\,\mathrm{{m}},\ a_{{sw}} = #a{i}:2#\,\mathrm{{cm^2/m}}"})
    return werte, [u_txt] + zeilen


# =====================================================================================================================
# 1  Eckstütze mit Bügeln (Finckh 7.7 / Skript Teil 6)
# =====================================================================================================================
S6 = "Skript Durchstanzen Teil 6"
A1, A2, A3, A4 = "7.7.1 System und Rundschnitt", "7.7.2 Widerstand und Maximalwert", "7.7.3 Durchstanzbügel", "7.7.4 Konstruktion"
TW1, TZ1 = reihen_tabelle("r*Math.PI/2 + uK", r"u_i = r_i\,\dfrac{\pi}{2} + \dfrac{D}{2}\,\dfrac{\pi}{2} + 2\left(\dfrac{D}{2} + A\right) = r_i\,\dfrac{\pi}{2} + #uK:3#\,\mathrm{m}")
ECKE = {
    "id": "eckstuetze", "titel": "Eckstütze mit Durchstanzbügeln", "system": "stanz_ecke",
    "untertitel": "Runde Eckstütze: Rundschnitt, v_Rd,max, äußerer Rundschnitt, sechs Bügelreihen",
    "quelle": "Finckh: Stahlbetonkonstruktion", "auflage": "Springer Vieweg 2023", "abschnitt": "Abschn. 7.7, S. 322–330", "kap": "7.7",
    "abb2": "Erforderliche Bügelfläche je Reihe",
    "aufgabe": ("Runde Eckstütze ($D = 35\\,\\mathrm{cm}$, $A = 20\\,\\mathrm{cm}$ vom Deckenrand) unter einer Flachdecke $h = 28\\,\\mathrm{cm}$ aus C30/37 (XC3), "
                "regelmäßiges ausgesteiftes Stützenraster. $V_{Ed} = 230\\,\\mathrm{kN}$, $V_{Ek} = 165\\,\\mathrm{kN}$, oben $15\\,\\mathrm{cm^2/m}$ je Richtung. "
                "Gesucht sind der Durchstanznachweis, die Durchstanzbügel nach DIN EN 1992-1-1 mit allen Reihen, Mindestmoment und Kollapsbewehrung."),
    "fest": [["Beton", "C30/37, XC3"], ["Stütze", "rund, Eckstütze"], ["Bewehrung", "B500, oben Ø16, Bügel Ø8"], ["β", "1,5 (konstant)"]],
    "eingaben": [
        {"id": "beton", "label": "Betonfestigkeitsklasse", "typ": "auswahl", "wert": "C30/37", "werte": ["C25/30", "C30/37", "C35/45", "C40/50"]},
        {"id": "xk", "label": "Expositionsklasse", "typ": "auswahl", "wert": "XC3", "werte": ["XC1", "XC2", "XC3", "XC4"]},
        {"id": "h", "label": "Deckendicke $h$", "einheit": "m", "wert": 0.28, "step": 0.01, "d": 2},
        {"id": "D", "label": "Stützendurchmesser $D$", "einheit": "m", "wert": 0.35, "step": 0.01, "d": 2},
        {"id": "A", "label": "Randabstand $A$", "einheit": "m", "wert": 0.20, "step": 0.01, "d": 2},
        {"id": "VEd", "label": "Stützenkraft $V_{Ed}$", "einheit": "kN", "wert": 230, "step": 1, "d": 0},
        {"id": "VEk", "label": "Stützenkraft $V_{Ek}$", "einheit": "kN", "wert": 165, "step": 1, "d": 0},
        {"id": "asl", "label": "Obere Bewehrung $a_s$", "einheit": "cm²/m", "wert": 15.0, "step": 0.1, "d": 1},
    ],
    "konstanten": {"beta": 1.5},
    "ergebnisse": [
        {"titel": "Einwirkung", "wert": "vEd", "d": 3, "einheit": "MN/m²", "sub": "$u_1 = #u1:2#\\,\\mathrm{m}$, $\\beta = 1{,}5$"},
        {"titel": "Maximalwiderstand", "wert": "etaMax", "d": 2, "eta": "etaMax", "einheit": "", "sub": "$v_{Rd,max} = #vmax:3#\\,\\mathrm{MN/m^2}$"},
        {"titel": "Bügelreihen", "wert": "n", "d": 0, "einheit": "", "sub": "$u_{out} = #uout:2#\\,\\mathrm{m}$"},
        {"titel": "Grundwert der Bügel", "wert": "Asw", "d": 2, "einheit": "cm²", "sub": "Reihe 1: $#A1:1#\\,\\mathrm{cm^2}$"},
    ],
    "schritte": [
        {"abschnitt": A1, "seite": 323, "titel": "Statische Nutzhöhen", "skript": f"{S6}, Folie 5",
         "frage": "Bestimme die Nutzhöhen der beiden Lagen (Ø16, #xk#) und die mittlere Nutzhöhe.",
         "formel": [r"d_x = h - c_{nom} - \dfrac{\phi}{2}, \qquad d_y = d_x - \phi, \qquad d = \dfrac{d_x + d_y}{2}"],
         "einsetzen": [r"c_{nom} = #cnom:0#\,\mathrm{mm}: \quad d_x = #hcm:1# - #cnomcm:1# - 0{,}8 = #dxcm:1#\,\mathrm{cm}, \quad d_y = #dycm:1#\,\mathrm{cm}, \quad d = #dcm:1#\,\mathrm{cm}"],
         "pruefen": [{"id": "dcm", "label": "d", "einheit": "cm"}],
         "werte": [{"id": "fck", "expr": "FCK(beton)", "d": 0}, {"id": "cnom", "expr": "Math.max(expo(xk).cdur, 16) + expo(xk).dc", "d": 0}, {"id": "cnomcm", "expr": "cnom/10", "d": 1},
                   {"id": "hcm", "expr": "h*100", "d": 1}, {"id": "dxcm", "expr": "hcm - cnomcm - 0.8", "d": 1}, {"id": "dycm", "expr": "dxcm - 1.6", "d": 1},
                   {"id": "dcm", "expr": "(dxcm + dycm)/2", "d": 1}, {"id": "d", "expr": "dcm/100", "d": 3}]},
        {"abschnitt": A1, "seite": 323, "titel": "Kritischer Rundschnitt an der runden Eckstütze", "skript": f"{S6}, Folie 6",
         "frage": "Berechne $u_1$: Viertelkreis im Abstand $2d$ um die Stütze und zwei Geraden zum Deckenrand.",
         "formel": [r"u_1 = \left(2d + \dfrac{D}{2}\right)\dfrac{\pi}{2} + 2\left(\dfrac{D}{2} + A\right)"],
         "einsetzen": [r"u_1 = \left(2 \cdot #dcm:1# + \dfrac{#Dcm:0#}{2}\right)\dfrac{\pi}{2} + 2\left(\dfrac{#Dcm:0#}{2} + #Acm:0#\right) = #u1cm:1#\,\mathrm{cm}"],
         "pruefen": [{"id": "u1", "label": "u_1", "einheit": "m"}],
         "werte": [{"id": "Dcm", "expr": "D*100", "d": 0}, {"id": "Acm", "expr": "A*100", "d": 0}, {"id": "u1cm", "expr": "(2*dcm + Dcm/2)*Math.PI/2 + 2*(Dcm/2 + Acm)", "d": 1},
                   {"id": "u1", "expr": "u1cm/100", "d": 3}, {"id": "uK", "expr": "D/2*Math.PI/2 + 2*(D/2 + A)", "d": 3}]},
        {"abschnitt": A1, "seite": 324, "titel": "Einwirkung mit konstantem Faktor", "skript": f"{S6}, Folie 7",
         "frage": "Berechne $v_{Ed}$ mit dem konstanten Faktor der Eckstütze.",
         "formel": [r"v_{Ed} = \dfrac{\beta\,V_{Ed}}{u_1\,d}, \qquad \beta_{Ecke} = 1{,}5"],
         "einsetzen": [r"v_{Ed} = \dfrac{1{,}5 \cdot #VEdMN:3#\,\mathrm{MN}}{#u1:3#\,\mathrm{m} \cdot #d:3#\,\mathrm{m}} = #vEd:3#" + MN2],
         "pruefen": [{"id": "vEd", "label": "v_{Ed}", "einheit": "MN/m²"}],
         "werte": [{"id": "VEdMN", "expr": "VEd/1000", "d": 3}, {"id": "vEd", "expr": "beta*VEdMN/(u1*d)", "d": 3}, {"id": "CRd", "expr": "0.12", "d": 2}]},
        *vrdc_schritte(A2, 324, f"{S6}, Folie 8–11",
                       r"\rho_l = \dfrac{#asl:1#}{100 \cdot #dcm:1#} = #rho:4# \le #rhomax:4#",
                       [{"id": "rhomax", "expr": "Math.min(0.02, 0.5*0.85*fck/1.5/435)", "d": 4}, {"id": "rho", "expr": "Math.min(asl/(100*dcm), rhomax)", "d": 4}],
                       "Wie im Skript wird für beide Richtungen die mittlere Nutzhöhe verwendet; Rand- und Eckstützen: C_Rd,c = 0,12."),
        {"abschnitt": A2, "seite": 325, "titel": "Maximaler Durchstanzwiderstand", "skript": f"{S6}, Folie 12",
         "frage": "Prüfe, ob Bügel nach Norm überhaupt ausreichen können.",
         "formel": [r"v_{Ed} \le v_{Rd,max} = 1{,}4\,v_{Rd,c}"],
         "einsetzen": [r"v_{Rd,max} = 1{,}4 \cdot #vRc:3# = #vmax:3#" + MN2,
                       {"wenn": "vEd <= vmax", "t": r"v_{Ed} = #vEd:3# \le #vmax:3# \quad\checkmark\ \text{Bügel möglich}"},
                       {"wenn": "vEd > vmax", "t": r"v_{Ed} = #vEd:3# > #vmax:3# \;\Rightarrow\; \text{Platte, Beton oder Längsbewehrung ändern}"}],
         "pruefen": [{"id": "vmax", "label": "v_{Rd,max}", "einheit": "MN/m²"}],
         "werte": [{"id": "vmax", "expr": "1.4*vRc", "d": 3}, {"id": "etaMax", "expr": "vEd/vmax", "d": 2}]},
        {"abschnitt": A3, "seite": 325, "titel": "Äußerer Rundschnitt", "skript": f"{S6}, Folie 13–14",
         "frage": "Bestimme $u_{out}$ und seinen Abstand $r_{out}$ vom Stützenrand.",
         "text": "Wie im Skript wird für den äußeren Rundschnitt $v_{min}$ angesetzt. Der Umfang wächst wie $u_1$: $u_{out} = r_{out}\\,\\pi/2 + (D/2)\\,\\pi/2 + 2\\,(D/2 + A)$.",
         "formel": [r"u_{out} = \dfrac{\beta\,V_{Ed}}{d\,v_{min}}, \qquad r_{out} = \dfrac{2}{\pi}\left(u_{out} - \dfrac{D}{2}\,\dfrac{\pi}{2} - 2\left(\dfrac{D}{2} + A\right)\right)"],
         "einsetzen": [r"u_{out} = \dfrac{1{,}5 \cdot #VEdMN:3#}{#d:3# \cdot #vmin:3#} = #uout:2#\,\mathrm{m}",
                       r"r_{out} = \dfrac{2}{\pi}\,(#uout:2# - #uK:3#) = #rout:3#\,\mathrm{m}"],
         "notiz": "Das Skript (Teil 5, Gl. 30) schreibt allgemein v_Rd,c; im Beispiel wird mit v_min gerechnet (sichere Seite). Das Skript rundet v_min auf 0,51 – daher dort u_out = 2,95 m, s_r = 15,4 cm und A_sw = 2,3 cm²; mit dem ungerundeten Wert ergeben sich etwa 3 % kleinere Werte.",
         "pruefen": [{"id": "uout", "label": "u_{out}", "einheit": "m"}, {"id": "rout", "label": "r_{out}", "einheit": "m"}],
         "werte": [{"id": "uout", "expr": "beta*VEdMN/(d*vmin)", "d": 3}, {"id": "rout", "expr": "2/Math.PI*(uout - uK)", "d": 3}]},
        {"abschnitt": A3, "seite": 326, "titel": "Anzahl und Abstände der Bügelreihen", "skript": f"{S6}, Folie 15–16",
         "frage": "Bestimme die Anzahl der Reihen ($s_0 = 0{,}5d$, äußerste Reihe $1{,}5d$ vor $u_{out}$, $s_r \\le 0{,}75d$) und den radialen Abstand.",
         "formel": [r"n = 1 + \dfrac{r_{out} - 0{,}5d - 1{,}5d}{0{,}75d}, \qquad s_0 = 0{,}5d, \qquad s_r = \dfrac{r_{out} - 2d}{n - 1}"],
         "einsetzen": [r"n = 1 + \dfrac{#rout:3# - 2 \cdot #d:3#}{0{,}75 \cdot #d:3#} = #n0:2# \;\Rightarrow\; n = #n:0#",
                       r"s_0 = 0{,}5 \cdot #d:3# = #s0:3#\,\mathrm{m}, \qquad s_r = \dfrac{#rout:3# - 2 \cdot #d:3#}{#n:0# - 1} = #sr:3#\,\mathrm{m}"],
         "pruefen": [{"id": "n", "label": "n", "einheit": "Reihen"}, {"id": "sr", "label": "s_r", "einheit": "m"}],
         "werte": [{"id": "n0", "expr": "1 + (rout - 2*d)/(0.75*d)", "d": 2}, {"id": "n", "expr": f"Math.min({NMAX}, Math.max(2, Math.ceil(n0 - 1e-9)))", "d": 0},
                   {"id": "s0", "expr": "0.5*d", "d": 3}, {"id": "sr", "expr": "Math.max(0.01, (rout - 2*d)/(n - 1))", "d": 3}]},
        {"abschnitt": A3, "seite": 327, "titel": "Grundwert der Bügelbewehrung", "skript": f"{S6}, Folie 17–18",
         "frage": "Löse $v_{Rd,cs} = v_{Ed}$ nach $A_{sw}$ auf (vertikale Bügel).",
         "formel": [r"v_{Rd,cs} = 0{,}75\,v_{Rd,c} + 1{,}5\,\dfrac{d}{s_r}\,\dfrac{A_{sw}\,f_{ywd,ef}}{u_1\,d}, \qquad f_{ywd,ef} = 250 + 0{,}25\,d \le 435"],
         "einsetzen": [r"f_{ywd,ef} = 250 + 0{,}25 \cdot #dmm:0# = #fy:1#\,\mathrm{N/mm^2}",
                       r"v_{Rd,cs} = #vc075:3# + \dfrac{1{,}5 \cdot #fy:1#}{#sr:3# \cdot #u1:3#}\,A_{sw} = #vc075:3# + #fak:0#\,A_{sw}",
                       r"A_{sw} = \dfrac{#vEd:3# - #vc075:3#}{#fak:0#} = #Asw:2#\,\mathrm{cm^2}"],
         "pruefen": [{"id": "Asw", "label": "A_{sw}", "einheit": "cm²"}],
         "werte": [{"id": "fy", "expr": "Math.min(435, 250 + 0.25*dmm)", "d": 1}, {"id": "vc075", "expr": "0.75*vRc", "d": 3},
                   {"id": "fak", "expr": "1.5*fy/(sr*u1)", "d": 0}, {"id": "Asw", "expr": "Math.max(0, vEd - vc075)/fak*1e4", "d": 2}]},
        {"abschnitt": A3, "seite": 327, "titel": "Bügelfläche je Reihe", "skript": f"{S6}, Folie 19–22",
         "frage": "Bestimme für jede Reihe die Bügelfläche (Reihe 1: ×2,5, Reihe 2: ×1,4) und bezieh sie auf den Umfang der Reihe.",
         "formel": [r"A_{sw,i} = \kappa_{sw,i}\,A_{sw}, \qquad a_{sw,i} = \dfrac{A_{sw,i}}{u_i}"],
         "einsetzen": TZ1,
         "pruefen": [{"id": "a1", "label": "a_{sw,1}", "einheit": "cm²/m"}],
         "werte": TW1},
        {"abschnitt": A4, "seite": 328, "titel": "Bügeldurchmesser und tangentiale Abstände", "skript": f"{S6}, Folie 25–27",
         "frage": "Prüfe den Bügeldurchmesser Ø8 und wähle für die erste und die letzte Reihe den tangentialen Abstand.",
         "text": "Tangential innerhalb von $2d$ höchstens $1{,}5d$, außerhalb höchstens $2{,}0d$; Abstände auf 5 cm abgerundet.",
         "formel": [r"\varnothing \le 0{,}05\,d, \qquad s_t = \dfrac{A_{\varnothing 8}}{a_{sw,i}} \le 1{,}5d \ \text{bzw.}\ 2{,}0d"],
         "einsetzen": [r"\varnothing_{max} = 0{,}05 \cdot #dmm:0# = #phimax:1#\,\mathrm{mm} \ge 8\,\mathrm{mm}\ \checkmark",
                       r"\text{Reihe 1: } s_t = \dfrac{0{,}503}{#a1:2#} \to #st1:0#\,\mathrm{cm} \;\Rightarrow\; a_{sw} = #av1:2#\,\mathrm{cm^2/m}",
                       r"\text{Reihe #n:0#: } s_t \to #stn:0#\,\mathrm{cm} \;\Rightarrow\; a_{sw} = #avn:2#\,\mathrm{cm^2/m}"],
         "pruefen": [{"id": "st1", "label": "s_{t,1}", "einheit": "cm"}],
         "werte": [{"id": "phimax", "expr": "0.05*dmm", "d": 1},
                   {"id": "st1", "expr": "Math.max(5, Math.floor(Math.min(50.3/a1, (r1 <= 2*d ? 1.5 : 2.0)*dcm)/5)*5)", "d": 0}, {"id": "av1", "expr": "50.3/st1", "d": 2},
                   {"id": "an", "expr": "[a1, a2, a3, a4, a5, a6, a7, a8][n - 1]", "d": 2}, {"id": "rn", "expr": "[r1, r2, r3, r4, r5, r6, r7, r8][n - 1]", "d": 3},
                   {"id": "stn", "expr": "Math.max(5, Math.floor(Math.min(50.3/an, (rn <= 2*d ? 1.5 : 2.0)*dcm)/5)*5)", "d": 0}, {"id": "avn", "expr": "50.3/stn", "d": 2}]},
        {"abschnitt": A4, "seite": 328, "titel": "Mindestmoment und Kollapsbewehrung", "skript": f"{S6}, Folie 23–24",
         "frage": "Bestimme das Mindestmoment der Eckstütze ($\\eta = 0{,}5$) und die Kollapsbewehrung aus Ø12.",
         "formel": [r"m_{Ed} = \pm 0{,}5\,V_{Ed}, \quad a_{s} \approx \dfrac{m_{Ed}}{0{,}9\,d\,f_{yd}}, \qquad A_{s,Kollaps} = \dfrac{V_{Ek}}{f_{yk}}"],
         "einsetzen": [r"m_{Ed} = \pm 0{,}5 \cdot #VEd:0# = \pm #mEd:1#\,\mathrm{kNm/m} \;\Rightarrow\; a_s \approx \dfrac{#mEdc:0#}{0{,}9 \cdot #dcm:1# \cdot 43{,}5} = #asm:1#\,\mathrm{cm^2/m}",
                       r"A_{s,erf} = \dfrac{#VEk:0#}{50} = #AsK:2#\,\mathrm{cm^2} \;\Rightarrow\; #nK:0#\,\varnothing 12 = #AsKg:2#\,\mathrm{cm^2}"],
         "notiz": "Das Skript gibt für das Mindestmoment 12 cm²/m an; mit z = 0,9 d ergeben sich rund 12,8 cm²/m. Kollaps: Stabzahl auf eine gerade Zahl aufgerundet (je Richtung gleich viele), wie 4 Ø12 im Skript.",
         "pruefen": [{"id": "AsK", "label": "A_{s,erf}", "einheit": "cm²"}],
         "werte": [{"id": "mEd", "expr": "0.5*VEd", "d": 1}, {"id": "mEdc", "expr": "mEd*100", "d": 0}, {"id": "asm", "expr": "mEdc/(0.9*dcm*43.5)", "d": 1},
                   {"id": "AsK", "expr": "VEk/50", "d": 2}, {"id": "nK", "expr": "Math.max(2, 2*Math.ceil(Math.ceil(AsK/1.131 - 1e-9)/2))", "d": 0}, {"id": "AsKg", "expr": "nK*1.131", "d": 2}]},
    ],
}

# =====================================================================================================================
# 2  Innenstütze mit Dübelleisten (Finckh 7.8 / Skript Teil 7)
# =====================================================================================================================
S7 = "Skript Durchstanzen Teil 7"
B1, B2, B3, B4 = "7.8.1 Einwirkung", "7.8.2 Widerstände", "7.8.3 Doppelkopfbolzen", "7.8.4 Konstruktion"
DUEBEL = {
    "id": "duebelleisten", "titel": "Innenstütze mit Dübelleisten", "system": "stanz_duebel",
    "untertitel": "Durchstanzbewehrung nach Zulassung: k_max, Bereich C, äußerer Rundschnitt",
    "quelle": "Finckh: Stahlbetonkonstruktion", "auflage": "Springer Vieweg 2023", "abschnitt": "Abschn. 7.8, S. 330–336", "kap": "7.8",
    "abb2": "Querkräfte und Widerstände im Vergleich",
    "aufgabe": ("Innenstütze 30 × 40 cm einer Flachdecke $h = 30\\,\\mathrm{cm}$ (C30/37, XC3) mit hoher Verkehrslast. "
                "Lasteinzugsfläche $6{,}05 \\times 4{,}572\\,\\mathrm{m}$ wie im Beispiel ohne Durchstanzbewehrung, $\\beta = 1{,}424$. "
                "Bemessen werden Dübelleisten mit Doppelkopfbolzen nach Zulassung (Produktbeispiel ETA-13/0076)."),
    "fest": [["Beton", "C30/37, XC3"], ["Stütze", "Innenstütze 30 × 40 cm"], ["Bolzen", "Doppelkopfbolzen, B500"], ["Zulassung", "ETA-13/0076, EOTA TR060"]],
    "eingaben": [
        {"id": "beton", "label": "Betonfestigkeitsklasse", "typ": "auswahl", "wert": "C30/37", "werte": ["C25/30", "C30/37", "C35/45", "C40/50"]},
        {"id": "h", "label": "Deckendicke $h$", "einheit": "m", "wert": 0.30, "step": 0.01, "d": 2},
        {"id": "a", "label": "Stützenseite $a$", "einheit": "m", "wert": 0.30, "step": 0.01, "d": 2},
        {"id": "b", "label": "Stützenseite $b$", "einheit": "m", "wert": 0.40, "step": 0.01, "d": 2},
        {"id": "gk2", "label": "Ausbaulast $g_{k2}$", "einheit": "kN/m²", "wert": 2.15, "step": 0.05, "d": 2},
        {"id": "qk", "label": "Verkehrslast $q_k$", "einheit": "kN/m²", "wert": 12.5, "step": 0.1, "d": 1},
        {"id": "beta", "label": "Lasterhöhungsfaktor $\\beta$", "einheit": "", "wert": 1.424, "step": 0.001, "d": 3},
        {"id": "rho", "label": "Bewehrungsgrad $\\rho_l$", "einheit": "", "wert": 0.014, "step": 0.0001, "d": 4},
        {"id": "dA", "label": "Bolzendurchmesser $d_A$", "einheit": "mm", "wert": 16, "step": 1, "d": 0},
    ],
    "konstanten": {"ALE": 27.6606, "kmax": 1.96, "etaZ": 1.05},
    "ergebnisse": [
        {"titel": "Bemessungslast", "wert": "bV", "d": 3, "einheit": "MN", "sub": "$V_{Ed} = #VEd:0#\\,\\mathrm{kN}$"},
        {"titel": "Maximalwiderstand", "wert": "etaMax", "d": 2, "eta": "etaMax", "einheit": "", "sub": "$V_{Rd,max} = #VRmax:3#\\,\\mathrm{MN}$"},
        {"titel": "Bolzen im Bereich C", "wert": "nB", "d": 0, "einheit": "", "sub": "8 Leisten × $#nc:0#$, $V_{Rd,sy} = #VRsy:3#\\,\\mathrm{MN}$"},
        {"titel": "Äußerer Rundschnitt", "wert": "uout", "d": 2, "einheit": "m", "sub": "$r_{out} = #rout:2#\\,\\mathrm{m}$, $#n:0#$ Reihen"},
    ],
    "schritte": [
        {"abschnitt": B1, "seite": 331, "titel": "Bemessungslast und Stützenkraft", "skript": f"{S7}, Folie 6–7",
         "frage": "Bestimme $e_d$ und $V_{Ed}$ aus der Lasteinzugsfläche $6{,}05 \\times 4{,}572\\,\\mathrm{m}$.",
         "formel": [r"e_d = 1{,}35\,(25 \cdot h + g_{k2}) + 1{,}5\,q_k, \qquad V_{Ed} = e_d\,A_{LE}"],
         "einsetzen": [rf"e_d = 1{{,}}35 \cdot (25 \cdot #h:2# + #gk2:2#) + 1{{,}}5 \cdot #qk:1# = #ed:2#{kN2}",
                       r"V_{Ed} = #ed:2# \cdot 6{,}05 \cdot 4{,}572 = #VEd:0#\,\mathrm{kN}"],
         "pruefen": [{"id": "VEd", "label": "V_{Ed}", "einheit": "kN"}],
         "werte": [{"id": "fck", "expr": "FCK(beton)", "d": 0}, {"id": "ed", "expr": "1.35*(25*h + gk2) + 1.5*qk", "d": 2}, {"id": "VEd", "expr": "ed*ALE", "d": 1}]},
        {"abschnitt": B1, "seite": 331, "titel": "Nutzhöhe und kritischer Rundschnitt", "skript": f"{S7}, Folie 8–9",
         "frage": "Bestimme $d$ (Ø16, $c_{nom} = 35\\,\\mathrm{mm}$), $u_0$ und $u_1$.",
         "formel": [r"d = \dfrac{d_x + d_y}{2}, \qquad u_0 = 2\,(a + b), \qquad u_1 = u_0 + 2\pi \cdot 2d"],
         "einsetzen": [r"d_x = #hcm:1# - 3{,}5 - 0{,}8 = #dxcm:1#, \quad d_y = #dycm:1#, \quad d = #dcm:1#\,\mathrm{cm}",
                       r"u_0 = 2 \cdot (#acm:0# + #bcm:0#) = #u0:0#\,\mathrm{cm}, \qquad u_1 = #u0m:2# + 4\pi \cdot #d:3# = #u1:3#\,\mathrm{m}"],
         "pruefen": [{"id": "u1", "label": "u_1", "einheit": "m"}],
         "werte": [{"id": "hcm", "expr": "h*100", "d": 1}, {"id": "dxcm", "expr": "hcm - 4.3", "d": 1}, {"id": "dycm", "expr": "dxcm - 1.6", "d": 1},
                   {"id": "dcm", "expr": "(dxcm + dycm)/2", "d": 1}, {"id": "d", "expr": "dcm/100", "d": 3}, {"id": "dmm", "expr": "dcm*10", "d": 0},
                   {"id": "acm", "expr": "a*100", "d": 0}, {"id": "bcm", "expr": "b*100", "d": 0}, {"id": "u0", "expr": "2*(acm + bcm)", "d": 0},
                   {"id": "u0m", "expr": "u0/100", "d": 2}, {"id": "u1", "expr": "u0m + 4*Math.PI*d", "d": 3}]},
        {"abschnitt": B1, "seite": 332, "titel": "Durchstanzbeanspruchung", "skript": f"{S7}, Folie 10",
         "frage": "Berechne $\\beta V_{Ed}$ und $v_{Ed}$.",
         "formel": [r"v_{Ed} = \dfrac{\beta\,V_{Ed}}{u_1\,d}"],
         "einsetzen": [r"\beta V_{Ed} = #beta:3# \cdot #VEdMN:3# = #bV:4#\,\mathrm{MN}, \qquad v_{Ed} = \dfrac{#bV:4#}{#u1:3# \cdot #d:3#} = #vEd:3#" + MN2],
         "pruefen": [{"id": "vEd", "label": "v_{Ed}", "einheit": "MN/m²"}],
         "werte": [{"id": "VEdMN", "expr": "VEd/1000", "d": 3}, {"id": "bV", "expr": "beta*VEdMN", "d": 4}, {"id": "vEd", "expr": "bV/(u1*d)", "d": 3}]},
        {"abschnitt": B2, "seite": 332, "titel": "Widerstand ohne Durchstanzbewehrung", "skript": f"{S7}, Folie 11–13",
         "frage": "Berechne $k$, $v_{min}$, $v_{Rd,c}$ und $V_{Rd,c} = v_{Rd,c}\\,u_1\\,d$.",
         "formel": [r"v_{Rd,c} = 0{,}12\,k\,(100\,\rho_l\,f_{ck})^{1/3} \ge v_{min}, \qquad V_{Rd,c} = v_{Rd,c}\,u_1\,d"],
         "einsetzen": [r"k = 1 + \sqrt{200/#dmm:0#} = #k:3#, \qquad v_{min} = #vmin:3#" + MN2,
                       r"v_{Rd,c} = 0{,}12 \cdot #k:3# \cdot (100 \cdot #rho:4# \cdot #fck:0#)^{1/3} = #vRc:3#" + MN2,
                       r"V_{Rd,c} = #vRc:3# \cdot #u1:3# \cdot #d:3# = #VRc:3#\,\mathrm{MN}",
                       {"wenn": "bV > VRc", "t": r"\beta V_{Ed} = #bV:3# > V_{Rd,c} \;\Rightarrow\; \text{Durchstanzbewehrung erforderlich}"},
                       {"wenn": "bV <= VRc", "t": r"\beta V_{Ed} = #bV:3# \le V_{Rd,c} \quad\checkmark\ \text{ohne Durchstanzbewehrung}"}],
         "notiz": "Das Skript rechnet mit ρ_l = 0,014. Mit den genannten 9 cm²/m ergäbe sich nur etwa 0,0036 – der Wert 0,014 setzt deutlich mehr obere Bewehrung voraus. Er ist hier als Regler einstellbar.",
         "pruefen": [{"id": "VRc", "label": "V_{Rd,c}", "einheit": "MN"}],
         "werte": [{"id": "k", "expr": "Math.min(2, 1 + Math.sqrt(200/dmm))", "d": 3}, {"id": "vmin", "expr": "0.035*Math.pow(k, 1.5)*Math.sqrt(fck)", "d": 3},
                   {"id": "vRc", "expr": "Math.max(0.12*k*Math.cbrt(100*rho*fck), vmin)", "d": 3}, {"id": "VRc", "expr": "vRc*u1*d", "d": 3}]},
        {"abschnitt": B2, "seite": 332, "titel": "Maximaler Widerstand mit Dübelleisten", "skript": f"{S7}, Folie 14",
         "frage": "Prüfe $\\beta V_{Ed} \\le V_{Rd,max}$ mit $k_{max} = 1{,}96$ aus der Zulassung.",
         "formel": [r"v_{Rd,max} = k_{max}\,v_{Rd,c}, \qquad V_{Rd,max} = v_{Rd,max}\,u_1\,d"],
         "einsetzen": [r"v_{Rd,max} = 1{,}96 \cdot #vRc:3# = #vmax:3#" + MN2 + r", \qquad V_{Rd,max} = #vmax:3# \cdot #u1:3# \cdot #d:3# = #VRmax:3#\,\mathrm{MN}",
                       {"wenn": "bV <= VRmax", "t": r"#bV:3# \le #VRmax:3# \quad\checkmark"},
                       {"wenn": "bV > VRmax", "t": r"#bV:3# > #VRmax:3# \;\Rightarrow\; \text{auch mit Dübelleisten nicht ausreichend}"}],
         "pruefen": [{"id": "VRmax", "label": "V_{Rd,max}", "einheit": "MN"}],
         "werte": [{"id": "vmax", "expr": "kmax*vRc", "d": 3}, {"id": "VRmax", "expr": "vmax*u1*d", "d": 3}, {"id": "etaMax", "expr": "bV/VRmax", "d": 2}]},
        {"abschnitt": B3, "seite": 333, "titel": "Doppelkopfbolzen im Bereich C", "skript": f"{S7}, Folie 16–18",
         "frage": "Bestimme die Mindestanzahl der Bolzen im Bereich C und weise die Wahl mit 8 Leisten nach ($\\eta = 1{,}05$, $\\gamma_s = 1{,}15$).",
         "formel": [r"x = \dfrac{4\,\gamma_s\,\eta\,\beta V_{Ed}}{d_A^2\,\pi\,f_{yk}}, \qquad V_{Rd,sy} = m_c\,n_c\,\dfrac{A_A\,f_{yd}}{\eta}"],
         "einsetzen": [r"x = \dfrac{4 \cdot 1{,}15 \cdot 1{,}05 \cdot #bVkN:1# \cdot 10^3}{#dA:0#^2 \cdot \pi \cdot 500} = #x:2# \;\Rightarrow\; #nB:0#\ \text{Bolzen: } m_c = 8,\ n_c = #nc:0#",
                       r"V_{Rd,sy} = 8 \cdot #nc:0# \cdot \dfrac{#AA:2# \cdot 0{,}0435}{1{,}05} = #VRsy:3#\,\mathrm{MN} \ge #bV:3#\,\mathrm{MN}\ \checkmark"],
         "pruefen": [{"id": "x", "label": "x", "einheit": "Bolzen"}, {"id": "VRsy", "label": "V_{Rd,sy}", "einheit": "MN"}],
         "werte": [{"id": "bVkN", "expr": "bV*1000", "d": 1}, {"id": "x", "expr": "4*1.15*etaZ*bVkN*1000/(dA*dA*Math.PI*500)", "d": 2},
                   {"id": "nc", "expr": "Math.ceil(Math.ceil(x - 1e-9)/8)", "d": 0}, {"id": "nB", "expr": "8*nc", "d": 0},
                   {"id": "AA", "expr": "Math.PI*dA*dA/400", "d": 2}, {"id": "VRsy", "expr": "8*nc*AA*0.0435/etaZ", "d": 3}]},
        {"abschnitt": B3, "seite": 334, "titel": "Äußerer Rundschnitt", "skript": f"{S7}, Folie 19–21",
         "frage": "Bestimme $v_{Rd,c,out}$ (Vorfaktor 0,10), $u_{out}$ und $r_{out}$.",
         "formel": [r"v_{Rd,c,out} = 0{,}10\,k\,(100\,\rho_l\,f_{ck})^{1/3}, \quad u_{out} = \dfrac{\beta V_{Ed}}{v_{Rd,c,out}\,d}, \quad r_{out} = \dfrac{u_{out} - u_0}{2\pi}"],
         "einsetzen": [r"v_{Rd,c,out} = 0{,}10 \cdot #k:3# \cdot (100 \cdot #rho:4# \cdot #fck:0#)^{1/3} = #vout:3#" + MN2,
                       r"u_{out} = \dfrac{#bV:4#}{#vout:3# \cdot #d:3#} = #uout:2#\,\mathrm{m}, \qquad r_{out} = \dfrac{#uout:2# - #u0m:2#}{2\pi} = #rout:3#\,\mathrm{m}"],
         "pruefen": [{"id": "uout", "label": "u_{out}", "einheit": "m"}, {"id": "rout", "label": "r_{out}", "einheit": "m"}],
         "werte": [{"id": "vout", "expr": "Math.max(0.1*k*Math.cbrt(100*rho*fck), 0)", "d": 3}, {"id": "uout", "expr": "bV/(vout*d)", "d": 3},
                   {"id": "rout", "expr": "(uout - u0m)/(2*Math.PI)", "d": 3}]},
        {"abschnitt": B4, "seite": 334, "titel": "Reihen und radiale Abstände", "skript": f"{S7}, Folie 22–24",
         "frage": "Bestimme die Anzahl der Reihen und prüfe, ob die zweite Reihe noch im Bereich C ($\\le 1{,}125d$) liegt.",
         "formel": [r"n = 1 + \dfrac{r_{out} - 0{,}5d - 1{,}5d}{0{,}75d}, \qquad s_0 + s_r \le 1{,}125\,d"],
         "einsetzen": [r"n = 1 + \dfrac{#rout:3# - 2 \cdot #d:3#}{0{,}75 \cdot #d:3#} = #n0:2# \;\Rightarrow\; n = #n:0#",
                       r"s_0 = 0{,}5d = #s0a:1#\,\mathrm{cm},\ s_r = #sra:1#\,\mathrm{cm}: \quad s_0 + s_r = #sum:1#\,\mathrm{cm}",
                       {"wenn": "sum > 112.5*d", "t": r"> 1{,}125\,d = #c1125:1#\,\mathrm{cm} \;\Rightarrow\; s_0 = 0{,}45d = #s0cm:1#\,\mathrm{cm},\ s_r = 0{,}675d = #srcm:1#\,\mathrm{cm}"},
                       {"wenn": "sum <= 112.5*d", "t": r"\le 1{,}125\,d = #c1125:1#\,\mathrm{cm}\ \checkmark"}],
         "pruefen": [{"id": "n", "label": "n", "einheit": "Reihen"}],
         "werte": [{"id": "n0", "expr": "1 + (rout - 2*d)/(0.75*d)", "d": 2}, {"id": "n", "expr": f"Math.min({NMAX}, Math.max(2, Math.ceil(n0 - 1e-9)))", "d": 0},
                   {"id": "s0a", "expr": "50*d", "d": 1}, {"id": "sra", "expr": "Math.max(1, (rout - 2*d)/(n - 1)*100)", "d": 1}, {"id": "sum", "expr": "s0a + sra", "d": 1},
                   {"id": "c1125", "expr": "112.5*d", "d": 1}, {"id": "s0cm", "expr": "sum > c1125 ? 45*d : s0a", "d": 1}, {"id": "srcm", "expr": "sum > c1125 ? 67.5*d : sra", "d": 1},
                   {"id": "s0", "expr": "s0cm/100", "d": 3}, {"id": "sr", "expr": "srcm/100", "d": 3}]},
        {"abschnitt": B4, "seite": 335, "titel": "Mindestmoment und Kollapsbewehrung", "skript": f"{S7}, Folie 25–26",
         "frage": "Bestimme das Mindestmoment ($\\eta = 0{,}125$) mit Bewehrung und die Kollapsbewehrung aus Ø20.",
         "formel": [r"m_{Ed} = 0{,}125\,V_{Ed}, \quad a_s = \dfrac{m_{Ed}}{0{,}9\,d\,f_{yd}}, \qquad A_{s} = \dfrac{V_{Ek}}{f_{yk}},\ V_{Ek} = (25h + g_{k2} + q_k)\,A_{LE}"],
         "einsetzen": [r"m_{Ed} = 0{,}125 \cdot #VEd:0# = #mEd:1#\,\mathrm{kNm/m} \;\Rightarrow\; a_s = #asm:1#\,\mathrm{cm^2/m}",
                       r"V_{Ek} = #ek:2# \cdot 27{,}66 = #VEk:0#\,\mathrm{kN}, \quad A_{s,erf} = #AsK:1#\,\mathrm{cm^2} \;\Rightarrow\; #nK:0#\,\varnothing 20 = #AsKg:1#\,\mathrm{cm^2}"],
         "pruefen": [{"id": "asm", "label": "a_s", "einheit": "cm²/m"}],
         "werte": [{"id": "mEd", "expr": "0.125*VEd", "d": 1}, {"id": "asm", "expr": "mEd*100/(0.9*dcm*43.5)", "d": 1}, {"id": "ek", "expr": "25*h + gk2 + qk", "d": 2},
                   {"id": "VEk", "expr": "ek*ALE", "d": 0}, {"id": "AsK", "expr": "VEk/50", "d": 1},
                   {"id": "nK", "expr": "Math.max(2, 2*Math.ceil(Math.ceil(AsK/3.142 - 1e-9)/2))", "d": 0}, {"id": "AsKg", "expr": "nK*3.142", "d": 1}]},
    ],
}

# =====================================================================================================================
# 3  Tiefgarage: Innenstütze mit Bügeln (Vorlesungsbeispiel)
# =====================================================================================================================
ST = "Vorlesungsbeispiel Tiefgarage"
C1, C2, C3 = "Einwirkung und Rundschnitt", "Widerstand ohne und Maximalwert", "Durchstanzbügel nach Norm"
TW3, TZ3 = reihen_tabelle("4*c + 2*Math.PI*r", r"u_i = 4c + 2\pi\,r_i")
TIEFGARAGE = {
    "id": "tiefgarage", "titel": "Tiefgarage: Innenstütze mit Bügeln", "system": "stanz_innen",
    "untertitel": "Durchstanznachweis einer Tiefgaragendecke mit vier Bügelreihen",
    "quelle": "Vorlesungsbeispiel Tiefgarage", "auflage": "Betonbau IV", "abschnitt": "Folien 16–29", "kap": "TG",
    "wortlaut": {"quelle": "Vorlesung", "wert": "Vorlesungswert", "werte": "Vorlesungswerte", "hinweis": "Hinweis zur Vorlesung", "seite": "Folie"},
    "abb2": "Erforderliche Bügelfläche je Reihe",
    "aufgabe": ("Flachdecke einer Tiefgarage, $h = 30\\,\\mathrm{cm}$, C25/30, Stützenraster $7{,}0 \\times 6{,}0\\,\\mathrm{m}$, Innenstützen 30/30 cm, $c_{nom} = 35\\,\\mathrm{mm}$. "
                "Ständig $9{,}5$, Nutzlast Pkw $2{,}5\\,\\mathrm{kN/m^2}$. Die obere Bewehrung über der Stütze stammt aus der Biegebemessung (gemittelt über Stütz- und Gurtstreifen). "
                "Gesucht ist der Durchstanznachweis mit Bügelbewehrung nach DIN EN 1992-1-1."),
    "fest": [["Beton", "C25/30"], ["Stütze", "Innenstütze 30/30 cm"], ["Bewehrung", "B500, oben Ø16, Bügel Ø12"], ["Raster", "7,0 × 6,0 m"]],
    "eingaben": [
        {"id": "beton", "label": "Betonfestigkeitsklasse", "typ": "auswahl", "wert": "C25/30", "werte": ["C20/25", "C25/30", "C30/37", "C35/45"]},
        {"id": "h", "label": "Deckendicke $h$", "einheit": "m", "wert": 0.30, "step": 0.01, "d": 2},
        {"id": "c", "label": "Stützenbreite $b$", "einheit": "m", "wert": 0.30, "step": 0.01, "d": 2},
        {"id": "lx", "label": "Stützweite $l_x$", "einheit": "m", "wert": 7.0, "step": 0.05, "d": 2},
        {"id": "ly", "label": "Stützweite $l_y$", "einheit": "m", "wert": 6.0, "step": 0.05, "d": 2},
        {"id": "gk", "label": "Ständige Last $g_k$", "einheit": "kN/m²", "wert": 9.5, "step": 0.1, "d": 1},
        {"id": "qk", "label": "Nutzlast $q_k$", "einheit": "kN/m²", "wert": 2.5, "step": 0.05, "d": 2},
        {"id": "asx", "label": "Obere Bewehrung $a_{s,x}$", "einheit": "cm²/m", "wert": 13.1, "step": 0.1, "d": 1},
        {"id": "asy", "label": "Obere Bewehrung $a_{s,y}$", "einheit": "cm²/m", "wert": 11.7, "step": 0.1, "d": 1},
    ],
    "konstanten": {},
    "ergebnisse": [
        {"titel": "Einwirkung", "wert": "vEd", "d": 3, "einheit": "MN/m²", "sub": "$V_{Ed} = #VEd:1#\\,\\mathrm{kN}$, $\\beta = #beta:2#$"},
        {"titel": "Maximalwiderstand", "wert": "etaMax", "d": 2, "eta": "etaMax", "einheit": "", "sub": "$v_{Rd,max} = #vmax:3#\\,\\mathrm{MN/m^2}$"},
        {"titel": "Grundwert der Bügel", "wert": "Asw", "d": 2, "einheit": "cm²", "sub": "Reihe 1: $#A1:1#\\,\\mathrm{cm^2}$"},
        {"titel": "Bügelreihen", "wert": "n", "d": 0, "einheit": "", "sub": "$u_{out} = #uout:2#\\,\\mathrm{m}$"},
    ],
    "schritte": [
        {"abschnitt": C1, "seite": 16, "titel": "Stützenkraft der Innenstütze", "skript": f"{ST}, Folie 16",
         "frage": "Bestimme die Bemessungsquerkraft der Innenstütze aus der Fläche $l_x \\cdot l_y$.",
         "formel": [r"V_{Ed} = (1{,}35\,g_k + 1{,}5\,q_k)\,l_x\,l_y"],
         "einsetzen": [rf"V_{{Ed}} = (1{{,}}35 \cdot #gk:1# + 1{{,}}5 \cdot #qk:2#){kN2} \cdot #lx:2# \cdot #ly:2#\,\mathrm{{m^2}} = #VEd:1#\,\mathrm{{kN}}"],
         "pruefen": [{"id": "VEd", "label": "V_{Ed}", "einheit": "kN"}],
         "werte": [{"id": "fck", "expr": "FCK(beton)", "d": 0}, {"id": "VEd", "expr": "(1.35*gk + 1.5*qk)*lx*ly", "d": 1}]},
        {"abschnitt": C1, "seite": 17, "titel": "Lasterhöhungsfaktor", "skript": f"{ST}, Folie 17",
         "frage": "Prüfe, ob der konstante Faktor $\\beta = 1{,}1$ für die Innenstütze gilt.",
         "formel": [r"0{,}8 \le \dfrac{l_x}{l_y} \le 1{,}25 \;\Rightarrow\; \beta = 1{,}1"],
         "einsetzen": [r"\dfrac{l_x}{l_y} = \dfrac{#lx:2#}{#ly:2#} = #v:2#",
                       {"wenn": "v >= 0.8 - 1e-9 && v <= 1.25 + 1e-9", "t": r"\quad\checkmark\ \beta = 1{,}1"},
                       {"wenn": "!(v >= 0.8 - 1e-9 && v <= 1.25 + 1e-9)", "t": r"\quad\text{außerhalb – genaueres Verfahren nötig (hier weiter mit 1,1)}"}],
         "pruefen": [{"id": "v", "label": "l_x/l_y", "einheit": ""}],
         "werte": [{"id": "v", "expr": "lx/ly", "d": 2}, {"id": "beta", "expr": "1.1", "d": 2}]},
        {"abschnitt": C1, "seite": 18, "titel": "Nutzhöhe und Rundschnitt", "skript": f"{ST}, Folie 18–19",
         "frage": "Bestimme $d_x$, $d_y$ (Ø16, $c_{nom} = 35\\,\\mathrm{mm}$), $d$, $u_1$ und $v_{Ed}$.",
         "formel": [r"d = \dfrac{d_x + d_y}{2}, \qquad u_1 = 4b + 2\pi \cdot 2d, \qquad v_{Ed} = \dfrac{\beta\,V_{Ed}}{u_1\,d}"],
         "einsetzen": [r"d_x = #hcm:1# - 3{,}5 - 0{,}8 = #dxcm:1#\,\mathrm{cm}, \quad d_y = #dycm:1#\,\mathrm{cm}, \quad d = #dcm:1#\,\mathrm{cm}",
                       r"u_1 = 4 \cdot #ccm:0# + 4\pi \cdot #dcm:1# = #u1cm:1#\,\mathrm{cm}, \qquad v_{Ed} = \dfrac{1{,}1 \cdot #VEdMN:4#}{#u1:3# \cdot #d:3#} = #vEd:3#" + MN2],
         "pruefen": [{"id": "u1cm", "label": "u_1", "einheit": "cm"}, {"id": "vEd", "label": "v_{Ed}", "einheit": "MN/m²"}],
         "werte": [{"id": "hcm", "expr": "h*100", "d": 1}, {"id": "dxcm", "expr": "hcm - 4.3", "d": 1}, {"id": "dycm", "expr": "dxcm - 1.6", "d": 1},
                   {"id": "dcm", "expr": "(dxcm + dycm)/2", "d": 1}, {"id": "d", "expr": "dcm/100", "d": 3}, {"id": "ccm", "expr": "c*100", "d": 0},
                   {"id": "u1cm", "expr": "4*ccm + 4*Math.PI*dcm", "d": 1}, {"id": "u1", "expr": "u1cm/100", "d": 3},
                   {"id": "VEdMN", "expr": "VEd/1000", "d": 4}, {"id": "vEd", "expr": "beta*VEdMN/(u1*d)", "d": 3}, {"id": "u0d", "expr": "4*ccm/dcm", "d": 2},
                   {"id": "CRd", "expr": "u0d >= 4 ? 0.12 : 0.12*(0.1*u0d + 0.6)", "d": 3}]},
        *vrdc_schritte(C2, 20, f"{ST}, Folie 20–21",
                       r"\rho_{lx} = \dfrac{#asx:1#}{100 \cdot #dxcm:1#} = #rx:4#, \quad \rho_{ly} = \dfrac{#asy:1#}{100 \cdot #dycm:1#} = #ry:4#, \quad \rho_l = \sqrt{\rho_{lx}\rho_{ly}} = #rho:4#",
                       [{"id": "rx", "expr": "asx/(100*dxcm)", "d": 4}, {"id": "ry", "expr": "asy/(100*dycm)", "d": 4},
                        {"id": "rho", "expr": "Math.min(Math.sqrt(rx*ry), 0.02, 0.5*0.85*fck/1.5/435)", "d": 4}],
                       "Die Bewehrung ist über Stütz- und Gurtstreifen gemittelt: a_s,x = (16,08 + 10,05)/2 = 13,1 und a_s,y = (13,4 + 10,05)/2 = 11,7 cm²/m. Im Skript steht bei v_min der Vorfaktor 0,525 statt 0,0525 – gerechnet ist richtig (0,458)."),
        {"abschnitt": C2, "seite": 22, "titel": "Maximaler Durchstanzwiderstand", "skript": f"{ST}, Folie 22",
         "frage": "Prüfe $v_{Ed} \\le v_{Rd,max} = 1{,}4\\,v_{Rd,c}$.",
         "formel": [r"v_{Rd,max} = 1{,}4\,v_{Rd,c}"],
         "einsetzen": [r"v_{Rd,max} = 1{,}4 \cdot #vRc:3# = #vmax:3#" + MN2,
                       {"wenn": "vEd <= vmax", "t": r"v_{Ed} = #vEd:3# \le #vmax:3# \quad\checkmark"},
                       {"wenn": "vEd > vmax", "t": r"v_{Ed} = #vEd:3# > #vmax:3# \;\Rightarrow\; \text{Bügel reichen nicht}"}],
         "pruefen": [{"id": "vmax", "label": "v_{Rd,max}", "einheit": "MN/m²"}],
         "werte": [{"id": "vmax", "expr": "1.4*vRc", "d": 3}, {"id": "etaMax", "expr": "vEd/vmax", "d": 2}]},
        {"abschnitt": C3, "seite": 23, "titel": "Grundwert der Bügelbewehrung", "skript": f"{ST}, Folie 23–24",
         "frage": "Berechne $f_{ywd,ef}$ und $A_{sw}$ mit $s_r = 0{,}75\\,d$.",
         "formel": [r"A_{sw} = \dfrac{v_{Ed} - 0{,}75\,v_{Rd,c}}{1{,}5\,\dfrac{d}{s_r}\,f_{ywd,ef}\,\dfrac{1}{u_1\,d}}, \qquad f_{ywd,ef} = 250 + 0{,}25\,d"],
         "einsetzen": [r"s_r = 0{,}75 \cdot #dmm:0# = #srmm:0#\,\mathrm{mm}, \qquad f_{ywd,ef} = 250 + 0{,}25 \cdot #dmm:0# = #fy:1#\,\mathrm{N/mm^2}",
                       r"A_{sw} = \dfrac{#vEd:3# - 0{,}75 \cdot #vRc:3#}{1{,}5 \cdot \frac{1}{0{,}75} \cdot #fy:1# \cdot \frac{1}{#u1:3# \cdot #d:3#}} = #Asw:2#\,\mathrm{cm^2}"],
         "pruefen": [{"id": "Asw", "label": "A_{sw}", "einheit": "cm²"}],
         "werte": [{"id": "srmm", "expr": "0.75*dmm", "d": 0}, {"id": "sr", "expr": "srmm/1000", "d": 3}, {"id": "s0", "expr": "0.5*d", "d": 3},
                   {"id": "fy", "expr": "Math.min(435, 250 + 0.25*dmm)", "d": 1}, {"id": "Asw", "expr": "Math.max(0, vEd - 0.75*vRc)/(1.5/0.75*fy/(u1*d))*1e4", "d": 2}]},
        {"abschnitt": C3, "seite": 27, "titel": "Äußerer Rundschnitt und Anzahl der Reihen", "skript": f"{ST}, Folie 27",
         "frage": "Bestimme $u_{out}$ mit dem abgeminderten Widerstand und die Anzahl der Bügelreihen.",
         "formel": [r"u_{out} = \dfrac{\beta V_{Ed}}{\frac{0{,}15}{0{,}18}\,v_{Rd,c}\,d}, \qquad s_{out} = \dfrac{u_{out} - 4b}{2\pi}, \qquad n \ge \dfrac{s_{out} - 2d}{0{,}75d} + 1"],
         "einsetzen": [r"u_{out} = \dfrac{1{,}1 \cdot #VEdMN:4#}{0{,}833 \cdot #vRc:3# \cdot #d:3#} = #uout:2#\,\mathrm{m}, \qquad s_{out} = \dfrac{#uout:2# - 4 \cdot #c:2#}{2\pi} = #rout:2#\,\mathrm{m}",
                       r"n \ge \dfrac{#rout:2# - 2 \cdot #d:3#}{0{,}75 \cdot #d:3#} + 1 = #n0:2# \;\Rightarrow\; n = #n:0#"],
         "pruefen": [{"id": "uout", "label": "u_{out}", "einheit": "m"}, {"id": "n", "label": "n", "einheit": "Reihen"}],
         "werte": [{"id": "uout", "expr": "beta*VEdMN/(0.15/0.18*vRc*d)", "d": 2}, {"id": "rout", "expr": "(uout - 4*c)/(2*Math.PI)", "d": 3},
                   {"id": "n0", "expr": "(rout - 2*d)/(0.75*d) + 1", "d": 2}, {"id": "n", "expr": f"Math.min({NMAX}, Math.max(2, Math.ceil(n0 - 1e-9)))", "d": 0}]},
        {"abschnitt": C3, "seite": 25, "titel": "Bügel je Reihe", "skript": f"{ST}, Folie 25–29",
         "frage": "Bestimme die Bügelfläche je Reihe ($s_0 = 0{,}5d$) und die Anzahl der Schenkel Ø12 ($\\le 0{,}05d$).",
         "formel": [r"A_{sw,1} = 2{,}5\,A_{sw}, \quad A_{sw,2} = 1{,}4\,A_{sw}, \quad A_{sw,i} = A_{sw}, \qquad n_{Schenkel} = \lceil A_{sw,i}/1{,}13 \rceil \ \text{(gerade)}"],
         "einsetzen": [*TZ3, r"\text{Reihe 1: } #nS1:0# \text{ Schenkel Ø12}, \quad \text{Reihe 2: } #nS2:0#, \quad \text{ab Reihe 3: } #nS3:0#"],
         "notiz": "Reihe 1: Das Skript wählt 12 Schenkel (13,6 cm²) für 13,5 cm²; mit ungerundetem A_sw = 5,44 cm² sind es 13,6 cm² – knapp, daher hier 14. Für die Reihen 3 und 4 wählt das Skript nur 2 Bügel Ø12 (4 Schenkel = 4,5 cm²) gewählt, erforderlich sind aber 5,4 cm² – mit 6 Schenkeln (6,8 cm²) ist es erfüllt. Die Mindestbewehrung (2,0 bis 5,4 cm²) ist nicht maßgebend.",
         "pruefen": [{"id": "A1", "label": "A_{sw,1}", "einheit": "cm²"}],
         "werte": [*TW3, {"id": "nS1", "expr": "2*Math.ceil(Math.ceil(A1/1.131 - 1e-9)/2)", "d": 0},
                   {"id": "nS2", "expr": "2*Math.ceil(Math.ceil(A2/1.131 - 1e-9)/2)", "d": 0}, {"id": "nS3", "expr": "2*Math.ceil(Math.ceil(A3/1.131 - 1e-9)/2)", "d": 0}]},
    ],
}


def main():
    d = json.loads(ZIEL.read_text(encoding="utf-8"))
    bb = d["buchbeispiele"]
    bb["beispiele"] = [b for b in bb["beispiele"] if b["id"] not in ("eckstuetze", "duebelleisten", "tiefgarage")] + [ECKE, DUEBEL, TIEFGARAGE]
    ZIEL.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Buchbeispiele Durchstanzen mit Bewehrung:", ", ".join(f"{b['titel']} ({len(b['schritte'])} Schritte)" for b in (ECKE, DUEBEL, TIEFGARAGE)))


if __name__ == "__main__":
    main()

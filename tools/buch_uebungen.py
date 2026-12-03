"""Übungsaufgaben aus Massivbau III / Betonbau IV als Rechenbeispiele mit Rechenweg (an die Buchbeispiele angehängt).

1. Thema 3: Übung 5 Durchstanzen – Innenstütze B/2 mit Bügeln (DIN EN 1992-1-1 mit NA), Lösungsergebnisse der Übung
2. Thema 2: Hörsaalübung Flachdecken, Beispiel 2 – Gurtstreifenverfahren, Biegebemessung, Stützenkräfte, Mindestmomente
   und Durchstanzen an der Mittelstütze 3/B, alles nach DIN EN 1992-1-1 wie im Skript (die Lösung rechnet das Durchstanzen noch nach DIN 1045-1)

Zahlen und Rechenweg wie in den Lösungen, Texte in eigenen Worten; Abweichungen stehen als Hinweis im Schritt.
Läuft nach buch_flachdecke.py und buch_durchstanzen2.py (hängt an die vorhandenen Beispiele an).
"""
import json
from pathlib import Path

CONTENT = Path(__file__).resolve().parent.parent / "content"
MN2 = r"\,\mathrm{MN/m^2}"
kN2 = r"\,\mathrm{kN/m^2}"
KNMM = r"\,\mathrm{kNm/m}"
WORTLAUT = {"quelle": "Lösung", "wert": "Lösungswert", "werte": "Lösungswerte", "hinweis": "Hinweis zur Lösung", "seite": "Seite"}

# =====================================================================================================================
# 1  Übung 5: Durchstanzen Innenstütze B/2
# =====================================================================================================================
SD = "Skript Durchstanzen"
D1, D2, D3 = "a) Kritischer Rundschnitt", "b)–c) Maximalwiderstand und äußerer Rundschnitt", "d)–f) Durchstanzbügel"

HUE5 = {
    "id": "uebung5", "titel": "Übung 5: Innenstütze B/2 mit Bügeln", "system": "stanz_innen",
    "untertitel": "Durchstanzen einer Flachdecke im Raster 4 × 6 m: u₁, v_Rd,c, v_Rd,max, u_out, Bügelreihen",
    "quelle": "Übung Massivbau III", "auflage": "Übung 5 mit Lösungsergebnissen", "abschnitt": "Übung 5", "kap": "Ü5",
    "wortlaut": WORTLAUT,
    "abb2": "Erforderliche Bügelfläche je Reihe",
    "aufgabe": ("Flachdecke eines ausgesteiften Bürogebäudes, $h = 22\\,\\mathrm{cm}$, C30/37, quadratisches Stützenraster $4 \\times 6{,}0\\,\\mathrm{m}$ in beiden Richtungen, "
                "Platte biegefest mit den Stützen verbunden. Lasten: Eigenlast $5{,}5$, Belag $1{,}0$, Nutzlast $2{,}0$ und Trennwandzuschlag $1{,}2\\,\\mathrm{kN/m^2}$. "
                "Für die Innenstütze B/2 (40/40 cm) sind der Durchstanznachweis zu führen und die Durchstanzbügel nach DIN EN 1992-1-1 mit NA zu bemessen."),
    "fest": [["Beton", "C30/37"], ["Stütze", "Innenstütze B/2, 40/40 cm"], ["Bewehrung", "B500, Bügel Ø8"], ["β", "1,10 (Innenstütze)"]],
    "eingaben": [
        {"id": "beton", "label": "Betonfestigkeitsklasse", "typ": "auswahl", "wert": "C30/37", "werte": ["C25/30", "C30/37", "C35/45", "C40/50"]},
        {"id": "h", "label": "Deckendicke $h$", "einheit": "m", "wert": 0.22, "step": 0.01, "d": 2},
        {"id": "c", "label": "Stützenbreite $c$", "einheit": "m", "wert": 0.40, "step": 0.01, "d": 2},
        {"id": "l", "label": "Stützweite $l$", "einheit": "m", "wert": 6.0, "step": 0.05, "d": 2},
        {"id": "gk1", "label": "Eigenlast $g_{k,1}$", "einheit": "kN/m²", "wert": 5.5, "step": 0.05, "d": 2},
        {"id": "gk2", "label": "Belag $g_{k,2}$", "einheit": "kN/m²", "wert": 1.0, "step": 0.05, "d": 2},
        {"id": "qk1", "label": "Nutzlast $q_{k,1}$", "einheit": "kN/m²", "wert": 2.0, "step": 0.05, "d": 2},
        {"id": "qk2", "label": "Trennwandzuschlag $q_{k,2}$", "einheit": "kN/m²", "wert": 1.2, "step": 0.05, "d": 2},
        {"id": "rhoP", "label": "Längsbewehrungsgrad $\\rho_l$", "einheit": "%", "wert": 1.52, "step": 0.01, "d": 2},
    ],
    "konstanten": {},
    "ergebnisse": [
        {"titel": "Einwirkung", "wert": "vEd", "d": 3, "einheit": "MN/m²", "sub": "$V_{Ed} = #VEd:1#\\,\\mathrm{kN}$, $u_1 = #u1:2#\\,\\mathrm{m}$"},
        {"titel": "Widerstand ohne Bügel", "wert": "vRc", "d": 3, "einheit": "MN/m²", "sub": "$v_{Rd,max} = #vmax:2#\\,\\mathrm{MN/m^2}$"},
        {"titel": "Grundwert der Bügel", "wert": "Asw", "d": 2, "einheit": "cm²", "sub": "Reihe 1: $#A1:2#\\,\\mathrm{cm^2}$"},
        {"titel": "Äußerer Rundschnitt", "wert": "rout", "d": 2, "einheit": "m", "sub": "$u_{out} = #uout:2#\\,\\mathrm{m}$"},
    ],
    "schritte": [
        {"abschnitt": D1, "seite": 13, "titel": "Bemessungslast", "skript": f"{SD} Teil 2",
         "frage": "Bestimme die Bemessungsflächenlast $q_{Ed}$ aus ständigen und veränderlichen Lasten.",
         "formel": [r"q_{Ed} = 1{,}35\,(g_{k,1} + g_{k,2}) + 1{,}5\,(q_{k,1} + q_{k,2})"],
         "einsetzen": [rf"q_{{Ed}} = 1{{,}}35 \cdot (#gk1:2# + #gk2:2#) + 1{{,}}5 \cdot (#qk1:2# + #qk2:2#) = #qEd:3#{kN2}"],
         "pruefen": [{"id": "qEd", "label": "q_{Ed}", "einheit": "kN/m²"}],
         "werte": [{"id": "fck", "expr": "FCK(beton)", "d": 0}, {"id": "qEd", "expr": "1.35*(gk1 + gk2) + 1.5*(qk1 + qk2)", "d": 3}]},
        {"abschnitt": D1, "seite": 13, "titel": "Auflagerkraft der Innenstütze B/2", "skript": f"{SD} Teil 2",
         "frage": "Bestimme die Stützenkraft von B/2 mit den Durchlauffaktoren des Vierfeldträgers.",
         "text": "B und 2 sind jeweils die erste Innenstütze eines Vierfeldträgers mit gleichen Stützweiten: Auflagerfaktor $1{,}143$ in beiden Richtungen.",
         "formel": [r"V_{Ed} = 1{,}143 \cdot 1{,}143 \cdot q_{Ed}\,l^2"],
         "einsetzen": [r"V_{Ed} = 1{,}143 \cdot 1{,}143 \cdot #qEd:3# \cdot #l:2#^2 = #VEd:1#\,\mathrm{kN}"],
         "pruefen": [{"id": "VEd", "label": "V_{Ed}", "einheit": "kN"}],
         "werte": [{"id": "VEd", "expr": "1.143*1.143*qEd*l*l", "d": 1}, {"id": "VEdMN", "expr": "VEd/1000", "d": 4}, {"id": "beta", "expr": "1.1", "d": 2}]},
        {"abschnitt": D1, "seite": 13, "titel": "Kritischer Rundschnitt und Einwirkung", "skript": f"{SD} Teil 1–2",
         "frage": "Bestimme $u_0$, $u_1$ (im Abstand $2d$) und $v_{Ed}$ mit $\\beta = 1{,}10$.",
         "text": "Wie in der Lösung wird mit der mittleren Nutzhöhe $d \\approx h - 5\\,\\mathrm{cm}$ gerechnet.",
         "formel": [r"u_0 = 4c, \qquad u_1 = 4c + 2\pi \cdot 2d, \qquad v_{Ed} = \dfrac{\beta\,V_{Ed}}{u_1\,d}"],
         "einsetzen": [r"d = #h:2# - 0{,}05 = #d:3#\,\mathrm{m}, \qquad u_0 = 4 \cdot #c:2# = #u0:2#\,\mathrm{m}",
                       r"u_1 = 4 \cdot #c:2# + 4\pi \cdot #d:3# = #u1:2#\,\mathrm{m}",
                       r"v_{Ed} = \dfrac{1{,}1 \cdot #VEdMN:4#}{#u1:3# \cdot #d:3#} = #vEd:3#" + MN2],
         "pruefen": [{"id": "u1", "label": "u_1", "einheit": "m"}, {"id": "vEd", "label": "v_{Ed}", "einheit": "MN/m²"}],
         "werte": [{"id": "d", "expr": "h - 0.05", "d": 3}, {"id": "dcm", "expr": "d*100", "d": 1}, {"id": "dmm", "expr": "d*1000", "d": 0},
                   {"id": "u0", "expr": "4*c", "d": 2}, {"id": "u1", "expr": "4*c + 4*Math.PI*d", "d": 3},
                   {"id": "vEd", "expr": "beta*VEdMN/(u1*d)", "d": 3}, {"id": "u0d", "expr": "u0/d", "d": 2},
                   {"id": "CRd", "expr": "u0d >= 4 ? 0.12 : 0.12*(0.1*u0d + 0.6)", "d": 3}]},
        {"abschnitt": D1, "seite": 13, "titel": "Durchstanzwiderstand ohne Bügel", "skript": f"{SD} Teil 3",
         "frage": "Berechne $k$, $v_{min}$ und $v_{Rd,c}$ und entscheide, ob Durchstanzbewehrung nötig ist.",
         "text": "$u_0/d \\ge 4$, also $C_{Rd,c} = 0{,}18/\\gamma_c = 0{,}12$.",
         "formel": [r"k = 1 + \sqrt{200/d} \le 2{,}0, \qquad v_{Rd,c} = C_{Rd,c}\,k\,(100\,\rho_l\,f_{ck})^{1/3} \ge v_{min} = 0{,}035\,k^{3/2}\,f_{ck}^{1/2}"],
         "einsetzen": [r"k = 1 + \sqrt{\dfrac{200}{#dmm:0#}} = #k0:3# \;\Rightarrow\; k = #k:2#",
                       r"v_{min} = 0{,}035 \cdot #k:2#^{3/2} \cdot #fck:0#^{1/2} = #vmin:3#" + MN2,
                       r"v_{Rd,c} = #CRd:2# \cdot #k:2# \cdot (100 \cdot #rho:4# \cdot #fck:0#)^{1/3} = #vRc:3#" + MN2,
                       {"wenn": "vEd > vRc", "t": r"v_{Ed} = #vEd:3# > v_{Rd,c} \;\Rightarrow\; \text{Durchstanzbewehrung erforderlich}"},
                       {"wenn": "vEd <= vRc", "t": r"v_{Ed} = #vEd:3# \le v_{Rd,c} \quad\checkmark\ \text{keine Durchstanzbewehrung nötig}"}],
         "notiz": "Die Anlage mit der Biegebewehrung enthält im Aufgabenblatt keine Zahlen. Aus v_Rd,c = 0,857 MN/m² der Lösung folgt ρ_l ≈ 1,52 % – dieser Wert ist hier voreingestellt.",
         "pruefen": [{"id": "vRc", "label": "v_{Rd,c}", "einheit": "MN/m²"}, {"id": "vmin", "label": "v_{min}", "einheit": "MN/m²"}],
         "werte": [{"id": "k0", "expr": "1 + Math.sqrt(200/dmm)", "d": 3}, {"id": "k", "expr": "Math.min(2, k0)", "d": 2}, {"id": "rho", "expr": "Math.min(rhoP/100, 0.02)", "d": 4},
                   {"id": "vmin", "expr": "0.035*Math.pow(k, 1.5)*Math.sqrt(fck)", "d": 3},
                   {"id": "vRc", "expr": "Math.max(CRd*k*Math.cbrt(100*rho*fck), 0.035*Math.pow(k, 1.5)*Math.sqrt(fck))", "d": 3}]},
        {"abschnitt": D2, "seite": 13, "titel": "Maximaler Durchstanzwiderstand", "skript": f"{SD} Teil 5",
         "frage": "Prüfe $v_{Ed} \\le v_{Rd,max}$.",
         "formel": [r"v_{Rd,max} = 1{,}4\,v_{Rd,c}"],
         "einsetzen": [r"v_{Rd,max} = 1{,}4 \cdot #vRc:3# = #vmax:3#" + MN2,
                       {"wenn": "vEd <= vmax", "t": r"v_{Ed} = #vEd:3# \le #vmax:3# \quad\checkmark"},
                       {"wenn": "vEd > vmax", "t": r"v_{Ed} = #vEd:3# > #vmax:3# \;\Rightarrow\; \text{Bügel reichen nicht}"}],
         "pruefen": [{"id": "vmax", "label": "v_{Rd,max}", "einheit": "MN/m²"}],
         "werte": [{"id": "vmax", "expr": "1.4*vRc", "d": 3}]},
        {"abschnitt": D2, "seite": 13, "titel": "Äußerer Rundschnitt", "skript": f"{SD} Teil 5",
         "frage": "Bestimme $u_{out}$, ab dem keine Durchstanzbewehrung mehr nötig ist, und seinen Abstand $a_{out}$ vom Stützenrand.",
         "formel": [r"u_{out} = \dfrac{\beta\,V_{Ed}}{v_{Rd,c}\,d}, \qquad a_{out} = \dfrac{u_{out} - 4c}{2\pi}"],
         "einsetzen": [r"u_{out} = \dfrac{1{,}1 \cdot #VEdMN:4#}{#vRc:3# \cdot #d:3#} = #uout:2#\,\mathrm{m}",
                       r"a_{out} = \dfrac{#uout:2# - 4 \cdot #c:2#}{2\pi} = #rout:3#\,\mathrm{m}"],
         "notiz": "Die Lösung setzt im äußeren Rundschnitt den vollen Wert v_Rd,c an. Nach NA (und in Skript Teil 5 / Tiefgarage) wird dort mit C_Rd,c = 0,15/γ_c gerechnet; dann wäre u_out = 5,79 m und a_out = 0,67 m.",
         "pruefen": [{"id": "uout", "label": "u_{out}", "einheit": "m"}, {"id": "rout", "label": "a_{out}", "einheit": "m"}],
         "werte": [{"id": "uout", "expr": "beta*VEdMN/(vRc*d)", "d": 2}, {"id": "rout", "expr": "(uout - 4*c)/(2*Math.PI)", "d": 3}]},
        {"abschnitt": D3, "seite": 13, "titel": "Abstände und Mindestbügel", "skript": f"{SD} Teil 5",
         "frage": "Lege den radialen Abstand $s_r$, den tangentialen Abstand $s_t$ und die Mindestfläche eines Bügelschenkels fest.",
         "formel": [r"s_r \le 0{,}75\,d, \qquad s_t \le 1{,}5\,d \ \text{(innerhalb } u_1), \qquad A_{sw,min} = \dfrac{0{,}08\,\sqrt{f_{ck}}}{f_{yk}}\,\dfrac{s_r\,s_t}{1{,}5}"],
         "einsetzen": [r"s_r = 0{,}75 \cdot #dcm:1# = #srcm:2#\,\mathrm{cm}, \qquad s_t = 1{,}5 \cdot #dcm:1# = #stcm:2#\,\mathrm{cm}",
                       r"A_{sw,min} = \dfrac{0{,}08 \cdot \sqrt{#fck:0#}}{500} \cdot \dfrac{#srcm:2# \cdot #stcm:2#}{1{,}5} = #Amin:2#\,\mathrm{cm^2} \le 0{,}50\,\mathrm{cm^2}\ (\text{Ø}8)\ \checkmark"],
         "pruefen": [{"id": "srcm", "label": "s_r", "einheit": "cm"}, {"id": "Amin", "label": "A_{sw,min}", "einheit": "cm²"}],
         "werte": [{"id": "srcm", "expr": "0.75*dcm", "d": 2}, {"id": "stcm", "expr": "1.5*dcm", "d": 2}, {"id": "sr", "expr": "srcm/100", "d": 4},
                   {"id": "s0", "expr": "0.5*d", "d": 4}, {"id": "Amin", "expr": "0.08*Math.sqrt(fck)/500*srcm*stcm/1.5", "d": 2}]},
        {"abschnitt": D3, "seite": 13, "titel": "Grundbewehrung im kritischen Rundschnitt", "skript": f"{SD} Teil 5",
         "frage": "Berechne $f_{ywd,ef}$ und die erforderliche Bügelfläche $A_{sw}$ je Reihe aus $v_{Rd,cs} = v_{Ed}$.",
         "formel": [r"f_{ywd,ef} = 250 + 0{,}25\,d \le f_{ywd}, \qquad A_{sw} = \dfrac{(v_{Ed} - 0{,}75\,v_{Rd,c})\,u_1\,d}{1{,}5\,\dfrac{d}{s_r}\,f_{ywd,ef}}"],
         "einsetzen": [r"f_{ywd,ef} = 250 + 0{,}25 \cdot #dmm:0# = #fy:1#\,\mathrm{N/mm^2}",
                       r"A_{sw} = \dfrac{(#vEd:3# - 0{,}75 \cdot #vRc:3#) \cdot #u1:3# \cdot #d:3#}{1{,}5 \cdot \frac{1}{0{,}75} \cdot #fy:1#} = #Asw:2#\,\mathrm{cm^2}"],
         "pruefen": [{"id": "Asw", "label": "A_{sw}", "einheit": "cm²"}],
         "werte": [{"id": "fy", "expr": "Math.min(435, 250 + 0.25*dmm)", "d": 1},
                   {"id": "Asw", "expr": "Math.max(0, vEd - 0.75*vRc)*u1*d/(1.5/0.75*fy)*1e4", "d": 2}]},
        {"abschnitt": D3, "seite": 13, "titel": "Bügelreihen", "skript": f"{SD} Teil 5",
         "frage": "Bestimme die Bügelfläche der Reihen ($s_0 = 0{,}5d$, dann $s_r = 0{,}75d$) und die Zahl der Schenkel Ø8.",
         "text": "Reihe 1 mit $2{,}5\\,A_{sw}$, Reihe 2 mit $1{,}4\\,A_{sw}$, weitere Reihen mit $A_{sw}$. Schenkel: Fläche und $s_t$ je Reihe.",
         "formel": [r"A_{sw,1} = 2{,}5\,A_{sw}, \quad A_{sw,2} = 1{,}4\,A_{sw}, \qquad n_i = \max\!\left(\dfrac{A_{sw,i}}{0{,}503},\ \dfrac{u_i}{s_t}\right), \quad u_i = 4c + 2\pi\,r_i"],
         "einsetzen": [r"\text{Reihe 1: } r = 0{,}5d = #r1:3#\,\mathrm{m},\ A_{sw,1} = 2{,}5 \cdot #Asw:2# = #A1:2#\,\mathrm{cm^2},\ u = #uR1:2#\,\mathrm{m} \;\Rightarrow\; #nS1:0# \text{ Schenkel Ø8}",
                       r"\text{Reihe 2: } r = 1{,}25d = #r2:3#\,\mathrm{m},\ A_{sw,2} = 1{,}4 \cdot #Asw:2# = #A2:2#\,\mathrm{cm^2},\ u = #uR2:2#\,\mathrm{m} \;\Rightarrow\; #nS2:0# \text{ Schenkel Ø8}",
                       r"\text{Reihe 3: } r = 2d = #r3:3#\,\mathrm{m} \;(= u_1),\quad a_{out} - 1{,}5d = #rgr:3#\,\mathrm{m}",
                       {"wenn": "r3 > rgr", "t": r"\text{Lösung: Reihe 3 liegt außerhalb } a_{out} - 1{,}5d \;\Rightarrow\; \text{keine weitere Reihe}"},
                       {"wenn": "r3 <= rgr", "t": r"\text{Reihe 3 liegt innerhalb } a_{out} - 1{,}5d \;\Rightarrow\; A_{sw,3} = #Asw:2#\,\mathrm{cm^2}"},
                       r"\text{Abstand Reihe 2} \rightarrow u_{out}: \ #rout:3# - #r2:3# = #luecke:3#\,\mathrm{m}\ \text{ zum Vergleich } 1{,}5d = #d15:3#\,\mathrm{m}"],
         "notiz": "Die Lösung wählt 12 Bügel Ø8 zweischnittig (24 Schenkel = 12,1 cm²) für Reihe 1 und 10 Bügel (20 Schenkel) für Reihe 2. Nach Skript Teil 5 darf die äußerste Reihe höchstens 1,5d vor u_out liegen; hier sind es nach Reihe 2 noch 0,30 m > 0,255 m – streng genommen wäre also eine 3. Reihe mit A_sw nötig. Die Skizze zeigt die Reihen wie in der Lösung.",
         "pruefen": [{"id": "A1", "label": "A_{sw,1}", "einheit": "cm²"}, {"id": "A2", "label": "A_{sw,2}", "einheit": "cm²"}],
         "werte": [{"id": "r1", "expr": "s0", "d": 3}, {"id": "r2", "expr": "s0 + sr", "d": 4}, {"id": "r3", "expr": "s0 + 2*sr", "d": 3},
                   {"id": "A1", "expr": "2.5*Asw", "d": 2}, {"id": "A2", "expr": "1.4*Asw", "d": 2},
                   {"id": "uR1", "expr": "4*c + 2*Math.PI*r1", "d": 2}, {"id": "uR2", "expr": "4*c + 2*Math.PI*r2", "d": 2},
                   {"id": "nS1", "expr": "Math.max(Math.ceil(A1/0.503 - 1e-9), Math.ceil(uR1/(stcm/100) - 1e-9))", "d": 0},
                   {"id": "nS2", "expr": "Math.max(Math.ceil(A2/0.503 - 1e-9), Math.ceil(uR2/(stcm/100) - 1e-9))", "d": 0},
                   {"id": "rgr", "expr": "rout - 1.5*d", "d": 3}, {"id": "d15", "expr": "1.5*d", "d": 3}, {"id": "luecke", "expr": "rout - r2", "d": 3},
                   {"id": "n", "expr": "Math.max(2, Math.min(8, Math.floor((rgr - s0)/sr + 1e-9) + 1))", "d": 0}]},
    ],
}

# =====================================================================================================================
# 2  Hörsaalübung Flachdecken, Beispiel 2
# =====================================================================================================================
SF = "Skript Flachdecken Teil 2"
F1, F2, F3, F4, F5, F6, F7 = ("1–2 System und Lasten", "3.1 Ersatzrahmen in x-Richtung", "3.1 Ersatzträger in y-Richtung", "3.1 Streifenmomente",
                              "3.2 Bemessungsmomente", "4.1 Biegebemessung y-Richtung", "3.2/4.4 Stützenkräfte und Mindestmomente")
F8 = "4.2 Durchstanzen Mittelstütze 3/B (DIN EN 1992-1-1)"
LX = "[lx, lx, lx, lx]"
LY = "[ly1, ly, ly]"
# Positionen: (Name, Art, Index) – Art "s" Stützmoment, "f" Feldmoment, "A" Randeinspannung Achse A
POS_X = [("A", "A", 0), ("I", "f", 0), ("B", "s", 1), ("II", "f", 1), ("C", "s", 2)]
POS_Y = [("I", "f", 0), ("2", "s", 1), ("II", "f", 1), ("3", "s", 2), ("III", "f", 2)]
K_X = {"G": {"A": 2.85, "f": 1.25, "s": 2.10}, "N": {"A": 2.15, "f": 1.25, "s": 1.40}, "F": {"A": 0.0, "f": 0.84, "s": 0.50}}
K_Y = {"G": {"I": 1.15, "2": 2.10, "II": 1.25, "3": 2.10, "III": 1.15}, "N": {"I": 1.15, "2": 1.40, "II": 1.25, "3": 1.40, "III": 1.15},
       "F": {"I": 0.90, "2": 0.50, "II": 0.84, "3": 0.50, "III": 0.90}}
STREIF = {"G": "innerer Gurtstreifen", "N": "äußerer Gurtstreifen", "F": "Feldstreifen"}


def kz(v):
    return f"{v:.2f}".replace(".", "{,}")


def tabelle(kopf, zeilen):
    """zeilen: [(Beschriftung, [Platzhalter …])] → array"""
    n = len(kopf)
    return (r"\begin{array}{l|" + "r" * n + r"}" + " & " + " & ".join(r"\text{" + k + "}" for k in kopf) + r"\\ \hline "
            + r" \\ ".join((z[1:] if z.startswith("§") else r"\text{" + z + "}") + " & " + " & ".join(w) for z, w in zeilen) + r"\end{array}")


def rahmen_werte():
    """Rahmenmomente je Meter (g und q) in x- und y-Richtung"""
    w = []
    for name, art, i in POS_X:
        if art == "A":
            continue
        key = "f" if art == "f" else "s"
        w += [{"id": f"fx{name}g", "expr": f"Math.round(dlt({LX}).g.{key}[{i}]/(lx*lx)*1000)/1000", "d": 3},
              {"id": f"fx{name}q", "expr": f"Math.round(dlt({LX}).q.{key}[{i}]/(lx*lx)*1000)/1000", "d": 3},
              {"id": f"x{name}g", "expr": f"fx{name}g*gk*lx*lx", "d": 1}, {"id": f"x{name}q", "expr": f"fx{name}q*qk*lx*lx", "d": 1}]
    for name, art, i in POS_Y:
        w += [{"id": f"y{name}g", "expr": f"gk*dlt({LY}).g.{art}[{i}]", "d": 1}, {"id": f"y{name}q", "expr": f"qk*dlt({LY}).q.{art}[{i}]", "d": 1},
              {"id": f"fy{name}g", "expr": f"dlt({LY}).g.{art}[{i}]/(ly*ly)", "d": 4}, {"id": f"fy{name}q", "expr": f"dlt({LY}).q.{art}[{i}]/(ly*ly)", "d": 4}]
    return w


def streifen_schritt(r):
    pos = POS_X if r == "x" else POS_Y
    werte, zeilen = [], []
    for z in "GNF":
        kz_, mg, mq = [], [], []
        for name, art, _ in pos:
            k = K_X[z][art] if r == "x" else K_Y[z][name]
            basis = ("mgA" if art == "A" else f"x{name}g", "mqA" if art == "A" else f"x{name}q") if r == "x" else (f"y{name}g", f"y{name}q")
            werte += [{"id": f"{r}{z}{name}g", "expr": f"({k}*{basis[0]}) || 0", "d": 1}, {"id": f"{r}{z}{name}q", "expr": f"({k}*{basis[1]}) || 0", "d": 1}]
            kz_.append(kz(k)); mg.append(f"#{r}{z}{name}g:1#"); mq.append(f"#{r}{z}{name}q:1#")
        zeilen += [(f"{STREIF[z]}: k", kz_), (r"§m_g\ [\mathrm{kNm/m}]", mg), (r"§m_q\ [\mathrm{kNm/m}]", mq)]
    kopf = [("Stütze " if art in "As" else "Feld ") + name for name, art, _ in pos]
    return werte, tabelle(kopf, zeilen)


def uls_schritt(r):
    pos = POS_X if r == "x" else POS_Y
    werte, zeilen = [], []
    for z in "GNF":
        w = []
        for name, art, _ in pos:
            werte.append({"id": f"{r}{z}{name}e", "expr": f"1.35*{r}{z}{name}g + 1.5*{r}{z}{name}q", "d": 1})
            w.append(f"#{r}{z}{name}e:1#")
        zeilen.append((STREIF[z], w))
    kopf = [("Stütze " if art in "As" else "Feld ") + name for name, art, _ in pos]
    return werte, tabelle(kopf, zeilen)


def bemessung_y():
    werte, zeilen = [], []
    for z in "GNF":
        mu, om, a_ = [], [], []
        for name, _, _ in POS_Y:
            e = f"yG{name}e".replace("G", z, 1)
            p = f"b{z}{name}"
            werte += [{"id": p + "u", "expr": f"Math.abs({e})/1000/(fcd*dy*dy)", "d": 3}, {"id": p + "w", "expr": f"tafelZeile({p}u).w", "d": 3},
                      {"id": p + "a", "expr": f"{p}w*100*dy*100*fcd/435", "d": 1}]
            mu.append(f"#{p}u:3#"); om.append(f"#{p}w:3#"); a_.append(f"#{p}a:1#")
        zeilen += [("§" + r"\text{" + STREIF[z] + r":}\ \mu_{Eds}", mu), (r"§\omega", om), (r"§\text{erf } a_s\ [\mathrm{cm^2/m}]", a_)]
    kopf = [("Stütze " if art == "s" else "Feld ") + name for name, art, _ in POS_Y]
    return werte, tabelle(kopf, zeilen)


WX_S, TX_S = streifen_schritt("x")
WY_S, TY_S = streifen_schritt("y")
WX_U, TX_U = uls_schritt("x")
WY_U, TY_U = uls_schritt("y")
WB, TB = bemessung_y()

FD2_SCHRITTE = [
    # ---------------- System und Lasten
    {"abschnitt": F1, "seite": 2, "titel": "Lasten", "skript": f"{SF}",
     "frage": "Bestimme die ständige Last $g_k$ der $#h:2#$-m-Decke (mit Belag, Installation und Trennwänden).",
     "formel": [r"g_k = 25\,\mathrm{kN/m^3} \cdot h + g_{Ausbau}"],
     "einsetzen": [rf"g_k = 25 \cdot #h:2# + #gA:2# = #gk:2#{kN2}, \qquad q_k = #qk:2#{kN2}"],
     "pruefen": [{"id": "gk", "label": "g_k", "einheit": "kN/m²"}],
     "werte": [{"id": "fck", "expr": "FCK(beton)", "d": 0}, {"id": "gk", "expr": "25*h + gA", "d": 2}]},
    {"abschnitt": F1, "seite": 8, "titel": "Statische Nutzhöhen und Baustoffe", "skript": f"{SF}",
     "frage": "Bestimme $d_x$ und $d_y$ ($c_{nom} = 30\\,\\mathrm{mm}$, Ø10) sowie $f_{cd}$ und $f_{yd}$.",
     "formel": [r"d_x = h - c_{nom} - \dfrac{\phi}{2}, \qquad d_y = d_x - \phi, \qquad f_{cd} = 0{,}85\,\dfrac{f_{ck}}{\gamma_c}, \qquad f_{yd} = \dfrac{500}{1{,}15}"],
     "einsetzen": [r"d_x = #hcm:1# - 3{,}0 - 0{,}5 = #dxcm:1#\,\mathrm{cm}, \qquad d_y = #dxcm:1# - 1{,}0 = #dycm:1#\,\mathrm{cm}",
                   r"f_{cd} = 0{,}85 \cdot \dfrac{#fck:0#}{1{,}5} = #fcd:1#\,\mathrm{N/mm^2}, \qquad f_{yd} = 435\,\mathrm{N/mm^2}"],
     "pruefen": [{"id": "dxcm", "label": "d_x", "einheit": "cm"}, {"id": "dycm", "label": "d_y", "einheit": "cm"}],
     "werte": [{"id": "hcm", "expr": "h*100", "d": 1}, {"id": "dxcm", "expr": "hcm - 3.5", "d": 1}, {"id": "dycm", "expr": "dxcm - 1", "d": 1},
               {"id": "dx", "expr": "dxcm/100", "d": 3}, {"id": "dy", "expr": "dycm/100", "d": 3},
               {"id": "fcd", "expr": "Math.round(0.85*fck/1.5*10)/10", "d": 1}]},

    # ---------------- x-Richtung
    {"abschnitt": F2, "seite": 3, "titel": "Randeinspannung Achse A: Volleinspannmoment", "skript": f"{SF}, Randmoment",
     "frage": "Bestimme $\\lambda$, die mitwirkende Breite $b_m$, $\\psi$ und die Volleinspannmomente für $g$ und $q$ (Querspannweite $\\min l_2 = #ly:2#\\,\\mathrm{m}$).",
     "formel": [r"\lambda = 0{,}2 + 4\,\dfrac{d_s}{\min l_2} \ (0{,}4 \ldots 1{,}0), \quad b_m = \lambda \min l_2, \quad \psi = 0{,}5 + 3\,\dfrac{d_s}{\min l_2}",
                r"M^{(0)} = -\psi \cdot g \cdot l_2 \cdot \dfrac{l_1^2}{12}"],
     "einsetzen": [r"\lambda = 0{,}2 + 4 \cdot \dfrac{#dsA:2#}{#ly:2#} = #lamA:3#, \qquad b_m = #lamA:3# \cdot #ly:2# = #bmA:2#\,\mathrm{m}, \qquad \psi = #psiA:3#",
                   r"M^{(0)}_g = -#psiA:3# \cdot #gk:2# \cdot #ly:2# \cdot \dfrac{#lx:2#^2}{12} = #M0g:1#\,\mathrm{kNm}, \qquad M^{(0)}_q = #M0q:1#\,\mathrm{kNm}"],
     "pruefen": [{"id": "psiA", "label": "\\psi", "einheit": ""}, {"id": "M0g", "label": "M^{(0)}_g", "einheit": "kNm"}],
     "werte": [{"id": "lamA", "expr": "Math.min(1, Math.max(0.4, 0.2 + 4*dsA/ly))", "d": 3}, {"id": "bmA", "expr": "lamA*ly", "d": 2},
               {"id": "psiA", "expr": "0.5 + 3*dsA/ly", "d": 3}, {"id": "M0g", "expr": "-psiA*gk*ly*lx*lx/12", "d": 1}, {"id": "M0q", "expr": "-psiA*qk*ly*lx*lx/12", "d": 1}]},
    {"abschnitt": F2, "seite": 3, "titel": "Randeinspannung Achse A: Einspannmoment", "skript": f"{SF}, Randmoment",
     "frage": "Berechne $I_{col}$, $I_B$, $c_o = c_u$, die Einspannmomente und die Momente je Meter an Stütze A.",
     "formel": [r"c_o = c_u = \dfrac{l_B\,I_{col}}{I_B\,l_{col}}, \qquad M_A = M^{(0)}\,\dfrac{c_o + c_u}{1 + c_o + c_u}, \qquad m_A = \dfrac{M_A}{l_2}"],
     "einsetzen": [r"I_{col} = \dfrac{#dsA:2#^4}{12} = #IcA:5#\,\mathrm{m^4}, \qquad I_B = \dfrac{#bmA:2# \cdot #h:2#^3}{12} = #IbA:5#\,\mathrm{m^4}",
                   r"c_o = c_u = \dfrac{#lx:2# \cdot #IcA:5#}{#IbA:5# \cdot #hs:2#} = #cA:2#",
                   r"M_{A,g} = #M0g:1# \cdot \dfrac{2 \cdot #cA:2#}{1 + 2 \cdot #cA:2#} = #MAg:0#\,\mathrm{kNm}, \qquad M_{A,q} = #MAq:0#\,\mathrm{kNm}",
                   r"m_{g} = \dfrac{#MAg:0#}{#ly:2#} = #mgA:1#" + KNMM + r", \qquad m_{q} = #mqA:1#" + KNMM],
     "notiz": "Die Lösung rundet λ auf 0,41 (b_m = 3,08 m) und c auf 0,81; die Momente bleiben gleich.",
     "pruefen": [{"id": "cA", "label": "c_o", "einheit": ""}, {"id": "mgA", "label": "m_g", "einheit": "kNm/m"}],
     "werte": [{"id": "IcA", "expr": "Math.pow(dsA, 4)/12", "d": 5}, {"id": "IbA", "expr": "bmA*h*h*h/12", "d": 5}, {"id": "cA", "expr": "lx*IcA/(IbA*hs)", "d": 3},
               {"id": "MAg", "expr": "M0g*2*cA/(1 + 2*cA)", "d": 1}, {"id": "MAq", "expr": "M0q*2*cA/(1 + 2*cA)", "d": 1},
               {"id": "mgA", "expr": "MAg/ly", "d": 1}, {"id": "mqA", "expr": "MAq/ly", "d": 1}]},
    {"abschnitt": F2, "seite": 4, "titel": "Randeinspannung Achse E (Wand)", "skript": f"{SF}, Randmoment",
     "frage": "Bestimme das Einspannmoment je Meter in Wandmitte (Wanddicke $t = #tw:2#\\,\\mathrm{m}$, Streifen 1 m).",
     "text": "In Wandmitte wirkt ein 1 m breiter Wandstreifen oben und unten gegen einen 1 m breiten Plattenstreifen.",
     "formel": [r"m^{(0)} = -\dfrac{g\,l^2}{12}, \qquad c = \dfrac{l\,I_W}{I_B\,l_W}, \qquad m_E = m^{(0)}\,\dfrac{2c}{1 + 2c}"],
     "einsetzen": [r"m^{(0)}_g = -\dfrac{#gk:2# \cdot #lx:2#^2}{12} = #m0Eg:1#" + KNMM + r", \qquad m^{(0)}_q = #m0Eq:1#" + KNMM,
                   r"I_W = \dfrac{1{,}0 \cdot #tw:2#^3}{12} = #IW:5#, \quad I_B = \dfrac{1{,}0 \cdot #h:2#^3}{12} = #IB1:5#, \quad c = #cE:2#",
                   r"m_{E,g} = #m0Eg:1# \cdot \dfrac{2 \cdot #cE:2#}{1 + 2 \cdot #cE:2#} = #mgE:1#" + KNMM + r", \qquad m_{E,q} = #mqE:1#" + KNMM],
     "notiz": "Am Wandkopf (für die halbe Platte wirksam) ergibt sich mit λ = 0,4, b_m = 1,5 m und ψ = 0,62 ein Einspannmoment von −53 bzw. −17 kNm; im Streifenschritt werden die Achsen A bis C betrachtet.",
     "pruefen": [{"id": "mgE", "label": "m_{E,g}", "einheit": "kNm/m"}],
     "werte": [{"id": "m0Eg", "expr": "-gk*lx*lx/12", "d": 1}, {"id": "m0Eq", "expr": "-qk*lx*lx/12", "d": 1}, {"id": "IW", "expr": "tw*tw*tw/12", "d": 5},
               {"id": "IB1", "expr": "h*h*h/12", "d": 5}, {"id": "cE", "expr": "lx*IW/(IB1*hs)", "d": 2},
               {"id": "mgE", "expr": "m0Eg*2*cE/(1 + 2*cE)", "d": 1}, {"id": "mqE", "expr": "m0Eq*2*cE/(1 + 2*cE)", "d": 1}]},
    {"abschnitt": F2, "seite": 4, "titel": "Momente des Vierfeldträgers", "skript": f"{SF}, Ersatzträger",
     "frage": "Bestimme die Feld- und Stützmomente je Meter des Vierfeldträgers in $x$-Richtung für $g$ und $q$ (ungünstige Laststellung).",
     "text": "Beiwerte des Durchlaufträgers mit gleichen Stützweiten (Tabellenwerk); hier über die Dreimomentengleichung berechnet.",
     "formel": [r"m_g = f_g \cdot g \cdot l_x^2, \qquad m_q = f_q \cdot q \cdot l_x^2"],
     "einsetzen": [tabelle(["Feld I", "Stütze B", "Feld II", "Stütze C"],
                           [("§f_g", ["#fxIg:3#", "#fxBg:3#", "#fxIIg:3#", "#fxCg:3#"]), ("§f_q", ["#fxIq:3#", "#fxBq:3#", "#fxIIq:3#", "#fxCq:3#"]),
                            (r"§m_g\ [\mathrm{kNm/m}]", ["#xIg:1#", "#xBg:1#", "#xIIg:1#", "#xCg:1#"]), (r"§m_q\ [\mathrm{kNm/m}]", ["#xIq:1#", "#xBq:1#", "#xIIq:1#", "#xCq:1#"])])],
     "notiz": "Beiwerte auf drei Stellen gerundet wie im Tabellenwerk. Für das Feld II steht in der Lösung f_q = 0,08 (genau 0,0805), daher dort 13,5 statt 13,7 kNm/m.",
     "pruefen": [{"id": "xBg", "label": "m_{g,B}", "einheit": "kNm/m"}, {"id": "xBq", "label": "m_{q,B}", "einheit": "kNm/m"}],
     "werte": rahmen_werte()},

    # ---------------- y-Richtung
    {"abschnitt": F3, "seite": 5, "titel": "Momente des Dreifeldträgers", "skript": f"{SF}, Ersatzträger",
     "frage": "Bestimme die Momente des Dreifeldträgers in $y$-Richtung ($#ly1:2#$ / $#ly:2#$ / $#ly:2#\\,\\mathrm{m}$, Unterzüge in Achse 1 und 4 gelenkig).",
     "text": "Ungleiche Stützweiten: Beiwerte aus einer Nebenrechnung (Dreimomentengleichung), bezogen auf $l_y^2$.",
     "formel": [r"m_g = f_g \cdot g \cdot l_y^2, \qquad m_q = f_q \cdot q \cdot l_y^2"],
     "einsetzen": [tabelle(["Feld I", "Stütze 2", "Feld II", "Stütze 3", "Feld III"],
                           [("§f_g", ["#fyIg:4#", "#fy2g:4#", "#fyIIg:4#", "#fy3g:4#", "#fyIIIg:4#"]),
                            ("§f_q", ["#fyIq:4#", "#fy2q:4#", "#fyIIq:4#", "#fy3q:4#", "#fyIIIq:4#"]),
                            (r"§m_g\ [\mathrm{kNm/m}]", ["#yIg:1#", "#y2g:1#", "#yIIg:1#", "#y3g:1#", "#yIIIg:1#"]),
                            (r"§m_q\ [\mathrm{kNm/m}]", ["#yIq:1#", "#y2q:1#", "#yIIq:1#", "#y3q:1#", "#yIIIq:1#"])])],
     "notiz": "In der Lösung steht in der Formel für m_q versehentlich 9,5 statt 3,0; gerechnet ist mit q = 3,0 kN/m².",
     "pruefen": [{"id": "y3g", "label": "m_{g,3}", "einheit": "kNm/m"}, {"id": "y3q", "label": "m_{q,3}", "einheit": "kNm/m"}],
     "werte": []},

    # ---------------- Streifen
    {"abschnitt": F4, "seite": 6, "titel": "Gurtstreifenmomente x-Richtung", "skript": f"{SF}, Verteilung auf die Streifen",
     "frage": "Verteile die Rahmenmomente mit den Faktoren $k$ auf inneren und äußeren Gurtstreifen und Feldstreifen.",
     "text": "Anwendbar, weil $0{,}75 \\le l_x/l_y \\le 1{,}33$. Randstütze A: 2,85 / 2,15 / 0; Innenstütze: 2,10 / 1,40 / 0,50; Feld: 1,25 / 1,25 / 0,84.",
     "formel": [r"m_{Streifen} = k \cdot m_{Rahmen}"],
     "einsetzen": [TX_S],
     "pruefen": [{"id": "xGBg", "label": "m_{g,B}", "einheit": "kNm/m"}, {"id": "xGIg", "label": "m_{g,I}", "einheit": "kNm/m"}],
     "werte": WX_S},
    {"abschnitt": F4, "seite": 6, "titel": "Gurtstreifenmomente y-Richtung", "skript": f"{SF}, Verteilung auf die Streifen",
     "frage": "Verteile die Momente in $y$-Richtung auf die Streifen.",
     "text": "An den Unterzügen (Achse 1 und 4) entsteht kein Stützmoment. Wegen der Linienlagerung erhalten Feld I und III im Feldstreifen 0,90 statt 0,84 und im Gurtstreifen 1,15.",
     "formel": [r"m_{Streifen} = k \cdot m_{Rahmen}"],
     "einsetzen": [TY_S],
     "pruefen": [{"id": "yG3g", "label": "m_{g,3}", "einheit": "kNm/m"}],
     "werte": WY_S},

    # ---------------- ULS
    {"abschnitt": F5, "seite": 7, "titel": "Bemessungsmomente x-Richtung", "skript": f"{SF}",
     "frage": "Bilde die Bemessungsmomente im Grenzzustand der Tragfähigkeit.",
     "formel": [r"m_{Ed} = 1{,}35\,m_g + 1{,}5\,m_q"],
     "einsetzen": [r"\text{z. B. Feld I, innerer Gurtstreifen: } m_{Ed} = 1{,}35 \cdot #xGIg:1# + 1{,}5 \cdot #xGIq:1# = #xGIe:1#" + KNMM,
                   TX_U,
                   r"\text{GZG Feld I: } m_{\psi_1} = #xGIg:1# + 0{,}5 \cdot #xGIq:1# = #sls1:1#, \quad m_{\psi_2} = #xGIg:1# + 0{,}3 \cdot #xGIq:1# = #sls2:1#" + KNMM],
     "pruefen": [{"id": "xGBe", "label": "m_{Ed,B}", "einheit": "kNm/m"}],
     "werte": WX_U + [{"id": "sls1", "expr": "xGIg + 0.5*xGIq", "d": 1}, {"id": "sls2", "expr": "xGIg + 0.3*xGIq", "d": 1}]},
    {"abschnitt": F5, "seite": 7, "titel": "Bemessungsmomente y-Richtung", "skript": f"{SF}",
     "frage": "Bilde die Bemessungsmomente in $y$-Richtung.",
     "formel": [r"m_{Ed} = 1{,}35\,m_g + 1{,}5\,m_q"],
     "einsetzen": [TY_U],
     "pruefen": [{"id": "yG3e", "label": "m_{Ed,3}", "einheit": "kNm/m"}],
     "werte": WY_U},

    # ---------------- Bemessung y
    {"abschnitt": F6, "seite": 9, "titel": "Biegebemessung y-Richtung", "skript": f"{SF}; Betonbau 3 (Biegung)",
     "frage": "Bemesse die Streifen in $y$-Richtung ($b = 1\\,\\mathrm{m}$, $d_y = #dycm:1#\\,\\mathrm{cm}$).",
     "formel": [r"\mu_{Eds} = \dfrac{|m_{Ed}|}{b\,d^2\,f_{cd}} \;\rightarrow\; \omega, \qquad a_s = \dfrac{\omega\,b\,d\,f_{cd}}{f_{yd}}"],
     "einsetzen": [r"\text{z. B. Stütze 3, innen: } \mu_{Eds} = \dfrac{#yG3e:1# \cdot 10^{-3}}{1 \cdot #dy:3#^2 \cdot #fcd:1#} = #bG3u:3#, \quad \omega = #bG3w:3#, \quad a_s = #bG3a:1#\,\mathrm{cm^2/m}",
                   TB],
     "notiz": "Bemessung nach Skript mit f_cd = 0,85·f_ck/γ_c und der mb-Tafel (μ_Eds auf die nächste Tafelzeile gerundet). Die Lösung rechnet mit f_ck/γ_c = 26,7 N/mm² und interpoliert ω; sie kommt z. B. über Stütze 3 innen auf 23,7 statt hier 24,6 cm²/m. Gewählt in der Lösung: über Stütze 3 innen Ø20/10 (31,4 cm²/m), über Stütze 2 innen Ø16/10 (20,1 cm²/m).",
     "pruefen": [{"id": "bG3a", "label": "a_{s,3}", "einheit": "cm²/m"}, {"id": "bG2a", "label": "a_{s,2}", "einheit": "cm²/m"}],
     "werte": WB},

    # ---------------- Stützenkräfte und Mindestmomente
    {"abschnitt": F7, "seite": 8, "titel": "Stützenkräfte 3/B und 2/B", "skript": f"{SF}, Querkräfte",
     "frage": "Bestimme die Stützenkräfte der Mittelstützen 3/B und 2/B über die Durchlauffaktoren beider Richtungen.",
     "formel": [r"V_g = g\,f_{gx}\,f_{gy}\,l_x\,l_y, \qquad V_q = q\,f_{qx}\,f_{qy}\,l_x\,l_y, \qquad V_{Ed} = 1{,}35\,V_g + 1{,}5\,V_q"],
     "einsetzen": [r"f_{gx} = #fgxB:3#,\ f_{qx} = #fqxB:3#;\quad \text{Achse 3: } f_{gy} = #fgy3:3#,\ f_{qy} = #fqy3:3#;\quad \text{Achse 2: } f_{gy} = #fgy2:3#,\ f_{qy} = #fqy2:3#",
                   r"\text{3/B: } V_g = #Vg3:0#,\ V_q = #Vq3:0#,\ V_{Ed} = #V3B:0#\,\mathrm{kN}",
                   r"\text{2/B: } V_g = #Vg2:0#,\ V_q = #Vq2:0#,\ V_{Ed} = #V2B:0#\,\mathrm{kN}"],
     "pruefen": [{"id": "V3B", "label": "V_{Ed,3/B}", "einheit": "kN"}, {"id": "V2B", "label": "V_{Ed,2/B}", "einheit": "kN"}],
     "werte": [{"id": "fgxB", "expr": f"dlt({LX}).g.r[1]/lx", "d": 3}, {"id": "fqxB", "expr": f"dlt({LX}).q.r[1]/lx", "d": 3},
               {"id": "fgy3", "expr": f"dlt({LY}).g.r[2]/ly", "d": 3}, {"id": "fqy3", "expr": f"dlt({LY}).q.r[2]/ly", "d": 3},
               {"id": "fgy2", "expr": f"dlt({LY}).g.r[1]/ly", "d": 3}, {"id": "fqy2", "expr": f"dlt({LY}).q.r[1]/ly", "d": 3},
               {"id": "Vg3", "expr": "gk*fgxB*fgy3*lx*ly", "d": 0}, {"id": "Vq3", "expr": "qk*fqxB*fqy3*lx*ly", "d": 0}, {"id": "V3B", "expr": "1.35*Vg3 + 1.5*Vq3", "d": 0},
               {"id": "Vg2", "expr": "gk*fgxB*fgy2*lx*ly", "d": 0}, {"id": "Vq2", "expr": "qk*fqxB*fqy2*lx*ly", "d": 0}, {"id": "V2B", "expr": "1.35*Vg2 + 1.5*Vq2", "d": 0}]},
    {"abschnitt": F7, "seite": 16, "titel": "Mindestmomente an der Mittelstütze 3/B", "skript": f"{SF}, Mindestmomente",
     "frage": "Bestimme das Mindestmoment oben an 3/B und die zugehörige Bewehrung in beiden Richtungen.",
     "formel": [r"m_{Ed} = \eta \cdot V_{Ed}, \quad \eta = -0{,}125 \ \text{(Innenstütze, oben, mitwirkende Breite } 0{,}3\,l)"],
     "einsetzen": [r"m_{Ed} = -0{,}125 \cdot #V3B:0# = -#mm3:1#" + KNMM,
                   r"x: \ \mu_{Eds} = \dfrac{#mm3:1# \cdot 10^{-3}}{#dx:3#^2 \cdot #fcd:1#} = #mmxu:3# \Rightarrow \omega = #mmxw:3#,\ a_s = #mmxa:1#\,\mathrm{cm^2/m}",
                   r"y: \ \mu_{Eds} = \dfrac{#mm3:1# \cdot 10^{-3}}{#dy:3#^2 \cdot #fcd:1#} = #mmyu:3# \Rightarrow \omega = #mmyw:3#,\ a_s = #mmya:1#\,\mathrm{cm^2/m}"],
     "notiz": "Beiwerte nach DIN EN 1992-1-1/NA, Tab. NA.6.1.1 (Skript Flachdecken Teil 2, Mindestmomente). Das Mindestmoment ist im äußeren Gurtstreifen maßgebend; gewählt Ø16/10. Die Lösung (mit 26,7 N/mm²) kommt auf 16,4 bzw. 17,2 cm²/m.",
     "pruefen": [{"id": "mm3", "label": "|m_{Ed}|", "einheit": "kNm/m"}],
     "werte": [{"id": "mm3", "expr": "0.125*V3B", "d": 1}, {"id": "mmxu", "expr": "mm3/1000/(dx*dx*fcd)", "d": 3}, {"id": "mmxw", "expr": "tafelZeile(mmxu).w", "d": 3},
               {"id": "mmxa", "expr": "mmxw*100*dx*100*fcd/435", "d": 1}, {"id": "mmyu", "expr": "mm3/1000/(dy*dy*fcd)", "d": 3},
               {"id": "mmyw", "expr": "tafelZeile(mmyu).w", "d": 3}, {"id": "mmya", "expr": "mmyw*100*dy*100*fcd/435", "d": 1}]},

    # ---------------- Durchstanzen 3/B nach DIN EN 1992-1-1 (Skript Durchstanzen)
    {"abschnitt": F8, "seite": 11, "titel": "Kritischer Rundschnitt und Einwirkung", "skript": "Skript Durchstanzen Teil 1–2",
     "frage": "Bestimme $d$, den kritischen Rundschnitt $u_1$ im Abstand $2d$ und $v_{Ed}$ für die Stütze $#a:2# \\times #b:2#\\,\\mathrm{m}$.",
     "text": "Ausgesteiftes System, Stützweitenverhältnis $0{,}8 \\le l_{y,1}/l_y \\le 1{,}25$: konstanter Lasterhöhungsfaktor $\\beta = 1{,}10$ für die Innenstütze.",
     "formel": [r"d = \dfrac{d_x + d_y}{2}, \qquad u_1 = 2\,(a + b) + 2\pi \cdot 2d, \qquad v_{Ed} = \dfrac{\beta\,V_{Ed}}{u_1\,d}"],
     "einsetzen": [r"d = \dfrac{#dxcm:1# + #dycm:1#}{2} = #dcm:1#\,\mathrm{cm}",
                   r"u_1 = 2 \cdot (#a:2# + #b:2#) + 4\pi \cdot #d:3# = #u1:3#\,\mathrm{m}",
                   r"v_{Ed} = \dfrac{1{,}10 \cdot #V3MN:3#}{#u1:3# \cdot #d:3#} = #vEd:3#" + MN2],
     "notiz": "Die Lösung rechnet das Durchstanzen noch nach DIN 1045-1 (Rundschnitt bei 1,5d, β = 1,05, v in MN/m). Hier gilt wie im Skript DIN EN 1992-1-1 mit NA.",
     "pruefen": [{"id": "u1", "label": "u_1", "einheit": "m"}, {"id": "vEd", "label": "v_{Ed}", "einheit": "MN/m²"}],
     "werte": [{"id": "dcm", "expr": "(dxcm + dycm)/2", "d": 1}, {"id": "d", "expr": "dcm/100", "d": 3}, {"id": "dmm", "expr": "dcm*10", "d": 0},
               {"id": "beta", "expr": "1.1", "d": 2}, {"id": "V3MN", "expr": "V3B/1000", "d": 3}, {"id": "u0", "expr": "2*(a + b)", "d": 2},
               {"id": "u1", "expr": "2*(a + b) + 4*Math.PI*d", "d": 3}, {"id": "vEd", "expr": "beta*V3MN/(u1*d)", "d": 3},
               {"id": "CRd", "expr": "u0/d >= 4 ? 0.12 : 0.12*(0.1*u0/d + 0.6)", "d": 3}]},
    {"abschnitt": F8, "seite": 12, "titel": "Durchstanzwiderstand ohne Bewehrung und Maximalwert", "skript": "Skript Durchstanzen Teil 3 und 5",
     "frage": "Berechne $k$, $\\rho_l$, $v_{min}$, $v_{Rd,c}$ und $v_{Rd,max} = 1{,}4\\,v_{Rd,c}$.",
     "formel": [r"k = 1 + \sqrt{200/d} \le 2{,}0, \qquad \rho_l = \sqrt{\rho_{lx}\,\rho_{ly}} \le \min(0{,}02;\ 0{,}5\,f_{cd}/f_{yd})",
                r"v_{Rd,c} = C_{Rd,c}\,k\,(100\,\rho_l\,f_{ck})^{1/3} \ge v_{min} = 0{,}035\,k^{3/2}\,f_{ck}^{1/2}, \qquad v_{Rd,max} = 1{,}4\,v_{Rd,c}"],
     "einsetzen": [r"k = 1 + \sqrt{\dfrac{200}{#dmm:0#}} = #k:3#, \qquad u_0/d = #u0d:2# \ge 4 \Rightarrow C_{Rd,c} = #CRd:2#",
                   r"\rho_{lx} = \dfrac{#asx:1#}{100 \cdot #dxcm:1#} = #rx:4#, \quad \rho_{ly} = \dfrac{#asy:1#}{100 \cdot #dycm:1#} = #ry:4#, \quad \rho_l = #rho:4#",
                   r"v_{min} = 0{,}035 \cdot #k:3#^{3/2} \cdot #fck:0#^{1/2} = #vmin:3#" + MN2,
                   r"v_{Rd,c} = #CRd:2# \cdot #k:3# \cdot (100 \cdot #rho:4# \cdot #fck:0#)^{1/3} = #vRc:3#" + MN2,
                   r"v_{Rd,max} = 1{,}4 \cdot #vRc:3# = #vmax:3#" + MN2,
                   {"wenn": "vEd > vRc && vEd <= vmax", "t": r"v_{Rd,c} < v_{Ed} = #vEd:3# \le v_{Rd,max} \;\Rightarrow\; \text{Durchstanzbügel nötig und möglich}"},
                   {"wenn": "vEd <= vRc", "t": r"v_{Ed} \le v_{Rd,c} \;\Rightarrow\; \text{keine Durchstanzbewehrung nötig}"},
                   {"wenn": "vEd > vmax", "t": r"v_{Ed} > v_{Rd,max} \;\Rightarrow\; \text{Platte, Stütze oder Beton ändern}"}],
     "pruefen": [{"id": "vRc", "label": "v_{Rd,c}", "einheit": "MN/m²"}, {"id": "vmax", "label": "v_{Rd,max}", "einheit": "MN/m²"}],
     "werte": [{"id": "k", "expr": "Math.min(2, 1 + Math.sqrt(200/dmm))", "d": 3}, {"id": "u0d", "expr": "u0/d", "d": 2},
               {"id": "rx", "expr": "asx/(100*dxcm)", "d": 4}, {"id": "ry", "expr": "asy/(100*dycm)", "d": 4},
               {"id": "rho", "expr": "Math.min(Math.sqrt(rx*ry), 0.02, 0.5*fcd/435)", "d": 4},
               {"id": "vmin", "expr": "0.035*Math.pow(k, 1.5)*Math.sqrt(fck)", "d": 3},
               {"id": "vRc", "expr": "Math.max(CRd*k*Math.cbrt(100*rho*fck), vmin)", "d": 3}, {"id": "vmax", "expr": "1.4*vRc", "d": 3}]},
    {"abschnitt": F8, "seite": 15, "titel": "Grundwert der Bügelbewehrung", "skript": "Skript Durchstanzen Teil 5",
     "frage": "Berechne $f_{ywd,ef}$ und die Bügelfläche $A_{sw}$ je Reihe mit $s_r = 0{,}75\\,d$.",
     "formel": [r"f_{ywd,ef} = 250 + 0{,}25\,d \le 435, \qquad A_{sw} = \dfrac{(v_{Ed} - 0{,}75\,v_{Rd,c})\,u_1\,d}{1{,}5\,\dfrac{d}{s_r}\,f_{ywd,ef}}"],
     "einsetzen": [r"s_r = 0{,}75 \cdot #dcm:1# = #srcm:1#\,\mathrm{cm}, \qquad f_{ywd,ef} = 250 + 0{,}25 \cdot #dmm:0# = #fy:1#\,\mathrm{N/mm^2}",
                   r"A_{sw} = \dfrac{(#vEd:3# - 0{,}75 \cdot #vRc:3#) \cdot #u1:3# \cdot #d:3#}{1{,}5 \cdot \frac{1}{0{,}75} \cdot #fy:1#} = #Asw:2#\,\mathrm{cm^2}"],
     "pruefen": [{"id": "Asw", "label": "A_{sw}", "einheit": "cm²"}],
     "werte": [{"id": "srcm", "expr": "0.75*dcm", "d": 1}, {"id": "sr", "expr": "srcm/100", "d": 4}, {"id": "s0", "expr": "0.5*d", "d": 4},
               {"id": "fy", "expr": "Math.min(435, 250 + 0.25*dmm)", "d": 1},
               {"id": "Asw", "expr": "Math.max(0, vEd - 0.75*vRc)*u1*d/(1.5/0.75*fy)*1e4", "d": 2}]},
    {"abschnitt": F8, "seite": 13, "titel": "Äußerer Rundschnitt und Anzahl der Reihen", "skript": "Skript Durchstanzen Teil 5",
     "frage": "Bestimme $u_{out}$ mit dem abgeminderten Widerstand, seinen Abstand $r_{out}$ von der Stütze und die Zahl der Bügelreihen.",
     "text": "Die äußerste Reihe liegt höchstens $1{,}5d$ innerhalb von $u_{out}$; erste Reihe bei $0{,}5d$, dann $s_r = 0{,}75d$.",
     "formel": [r"u_{out} = \dfrac{\beta\,V_{Ed}}{\frac{0{,}15}{0{,}18}\,v_{Rd,c}\,d}, \qquad r_{out} = \dfrac{u_{out} - 2\,(a + b)}{2\pi}, \qquad n \ge \dfrac{r_{out} - 2d}{0{,}75d} + 1"],
     "einsetzen": [r"u_{out} = \dfrac{1{,}10 \cdot #V3MN:3#}{0{,}833 \cdot #vRc:3# \cdot #d:3#} = #uout:2#\,\mathrm{m}, \qquad r_{out} = \dfrac{#uout:2# - #u0:2#}{2\pi} = #rout:3#\,\mathrm{m}",
                   r"n \ge \dfrac{#rout:3# - 2 \cdot #d:3#}{0{,}75 \cdot #d:3#} + 1 = #n0:2# \;\Rightarrow\; n = #n:0#"],
     "pruefen": [{"id": "uout", "label": "u_{out}", "einheit": "m"}, {"id": "n", "label": "n", "einheit": "Reihen"}],
     "werte": [{"id": "uout", "expr": "beta*V3MN/(0.15/0.18*vRc*d)", "d": 2}, {"id": "rout", "expr": "(uout - u0)/(2*Math.PI)", "d": 3},
               {"id": "n0", "expr": "(rout - 2*d)/(0.75*d) + 1", "d": 2}, {"id": "n", "expr": "Math.min(8, Math.max(2, Math.ceil(n0 - 1e-9)))", "d": 0}]},
    {"abschnitt": F8, "seite": 15, "titel": "Bügel je Reihe", "skript": "Skript Durchstanzen Teil 5",
     "frage": "Bestimme die Bügelfläche je Reihe und die Zahl der Schenkel Ø10 ($\\le 0{,}05d$), dazu die Mindestfläche eines Schenkels.",
     "formel": [r"A_{sw,1} = 2{,}5\,A_{sw}, \quad A_{sw,2} = 1{,}4\,A_{sw}, \quad A_{sw,i} = A_{sw}, \qquad A_{sw,min} = \dfrac{0{,}08\sqrt{f_{ck}}}{f_{yk}}\,\dfrac{s_r\,s_t}{1{,}5}"],
     "einsetzen": [r"u_i = 2\,(a + b) + 2\pi\,r_i",
                   *[{"wenn": f"n >= {i}", "t": rf"\text{{Reihe {i}: }} r = #r{i}:3#\,\mathrm{{m}},\ A_{{sw}} = #A{i}:2#\,\mathrm{{cm^2}},\ u = #uR{i}:2#\,\mathrm{{m}} \;\Rightarrow\; #nS{i}:0# \text{{ Schenkel Ø10}}"} for i in range(1, 9)],
                   r"A_{sw,min} = \dfrac{0{,}08 \cdot \sqrt{#fck:0#}}{500} \cdot \dfrac{#srcm:1# \cdot #stcm:1#}{1{,}5} = #Amin:2#\,\mathrm{cm^2} \le 0{,}79\,\mathrm{cm^2}\ \checkmark"],
     "text": "Schenkelzahl je Reihe aus der Fläche und dem tangentialen Abstand $s_t \\le 1{,}5d$ (innerhalb $u_1$) bzw. $2d$ (außerhalb).",
     "notiz": "Die Lösung (DIN 1045-1) kommt mit drei Reihen aus und wählt 30 Ø10 / 30 Ø10 / 24 Ø8. Nach Eurocode ist der äußere Rundschnitt wegen des abgeminderten Widerstands größer, deshalb mehr Reihen.",
     "pruefen": [{"id": "A1", "label": "A_{sw,1}", "einheit": "cm²"}, {"id": "nS1", "label": "n_1", "einheit": "Schenkel"}],
     "werte": [{"id": "stcm", "expr": "1.5*dcm", "d": 1}, {"id": "Amin", "expr": "0.08*Math.sqrt(fck)/500*srcm*stcm/1.5", "d": 2},
               *[w for i in range(1, 9) for w in (
                   {"id": f"r{i}", "expr": f"s0 + {i - 1}*sr", "d": 3},
                   {"id": f"A{i}", "expr": f"{2.5 if i == 1 else 1.4 if i == 2 else 1.0}*Asw", "d": 2},
                   {"id": f"uR{i}", "expr": f"u0 + 2*Math.PI*r{i}", "d": 3},
                   {"id": f"nS{i}", "expr": f"Math.max(Math.ceil(A{i}/0.785 - 1e-9), Math.ceil(uR{i}/((r{i} <= 2*d + 1e-9 ? 1.5 : 2)*d) - 1e-9))", "d": 0})]]},
]

FD2 = {
    "id": "flachdecke2", "titel": "Übung: Bürodecke mit Rand- und Wandlagerung", "system": "flachdecke2",
    "untertitel": "Gurtstreifenverfahren in beiden Richtungen, Biegebemessung, Stützenkräfte, Mindestmomente und Durchstanzen 3/B",
    "quelle": "Hörsaalübung Massivbau III", "auflage": "Flachdecken, Beispiel 2", "abschnitt": "Seite 1–16", "kap": "Ü",
    "wortlaut": WORTLAUT,
    "abb2": "Bemessungsmomente y-Richtung je Streifen",
    "aufgabe": ("Decke im Innern eines Bürogebäudes (Geschosshöhe 3,50 m), C40/50, $h = 28\\,\\mathrm{cm}$, $c_{nom} = 30\\,\\mathrm{mm}$. Raster in $x$: 4 × 7,50 m (Achsen A–E, "
                "Achse E Wand $t = 30\\,\\mathrm{cm}$), in $y$: 6,00 + 7,50 + 7,50 m (Achsen 1–4, in 1 und 4 Randunterzug ohne Einspannung). Randstützen 40/40, Mittelstützen 40/70 cm. "
                "Lasten $g_k = 9{,}5$ (Platte, Belag, Installation, Trennwände) und $q_k = 3{,}0\\,\\mathrm{kN/m^2}$. "
                "Mit dem Gurtstreifenverfahren sind die Plattenmomente zu bestimmen und zu bemessen; danach folgen Stützenkräfte, Mindestmomente und das Durchstanzen an 3/B – alles nach DIN EN 1992-1-1 mit NA wie im Skript."),
    "fest": [["Beton", "C40/50, XC1"], ["Stützen", "Rand 40/40, Mitte 40/70 cm"], ["Bewehrung", "B500, Ø10 unten, Ø20/10 über 3/B"], ["Geschoss", "3,50 m"]],
    "eingaben": [
        {"id": "beton", "label": "Betonfestigkeitsklasse", "typ": "auswahl", "wert": "C40/50", "werte": ["C30/37", "C35/45", "C40/50", "C45/55"]},
        {"id": "h", "label": "Deckendicke $h$", "einheit": "m", "wert": 0.28, "step": 0.01, "d": 2},
        {"id": "lx", "label": "Stützweite $l_x$", "einheit": "m", "wert": 7.5, "step": 0.05, "d": 2},
        {"id": "ly", "label": "Stützweite $l_y$ (Feld II, III)", "einheit": "m", "wert": 7.5, "step": 0.05, "d": 2},
        {"id": "ly1", "label": "Stützweite $l_{y,1}$ (Feld I)", "einheit": "m", "wert": 6.0, "step": 0.05, "d": 2},
        {"id": "gA", "label": "Ausbaulast (Belag, Decke, Trennw.)", "einheit": "kN/m²", "wert": 2.5, "step": 0.05, "d": 2},
        {"id": "qk", "label": "Verkehrslast $q_k$", "einheit": "kN/m²", "wert": 3.0, "step": 0.05, "d": 2},
        {"id": "dsA", "label": "Randstütze $d_s$", "einheit": "m", "wert": 0.40, "step": 0.01, "d": 2},
        {"id": "a", "label": "Mittelstütze $a$", "einheit": "m", "wert": 0.70, "step": 0.01, "d": 2},
        {"id": "b", "label": "Mittelstütze $b$", "einheit": "m", "wert": 0.40, "step": 0.01, "d": 2},
        {"id": "tw", "label": "Wanddicke $t$", "einheit": "m", "wert": 0.30, "step": 0.01, "d": 2},
        {"id": "hs", "label": "Geschosshöhe $h_S$", "einheit": "m", "wert": 3.5, "step": 0.05, "d": 2},
        {"id": "asx", "label": "Obere Bewehrung 3/B $a_{s,x}$", "einheit": "cm²/m", "wert": 31.4, "step": 0.1, "d": 1},
        {"id": "asy", "label": "Obere Bewehrung 3/B $a_{s,y}$", "einheit": "cm²/m", "wert": 31.4, "step": 0.1, "d": 1},
    ],
    "konstanten": {},
    "ergebnisse": [
        {"titel": "Stütze 3, innerer Gurt", "wert": "yG3e", "d": 1, "einheit": "kNm/m", "sub": "$a_s = #bG3a:1#\\,\\mathrm{cm^2/m}$"},
        {"titel": "Stütze B, innerer Gurt", "wert": "xGBe", "d": 1, "einheit": "kNm/m", "sub": "x-Richtung"},
        {"titel": "Stützenkraft 3/B", "wert": "V3B", "d": 0, "einheit": "kN", "sub": "2/B: $#V2B:0#\\,\\mathrm{kN}$"},
        {"titel": "Durchstanzen 3/B", "wert": "vEd", "d": 3, "einheit": "MN/m²", "sub": "$v_{Rd,max} = #vmax:3#$, $#n:0#$ Reihen, $A_{sw} = #Asw:1#\\,\\mathrm{cm^2}$"},
    ],
    "schritte": FD2_SCHRITTE,
    "einheiten": {},
}


def anhaengen(datei, beispiel):
    p = CONTENT / datei
    d = json.loads(p.read_text(encoding="utf-8"))
    bb = d["buchbeispiele"]
    bb["beispiele"] = [b for b in bb["beispiele"] if b["id"] != beispiel["id"]] + [beispiel]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{beispiel['titel']}: {len(beispiel['schritte'])} Schritte")


def main():
    anhaengen("03_durchstanzen.json", HUE5)
    anhaengen("02_flachdecken.json", FD2)


if __name__ == "__main__":
    main()

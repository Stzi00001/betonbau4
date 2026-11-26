"""Buchbeispiel Durchstanzen: Platte ohne Durchstanzbewehrung, Innenstütze S-B-2 (Thema 3).

Quelle: Finckh, Stahlbetonkonstruktion (Springer Vieweg 2023), Abschn. 7.5 „Beispiel Platte ohne Durchstanzbewehrung“,
S. 300–307. Grundlagen dazu im Vorlesungsskript Betonbau IV, Durchstanzen Teil 1 und 2. Texte eigene Formulierungen.

Aufruf: python tools/buch_durchstanzen.py  (schreibt "buchbeispiele" in content/03_durchstanzen.json)
"""
import json
from pathlib import Path

ZIEL = Path(__file__).resolve().parent.parent / "content" / "03_durchstanzen.json"
S1, S2 = "Skript Durchstanzen Teil 1", "Skript Durchstanzen Teil 2"
kN2 = r"\,\mathrm{kN/m^2}"
MN2 = r"\,\mathrm{MN/m^2}"

A_L = "7.5.2 Lastermittlung"
A_R = "7.5.3 Kritischer Rundschnitt"
A_B = "7.5.4 Belastung im kritischen Rundschnitt"
A_N = "7.5.5 Nachweis Durchstanzen"
A_M = "7.5.6 Mindestmomente"
A_K = "7.5.7 Kollapsbewehrung"

SCHRITTE = [
    # ---------------- 7.5.2
    {"abschnitt": A_L, "seite": 302, "titel": "Bemessungslast der Decke", "skript": "Skript Durchstanzen Teil 4, Folie 6",
     "frage": "Bestimme die Bemessungsflächenlast $e_d$ aus Eigengewicht, Ausbaulast und Verkehrslast.",
     "formel": [r"e_d = 1{,}35 \cdot (25\,\mathrm{kN/m^3} \cdot h + g_{k2}) + 1{,}5 \cdot q_k"],
     "einsetzen": [rf"e_d = 1{{,}}35 \cdot (25 \cdot #h:2# + #gk2:2#) + 1{{,}}5 \cdot #qk:2# = #ed:2#{kN2}"],
     "pruefen": [{"id": "ed", "label": "e_d", "einheit": "kN/m²"}],
     "werte": [{"id": "fck", "expr": "FCK(beton)", "d": 0}, {"id": "ed", "expr": "1.35*(25*h + gk2) + 1.5*qk", "d": 2}]},
    {"abschnitt": A_L, "seite": 302, "titel": "Lasteinzugsfläche und Stützenkraft", "skript": "Skript Durchstanzen Teil 4, Folie 7", "skript": f"{S2}, Folie 11–13",
     "frage": "Bestimme die Lasteinzugsfläche der Innenstütze S-B-2 aus den Querkraft-Nulldurchgängen und daraus $V_{Ed}$.",
     "text": "Abb. 7.31: In $x$ (Vierfeldträger, $l_x$) liegen die Nulldurchgänge $0{,}607\\,l_x$ links und $0{,}536\\,l_x$ rechts der Stütze, in $y$ (Dreifeldträger, $l_y$) $0{,}6\\,l_y$ und $0{,}5\\,l_y$.",
     "formel": [r"L_x = (0{,}607 + 0{,}536)\,l_x, \qquad L_y = (0{,}6 + 0{,}5)\,l_y, \qquad V_{Ed} = e_d \cdot L_x \cdot L_y"],
     "einsetzen": [r"L_x = #xl:3# + #xr:3# = #Lx:3#\,\mathrm{m}, \qquad L_y = #yo:2# + #yu:2# = #Ly:2#\,\mathrm{m}",
                   r"V_{Ed} = #ed:2# \cdot #Lx:3# \cdot #Ly:2# = #VEd:0#\,\mathrm{kN}"],
     "pruefen": [{"id": "ALE", "label": "A_{LE}", "einheit": "m²"}, {"id": "VEd", "label": "V_{Ed}", "einheit": "kN"}],
     "werte": [{"id": "xl", "expr": "0.607*lx", "d": 3}, {"id": "xr", "expr": "0.536*lx", "d": 3}, {"id": "yo", "expr": "0.6*ly", "d": 2}, {"id": "yu", "expr": "0.5*ly", "d": 2},
               {"id": "Lx", "expr": "xl + xr", "d": 3}, {"id": "Ly", "expr": "yo + yu", "d": 2}, {"id": "ALE", "expr": "Lx*Ly", "d": 2}, {"id": "VEd", "expr": "ed*ALE", "d": 1}]},

    # ---------------- 7.5.3
    {"abschnitt": A_R, "seite": 302, "titel": "Statische Nutzhöhen", "skript": "Skript Durchstanzen Teil 4, Folie 8", "skript": f"{S1}, Folie 16–17",
     "frage": "Bestimme die Nutzhöhen der beiden Lagen (Ø16, #xk#) und die mittlere Nutzhöhe.",
     "formel": [r"d_y = h - c_{nom} - \dfrac{\phi}{2}, \qquad d_x = h - c_{nom} - \phi - \dfrac{\phi}{2}, \qquad d = \dfrac{d_x + d_y}{2}"],
     "einsetzen": [r"c_{nom} = #cmin:0# + #dc:0# = #cnom:0#\,\mathrm{mm}",
                   r"d_y = #hcm:1# - #cnomcm:1# - 0{,}8 = #dycm:1#\,\mathrm{cm}, \qquad d_x = #hcm:1# - #cnomcm:1# - 1{,}6 - 0{,}8 = #dxcm:1#\,\mathrm{cm}",
                   r"d = \dfrac{#dxcm:1# + #dycm:1#}{2} = #dcm:1#\,\mathrm{cm}"],
     "notiz": "Im Buch sind die Indizes x und y bei den Formeln vertauscht; die Zahlen (25,7 / 24,1 / 24,9 cm) sind richtig.",
     "pruefen": [{"id": "dcm", "label": "d", "einheit": "cm"}],
     "werte": [{"id": "cmin", "expr": "Math.max(expo(xk).cdur, 16)", "d": 0}, {"id": "dc", "expr": "expo(xk).dc", "d": 0}, {"id": "cnom", "expr": "cmin + dc", "d": 0},
               {"id": "cnomcm", "expr": "cnom/10", "d": 1}, {"id": "hcm", "expr": "h*100", "d": 1},
               {"id": "dycm", "expr": "hcm - cnomcm - 0.8", "d": 1}, {"id": "dxcm", "expr": "hcm - cnomcm - 2.4", "d": 1},
               {"id": "dcm", "expr": "(dxcm + dycm)/2", "d": 1}, {"id": "d", "expr": "dcm/100", "d": 3}]},
    {"abschnitt": A_R, "seite": 302, "titel": "Kritischer Rundschnitt", "skript": "Skript Durchstanzen Teil 4, Folie 9", "skript": f"{S1}, Folie 17–18",
     "frage": "Berechne den Stützenumfang $u_0$ und den kritischen Rundschnitt $u_1$ im Abstand $2d$.",
     "text": "Rechteckstütze $a/b$: gerade Abschnitte wie die Stützenseiten, an den Ecken Viertelkreise mit Radius $2d$. Die vereinfachte Form gilt, solange $u_0 \\le 12\\,d$.",
     "formel": [r"u_0 = 2\,(a + b), \qquad u_1 = u_0 + 2\pi \cdot 2d"],
     "einsetzen": [r"u_0 = 2 \cdot (#acm:0# + #bcm:0#) = #u0:0#\,\mathrm{cm} \le 12\,d = #d12:0#\,\mathrm{cm}",
                   {"wenn": "u0 <= d12", "t": r"\quad\checkmark"}, {"wenn": "u0 > d12", "t": r"\quad\text{überschritten – Rundschnitt gesondert festlegen}"},
                   r"u_1 = #u0:0# + 4\pi \cdot #dcm:1# = #u1cm:1#\,\mathrm{cm} = #u1:2#\,\mathrm{m}"],
     "pruefen": [{"id": "u1", "label": "u_1", "einheit": "m"}],
     "werte": [{"id": "acm", "expr": "a*100", "d": 0}, {"id": "bcm", "expr": "b*100", "d": 0}, {"id": "u0", "expr": "2*(acm + bcm)", "d": 0},
               {"id": "d12", "expr": "12*dcm", "d": 0}, {"id": "u1cm", "expr": "u0 + 4*Math.PI*dcm", "d": 1}, {"id": "u1", "expr": "u1cm/100", "d": 2}]},

    # ---------------- 7.5.4
    {"abschnitt": A_B, "seite": 303, "titel": "β mit konstanten Faktoren?", "skript": "Skript Durchstanzen Teil 4, Folie 11", "skript": f"{S2}, Folie 8–9",
     "frage": "Prüfe, ob der konstante Faktor $\\beta = 1{,}10$ für die Innenstütze verwendet werden darf.",
     "formel": [r"0{,}8 \le \dfrac{l_y}{l_x} \le 1{,}25"],
     "einsetzen": [r"\dfrac{l_y}{l_x} = \dfrac{#ly:2#}{#lx:2#} = #v:3#",
                   {"wenn": "v >= 0.8 - 1e-9 && v <= 1.25 + 1e-9", "t": r"\quad\checkmark\ \beta = 1{,}10 \text{ wäre zulässig}"},
                   {"wenn": "!(v >= 0.8 - 1e-9 && v <= 1.25 + 1e-9)", "t": r"\quad\text{außerhalb – konstanter Faktor nicht zulässig}"}],
     "pruefen": [{"id": "v", "label": "l_y/l_x", "einheit": ""}],
     "werte": [{"id": "v", "expr": "ly/lx", "d": 3}]},
    {"abschnitt": A_B, "seite": 303, "titel": "β mit der Sektorenmethode", "skript": "Skript Durchstanzen Teil 4, Folie 12–15", "skript": f"{S2}, Folie 11–13",
     "frage": "Teile jeden Quadranten der Lasteinzugsfläche in vier 22,5°-Sektoren, suche die größte Sektorfläche und bestimme $\\beta$.",
     "text": "Wie im Buch wird jedem Sektor vereinfacht $u_1/16$ zugeordnet. Die Sektorfläche ergibt sich aus dem Rechteck des Quadranten und den Strahlen unter 22,5°, 45° und 67,5° (Abb. 7.33).",
     "formel": [r"v_{Ed,m} = \dfrac{V_{Ed}}{u_1}, \qquad v_{Ed,\max} = e_d\,\dfrac{A_{i,\max}}{u_1/16}, \qquad \beta = \dfrac{v_{Ed,\max}}{v_{Ed,m}}"],
     "einsetzen": [r"v_{Ed,m} = \dfrac{#VEd:0#\,\mathrm{kN}}{#u1:2#\,\mathrm{m}} = #vm:1#\,\mathrm{kN/m}",
                   r"A_{i,\max} = #Amax:2#\,\mathrm{m^2} \;\Rightarrow\; v_{Ed,\max} = #ed:2# \cdot \dfrac{#Amax:2#}{#u1:2#/16} = #vmax:1#\,\mathrm{kN/m}",
                   r"\beta_{Sektor} = \dfrac{#vmax:1#}{#vm:1#} = #bS:2#"],
     "notiz": "Das Buch nennt β = 1,62 „anwendbar, aber weit auf der sicheren Seite“ und rechnet mit dem genaueren Verfahren weiter.",
     "pruefen": [{"id": "Amax", "label": "A_{i,\\max}", "einheit": "m²"}, {"id": "bS", "label": "\\beta", "einheit": ""}],
     "werte": [{"id": "vm", "expr": "VEd/u1", "d": 1}, {"id": "Amax", "expr": "Math.max(...sektoren(xl, xr, yo, yu))", "d": 2},
               {"id": "vmax", "expr": "ed*Amax/(u1/16)", "d": 1}, {"id": "bS", "expr": "vmax/vm", "d": 2}]},
    {"abschnitt": A_B, "seite": 304, "titel": "β mit dem genaueren Verfahren", "skript": "Skript Durchstanzen Teil 4, Folie 16–17", "skript": f"{S2}, Folie 22–23",
     "frage": "Bestimme die Ausmitten der Lasteinzugsfläche zur Stützenmitte und $\\beta$ nach der Formel für rechteckige Innenstützen.",
     "text": "Die Ausmitte ist der Abstand vom Schwerpunkt der Lasteinzugsfläche zur Stützenmitte (Abb. 7.34). $b_z = b + 4d$ und $b_y = a + 4d$ sind die Maße des Rundschnitts.",
     "formel": [r"e_y = \dfrac{L_{x,l} - L_{x,r}}{2}, \quad e_z = \dfrac{L_{y,o} - L_{y,u}}{2}, \quad \beta = 1 + 1{,}8\,\sqrt{\left(\dfrac{e_y}{b_z}\right)^2 + \left(\dfrac{e_z}{b_y}\right)^2} \ge 1{,}10"],
     "einsetzen": [r"e_y = \dfrac{#xl:3# - #xr:3#}{2} = #ey:1#\,\mathrm{cm}, \qquad e_z = \dfrac{#yo:2# - #yu:2#}{2} = #ez:1#\,\mathrm{cm}",
                   r"b_z = #bcm:0# + 4 \cdot #dcm:1# = #bz:1#\,\mathrm{cm}, \qquad b_y = #acm:0# + 4 \cdot #dcm:1# = #by:1#\,\mathrm{cm}",
                   r"\beta = 1 + 1{,}8 \cdot \sqrt{\left(\dfrac{#ey:1#}{#bz:1#}\right)^2 + \left(\dfrac{#ez:1#}{#by:1#}\right)^2} = #b0:3#",
                   {"wenn": "b0 < 1.1", "t": r"\quad < 1{,}10 \;\Rightarrow\; \beta = 1{,}10"}],
     "pruefen": [{"id": "beta", "label": "\\beta", "einheit": ""}],
     "werte": [{"id": "ey", "expr": "(xl - xr)/2*100", "d": 1}, {"id": "ez", "expr": "(yo - yu)/2*100", "d": 1},
               {"id": "bz", "expr": "bcm + 4*dcm", "d": 1}, {"id": "by", "expr": "acm + 4*dcm", "d": 1},
               {"id": "b0", "expr": "1 + 1.8*Math.sqrt(Math.pow(ey/bz, 2) + Math.pow(ez/by, 2))", "d": 3}, {"id": "beta", "expr": "Math.max(1.1, b0)", "d": 3}]},
    {"abschnitt": A_B, "seite": 305, "titel": "Einwirkung im kritischen Rundschnitt", "skript": "Skript Durchstanzen Teil 4, Folie 18", "skript": f"{S2}, Folie 5",
     "frage": "Berechne $v_{Ed}$ mit dem $\\beta$ aus dem genaueren Verfahren.",
     "formel": [r"v_{Ed} = \dfrac{\beta \cdot V_{Ed}}{u_1 \cdot d}"],
     "einsetzen": [r"v_{Ed} = \dfrac{#beta:3# \cdot #VEdMN:3#\,\mathrm{MN}}{#u1:2#\,\mathrm{m} \cdot #d:3#\,\mathrm{m}} = #vEd:3#" + MN2],
     "pruefen": [{"id": "vEd", "label": "v_{Ed}", "einheit": "MN/m²"}],
     "werte": [{"id": "VEdMN", "expr": "VEd/1000", "d": 3}, {"id": "vEd", "expr": "beta*VEdMN/(u1*d)", "d": 3}]},

    # ---------------- 7.5.5
    {"abschnitt": A_N, "seite": 305, "titel": "Vorfaktor und Maßstabsfaktor", "skript": "Skript Durchstanzen Teil 4, Folie 20",
     "frage": "Bestimme $C_{Rd,c}$ (Innenstütze, abhängig von $u_0/d$) und den Maßstabsfaktor $k$.",
     "text": "Für Innenstützen mit $u_0/d < 4$ wird $C_{Rd,c}$ abgemindert.",
     "formel": [r"C_{Rd,c} = \dfrac{0{,}18}{\gamma_C} = 0{,}12 \ \ (u_0/d \ge 4), \qquad C_{Rd,c} = \dfrac{0{,}18}{\gamma_C}\left(0{,}1\,\dfrac{u_0}{d} + 0{,}6\right) \ \ (u_0/d < 4)",
                r"k = 1 + \sqrt{\dfrac{200}{d\,[\mathrm{mm}]}} \le 2{,}0"],
     "einsetzen": [r"\dfrac{u_0}{d} = \dfrac{#u0:0#}{#dcm:1#} = #u0d:2#",
                   {"wenn": "u0d >= 4", "t": r"\ge 4 \;\Rightarrow\; C_{Rd,c} = 0{,}12"},
                   {"wenn": "u0d < 4", "t": r"< 4 \;\Rightarrow\; C_{Rd,c} = 0{,}12 \cdot (0{,}1 \cdot #u0d:2# + 0{,}6) = #CRd:3#"},
                   r"k = 1 + \sqrt{\dfrac{200}{#dmm:0#}} = #k:2# \le 2{,}0"],
     "notiz": "Im Buch fehlt in der Formel für k die Wurzel; gerechnet ist richtig (k = 1,90).",
     "pruefen": [{"id": "k", "label": "k", "einheit": ""}],
     "werte": [{"id": "u0d", "expr": "u0/dcm", "d": 2}, {"id": "CRd", "expr": "u0d >= 4 ? 0.12 : 0.12*(0.1*u0d + 0.6)", "d": 3},
               {"id": "dmm", "expr": "dcm*10", "d": 0}, {"id": "k", "expr": "Math.min(2, 1 + Math.sqrt(200/dmm))", "d": 2}]},
    {"abschnitt": A_N, "seite": 305, "titel": "Längsbewehrungsgrad", "skript": "Skript Durchstanzen Teil 4, Folie 21",
     "frage": "Berechne den Bewehrungsgrad aus der vorhandenen oberen Bewehrung $a_{s} = #asl:1#\\,\\mathrm{cm^2/m}$ (kreuzweise) und prüfe die Grenzen.",
     "formel": [r"\rho_l = \sqrt{\rho_{ly} \cdot \rho_{lz}} \le \min\left(0{,}02;\ 0{,}5\,\dfrac{f_{cd}}{f_{yd}}\right), \qquad \rho_{li} = \dfrac{a_s}{100\,\mathrm{cm} \cdot d}"],
     "einsetzen": [r"\rho_l = \dfrac{#asl:1#}{100 \cdot #dcm:1#} = #rho:4#",
                   r"\min\left(0{,}02;\ 0{,}5 \cdot \dfrac{#fcd:1#}{435}\right) = #rhomax:4#"],
     "notiz": "Im Buch fehlt die Wurzel über dem Produkt; bei gleicher Bewehrung in beiden Richtungen ändert das nichts. Wie im Buch wird für beide Richtungen die mittlere Nutzhöhe verwendet.",
     "pruefen": [{"id": "rho", "label": "\\rho_l", "einheit": ""}],
     "werte": [{"id": "fcd", "expr": "0.85*fck/1.5", "d": 1}, {"id": "rhomax", "expr": "Math.min(0.02, 0.5*fcd/435)", "d": 4},
               {"id": "rho", "expr": "Math.min(asl/(100*dcm), rhomax)", "d": 4}]},
    {"abschnitt": A_N, "seite": 306, "titel": "Durchstanzwiderstand ohne Durchstanzbewehrung", "skript": "Skript Durchstanzen Teil 4, Folie 22–23",
     "frage": "Berechne $v_{min}$ und $v_{Rd,c}$ (ohne Normalspannung, $\\sigma_{cp} = 0$) und führe den Nachweis.",
     "formel": [r"v_{min} = \dfrac{0{,}0525}{\gamma_C}\,k^{3/2}\,f_{ck}^{1/2} \quad (d \le 600\,\mathrm{mm})",
                r"v_{Rd,c} = C_{Rd,c}\,k\,(100\,\rho_l\,f_{ck})^{1/3} \ge v_{min}"],
     "einsetzen": [r"v_{min} = 0{,}035 \cdot #k:2#^{3/2} \cdot #fck:0#^{1/2} = #vmin:3#" + MN2,
                   r"v_{Rd,c} = #CRd:3# \cdot #k:2# \cdot (100 \cdot #rho:4# \cdot #fck:0#)^{1/3} = #vRc0:3#" + MN2 + r" \;\Rightarrow\; v_{Rd,c} = #vRc:3#" + MN2,
                   {"wenn": "vEd <= vRc", "t": r"v_{Ed} = #vEd:3# \le v_{Rd,c} = #vRc:3# \quad\checkmark\ \text{Nachweis erfüllt}"},
                   {"wenn": "vEd > vRc", "t": r"v_{Ed} = #vEd:3# > v_{Rd,c} = #vRc:3# \quad\text{nicht erfüllt}"}],
     "pruefen": [{"id": "vRc", "label": "v_{Rd,c}", "einheit": "MN/m²"}],
     "werte": [{"id": "vmin", "expr": "0.035*Math.pow(k, 1.5)*Math.sqrt(fck)", "d": 3},
               {"id": "vRc0", "expr": "CRd*k*Math.cbrt(100*rho*fck)", "d": 3}, {"id": "vRc", "expr": "Math.max(vRc0, vmin)", "d": 3},
               {"id": "eta", "expr": "vEd/vRc", "d": 2}]},
    {"abschnitt": A_N, "seite": 306, "titel": "Erforderliche Längsbewehrung", "skript": "Skript Durchstanzen Teil 4, Folie 24",
     "frage": "Bestimme die Längsbewehrung, mit der der Nachweis ohne Durchstanzbewehrung gelingt, und wähle Stäbe Ø16.",
     "text": "Gleichung für $v_{Rd,c}$ nach $\\rho_l$ auflösen; gewählt wird ein Stababstand von Ø16, der mindestens $a_{s,erf}$ liefert.",
     "formel": [r"\rho_{l,erf} = \dfrac{1}{100\,f_{ck}}\left(\dfrac{v_{Ed}}{C_{Rd,c}\,k}\right)^3, \qquad a_{s,erf} = \rho_{l,erf} \cdot 100\,\mathrm{cm} \cdot d"],
     "einsetzen": [{"wenn": "vEd <= vRc", "t": r"\text{Nachweis bereits erfüllt – vorhandene Bewehrung } #asl:1#\,\mathrm{cm^2/m} \text{ genügt}"},
                   {"wenn": "vEd > vRc", "t": r"\rho_{l,erf} = \dfrac{1}{100 \cdot #fck:0#}\left(\dfrac{#vEd:3#}{#CRd:3# \cdot #k:2#}\right)^3 = #rhoe:4#"},
                   {"wenn": "vEd > vRc && rhoe <= rhomax", "t": r"a_{s,erf} = #rhoe:4# \cdot 100 \cdot #dcm:1# = #ase:1#\,\mathrm{cm^2/m} \;\Rightarrow\; \text{gewählt } \varnothing 16/#sG:1# = #asG:1#\,\mathrm{cm^2/m}"},
                   {"wenn": "vEd > vRc && rhoe > rhomax", "t": r"> \rho_{l,\max} = #rhomax:4# \;\Rightarrow\; \text{Durchstanzbewehrung oder dickere Platte erforderlich}"}],
     "notiz": "Im Buch heißt der Wert Δρ bzw. Δa_s, gemeint ist aber die gesamte erforderliche Bewehrung (18,2 cm²/m, gewählt Ø16/10 = 20 cm²/m).",
     "pruefen": [{"id": "ase", "label": "a_{s,erf}", "einheit": "cm²/m"}],
     "werte": [{"id": "rhoe", "expr": "Math.pow(vEd/(CRd*k), 3)/(100*fck)", "d": 4},
               {"id": "ase", "expr": "vEd > vRc ? rhoe*100*dcm : asl", "d": 1},
               {"id": "sG", "expr": "[25, 20, 15, 12.5, 10, 7.5].find(s => 201.1/s >= ase - 1e-9) || 7.5", "d": 1},
               {"id": "asG", "expr": "vEd > vRc ? 201.1/sG : asl", "d": 1}]},

    # ---------------- 7.5.6 / 7.5.7
    {"abschnitt": A_M, "seite": 306, "titel": "Mindestmoment", "skript": "Skript Durchstanzen Teil 4, Folie 25–26",
     "frage": "Bestimme das Mindestmoment an der Innenstütze und die zugehörige Bewehrung (Näherung mit $z = 0{,}9\\,d$).",
     "formel": [r"m_{Ed} = \eta \cdot V_{Ed} = 0{,}125 \cdot V_{Ed}, \qquad a_{s,erf} = \dfrac{m_{Ed}}{0{,}9\,d \cdot f_{yd}}"],
     "einsetzen": [r"m_{Ed} = 0{,}125 \cdot #VEd:0# = #mEd:1#\,\mathrm{kNm/m}",
                   r"a_{s,erf} = \dfrac{#mEdc:0#\,\mathrm{kNcm/m}}{0{,}9 \cdot #dcm:1#\,\mathrm{cm} \cdot 43{,}5\,\mathrm{kN/cm^2}} = #asm:1#\,\mathrm{cm^2/m}",
                   {"wenn": "asm <= asG", "t": r"\le #asG:1#\,\mathrm{cm^2/m} \text{ vorhanden} \;\Rightarrow\; \text{nicht maßgebend}"},
                   {"wenn": "asm > asG", "t": r"> #asG:1#\,\mathrm{cm^2/m} \text{ vorhanden} \;\Rightarrow\; \text{maßgebend – Bewehrung erhöhen}"}],
     "pruefen": [{"id": "mEd", "label": "m_{Ed}", "einheit": "kNm/m"}],
     "werte": [{"id": "mEd", "expr": "0.125*VEd", "d": 1}, {"id": "mEdc", "expr": "mEd*100", "d": 0}, {"id": "asm", "expr": "mEdc/(0.9*dcm*43.5)", "d": 1}]},
    {"abschnitt": A_K, "seite": 306, "titel": "Kollapsbewehrung", "skript": "Skript Durchstanzen Teil 4, Folie 27–28",
     "frage": "Bestimme die untere Kollapsbewehrung über der Stütze aus der charakteristischen Stützenkraft.",
     "text": "Sie verhindert nach einem Durchstanzen den fortschreitenden Einsturz; die Stäbe laufen in der unteren Lage durch die Stütze und werden außerhalb des Stanzkegels verankert.",
     "formel": [r"e_k = 25 \cdot h + g_{k2} + q_k, \qquad V_{Ek} = e_k \cdot A_{LE}, \qquad A_{s,erf} = \dfrac{V_{Ek}}{f_{yk}}"],
     "einsetzen": [rf"e_k = 25 \cdot #h:2# + #gk2:2# + #qk:2# = #ek:2#{kN2}, \qquad V_{{Ek}} = #ek:2# \cdot #ALE:2# = #VEk:0#\,\mathrm{{kN}}",
                   r"A_{s,erf} = \dfrac{#VEk:0#\,\mathrm{kN}}{50\,\mathrm{kN/cm^2}} = #AsK:2#\,\mathrm{cm^2} \;\Rightarrow\; \text{gewählt } #nK:0#\,\varnothing 16 = #AsKg:2#\,\mathrm{cm^2}"],
     "pruefen": [{"id": "AsK", "label": "A_{s,erf}", "einheit": "cm²"}],
     "werte": [{"id": "ek", "expr": "25*h + gk2 + qk", "d": 2}, {"id": "VEk", "expr": "ek*ALE", "d": 0}, {"id": "AsK", "expr": "VEk/50", "d": 2},
               {"id": "nK", "expr": "Math.max(2, Math.ceil(AsK/2.011 - 1e-9))", "d": 0}, {"id": "AsKg", "expr": "nK*2.011", "d": 2}]},
]

BEISPIEL = {
    "id": "durchstanzen",
    "titel": "Innenstütze ohne Durchstanzbewehrung",
    "untertitel": "Rundschnitt, Lasterhöhungsfaktor β, Nachweis v_Ed ≤ v_Rd,c, Mindestmoment, Kollapsbewehrung",
    "quelle": "Finckh: Stahlbetonkonstruktion",
    "auflage": "Springer Vieweg 2023",
    "abschnitt": "Abschn. 7.5, S. 300–307",
    "kap": "7.5",
    "system": "durchstanzen",
    "abb2": "Lasterhöhungsfaktor: Sektorbeanspruchung und Vergleich der Verfahren",
    "aufgabe": ("Flachdecke einer offenen Lagerhalle (C30/37, XC3), $h = 30\\,\\mathrm{cm}$, Stützenraster 4,00 m in $x$ und 5,50 m in $y$, Rechteckstützen 30 × 40 cm. "
                "Für die maßgebende Innenstütze S-B-2 wird der Durchstanznachweis ohne Durchstanzbewehrung geführt: Lasteinzugsfläche und Stützenkraft, "
                "kritischer Rundschnitt, Lasterhöhungsfaktor nach drei Verfahren, Durchstanzwiderstand, erforderliche Längsbewehrung, Mindestmoment und Kollapsbewehrung. "
                "Aus der Biegebemessung liegen über der Stütze 9 cm²/m kreuzweise."),
    "fest": [["Beton", "C30/37, XC3"], ["Bewehrung", "B500, Ø16 kreuzweise"], ["Stütze", "Innenstütze S-B-2"], ["System", "ausgesteift, 4 × 3 Felder"]],
    "eingaben": [
        {"id": "beton", "label": "Betonfestigkeitsklasse", "typ": "auswahl", "wert": "C30/37", "werte": ["C25/30", "C30/37", "C35/45", "C40/50", "C45/55"]},
        {"id": "xk", "label": "Expositionsklasse", "typ": "auswahl", "wert": "XC3", "werte": ["XC1", "XC2", "XC3", "XC4"]},
        {"id": "h", "label": "Deckendicke $h$", "einheit": "m", "wert": 0.30, "step": 0.01, "d": 2},
        {"id": "a", "label": "Stützenseite $a$", "einheit": "m", "wert": 0.30, "step": 0.01, "d": 2},
        {"id": "b", "label": "Stützenseite $b$", "einheit": "m", "wert": 0.40, "step": 0.01, "d": 2},
        {"id": "lx", "label": "Stützweite $l_x$", "einheit": "m", "wert": 4.0, "step": 0.05, "d": 2},
        {"id": "ly", "label": "Stützweite $l_y$", "einheit": "m", "wert": 5.5, "step": 0.05, "d": 2},
        {"id": "gk2", "label": "Ausbaulast $g_{k2}$", "einheit": "kN/m²", "wert": 0.5, "step": 0.05, "d": 2},
        {"id": "qk", "label": "Verkehrslast $q_k$", "einheit": "kN/m²", "wert": 5.0, "step": 0.1, "d": 2},
        {"id": "asl", "label": "Obere Bewehrung $a_s$", "einheit": "cm²/m", "wert": 9.0, "step": 0.1, "d": 1},
    ],
    "konstanten": {},
    "ergebnisse": [
        {"titel": "Stützenkraft", "wert": "VEd", "d": 0, "einheit": "kN", "sub": "$A_{LE} = #ALE:2#\\,\\mathrm{m^2}$"},
        {"titel": "Kritischer Rundschnitt", "wert": "u1", "d": 2, "einheit": "m", "sub": "$d = #dcm:1#\\,\\mathrm{cm}$"},
        {"titel": "Lasterhöhungsfaktor", "wert": "beta", "d": 3, "einheit": "", "sub": "Sektoren: $#bS:2#$"},
        {"titel": "Durchstanznachweis", "wert": "eta", "d": 2, "eta": "eta", "einheit": "", "sub": "$v_{Ed} = #vEd:3#$, $v_{Rd,c} = #vRc:3#\\,\\mathrm{MN/m^2}$"},
        {"titel": "Obere Bewehrung", "wert": "asG", "d": 1, "einheit": "cm²/m", "sub": "erforderlich $#ase:1#\\,\\mathrm{cm^2/m}$"},
    ],
    "schritte": SCHRITTE,
    "einheiten": {},
}


def main():
    d = json.loads(ZIEL.read_text(encoding="utf-8"))
    d["buchbeispiele"] = {"quelle": BEISPIEL["quelle"], "auflage": BEISPIEL["auflage"], "beispiele": [BEISPIEL]}
    ZIEL.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Buchbeispiel Durchstanzen: {len(SCHRITTE)} Schritte")


if __name__ == "__main__":
    main()

"""Durchstanzen, Skript Teil 2 „Einwirkungen, Lastexzentrizität und Lasterhöhungsfaktor β“ –
ergänzt Quiz, Karteikarten, Formeln, Paare, Mindmap und Übungsaufgaben in content/03_durchstanzen.json.

Quelle: Vorlesungsskript Betonbau IV, Durchstanzen Teil 2 (nach Finckh, Stahlbetonkonstruktion, Abschn. 7.4.4,
S. 292–298; DIN EN 1992-1-1 mit NA). Folien wie im Skript; Texte eigene Formulierungen.
Läuft nach durchstanzen_teil1.py.
"""
import json
from pathlib import Path

ZIEL = Path(__file__).resolve().parent.parent / "content" / "03_durchstanzen.json"
T = "2"
TEIL = {"id": "2", "titel": "Teil 2 · Einwirkung und Lasterhöhungsfaktor β", "quelle": "Skript Durchstanzen Teil 2"}

KARTEN = [
    ("2–3", "Warum ist die Schubbeanspruchung am Rundschnitt ungleichmäßig?",
     "Bei ausmittiger Lasteinleitung wirkt neben der Querkraft $V_{Ed}$ ein Moment $M_{Ed}$. Es erhöht die Beanspruchung auf der einen Seite des Rundschnitts und verringert sie auf der anderen."),
    ("4", "Einwirkung aus Querkraft und Moment",
     "$v_{Ed} = \\dfrac{V_{Ed}}{u_1\\,d} + \\dfrac{M_{Ed}}{W}$ – analog zu Biegung mit Normalkraft am Kreisring. $W$ ist das Widerstandsmoment des Rundschnitts."),
    ("5", "Vereinfachung mit dem Lasterhöhungsfaktor",
     "Für übliche ausgesteifte Hochbauten: $v_{Ed} = \\beta\\,V_{Ed}/(u_1\\,d)$. Der Faktor $\\beta \\ge 1$ hebt den Mittelwert auf die maßgebende örtliche Spitze."),
    ("6", "Herleitung von β",
     "$v_{Ed} = v_{Ed,V} + v_{Ed,M,\\max} = v_{Ed,V}\\,(1 + v_{Ed,M,\\max}/v_{Ed,V}) = \\beta\\,v_{Ed,V}$, also $\\beta = 1 + v_{Ed,M,\\max}/v_{Ed,V}$."),
    ("7", "Vier Verfahren für β",
     "1. Konstante Faktoren (regelmäßige, ausgesteifte Systeme). 2. Sektorenmethode über Lasteinzugsflächen. 3. Vollplastische Schubspannungsverteilung. 4. Genauere Gleichungen für runde bzw. rechteckige Innenstützen."),
    ("8", "Voraussetzungen konstanter Faktoren",
     "Ausgesteiftes Tragwerk, annähernd gleiche Spannweiten $0{,}8 \\le l_1/l_2 \\le 1{,}25$ und $0{,}8 \\le l_x/l_y \\le 1{,}25$, Randstützen mit kleiner Ausmitte $e/c < 1{,}2$, nur Gleichlasten."),
    ("9", "Konstante Faktoren nach Stützenlage",
     "Innenstütze $\\beta = 1{,}10$; Randstütze $1{,}40$; Eckstütze $1{,}50$; Wandende $1{,}35$; Wandecke $1{,}20$."),
    ("10", "Bewertung der konstanten Faktoren",
     "Schnell und einfach, aber die Voraussetzungen müssen geprüft werden – bei unregelmäßigen Stützweiten oder abweichender Belastung sind sie in der Praxis oft nicht erfüllt."),
    ("11–12", "Grundidee der Sektorenmethode",
     "Die Lasteinzugsfläche $A_{LE}$ (begrenzt durch die Lastscheiden $V_{Ed} = 0$) wird in Sektoren $A_i$ zerlegt, jedem Sektor ein Teilumfang $u_i$ zugeordnet. Möglichst 3–4 Sektoren je Quadrant; maßgebend ist der Sektor mit der größten bezogenen Querkraft."),
    ("13", "Sektorenmethode: Formeln",
     "$V_{Ed} = e_d\\,A_{LE}$, $v_{Ed,i} = e_d\\,A_i/(u_i\\,d)$, $v_{Ed,m} = V_{Ed}/(u_1\\,d)$ und $\\beta = \\max_i (v_{Ed,i}/v_{Ed,m})$."),
    ("14–16", "Sektorenmethode an der regelmäßigen Innenstütze",
     "16 Sektoren à 22,5°. Im quadratischen Quadranten: $A_1 + A_4 = l^2 \\tan 22{,}5°$, $A_2 = A_3 = l^2\\,(1 - \\tan 22{,}5°)/2$. Damit $\\beta = 2\\,(1 - \\tan 22{,}5°) \\approx 1{,}17$ – etwas mehr als der konstante Wert 1,10."),
    ("17", "Vollplastische Schubspannungsverteilung",
     "Für einachsige Ausmitte: $\\beta = 1 + k\\,\\dfrac{M_{Ed}}{V_{Ed}}\\,\\dfrac{u_1}{W_1} \\ge 1{,}10$. Nur der Anteil $k\\,M_{Ed}$ erzeugt zusätzliche Schubspannungen."),
    ("18", "Beiwert k",
     "Abhängig vom Seitenverhältnis der Stütze $c_1/c_2$ ($c_1$ parallel zur Ausmitte): $\\le 0{,}5 \\to 0{,}45$; $1{,}0 \\to 0{,}60$; $2{,}0 \\to 0{,}70$; $\\ge 3{,}0 \\to 0{,}80$."),
    ("19–20", "Bedeutung von k und W₁",
     "$k\\,M_{Ed}$ geht über Schub in die Stütze, $(1 - k)\\,M_{Ed}$ über Biegung und Torsion. $W_1 = \\int_0^{u_1} e\\,\\mathrm{d}l$ ist das vollplastische Widerstandsmoment des Rundschnitts ($e$: Abstand des Umfangselements von der Schwerachse)."),
    ("21", "Genaueres Verfahren: runde Innenstütze",
     "$\\beta = 1 + 0{,}6\\,\\pi\\,\\dfrac{e}{D + 4d} \\ge 1{,}10$ mit der resultierenden Ausmitte $e = \\sqrt{e_x^2 + e_y^2}$ – bei Kreisstützen spielt die Richtung keine Rolle."),
    ("22–23", "Genaueres Verfahren: rechteckige Innenstütze",
     "Bei zweiachsiger Ausmitte: $\\beta = 1 + 1{,}8\\,\\sqrt{(e_y/b_z)^2 + (e_z/b_y)^2} \\ge 1{,}10$. $b_y$, $b_z$ sind die Abmessungen des kritischen Rundschnitts (Stützenseite + $4d$)."),
    ("24", "Vergleich der Verfahren",
     "Konstante Faktoren: schnell, enge Grenzen. Sektorenmethode: tatsächliche Lasteinzugsfläche. Plastischer Ansatz: Moment und Widerstandsmoment. Genauere Formeln: speziell für runde und rechteckige Innenstützen."),
]

FORMELN = [
    {"name": "Einwirkung aus V und M", "f": "v_{Ed} = \\dfrac{V_{Ed}}{u_1\\,d} + \\dfrac{M_{Ed}}{W}", "e": "exzentrische Lasteinleitung", "folie": "4"},
    {"name": "Einwirkung mit Lasterhöhungsfaktor", "f": "v_{Ed} = \\dfrac{\\beta\\,V_{Ed}}{u_1\\,d}", "e": "übliche ausgesteifte Hochbauten", "folie": "5"},
    {"name": "Definition von β", "f": "\\beta = 1 + \\dfrac{v_{Ed,M,\\max}}{v_{Ed,V}}", "e": "Spitze aus Moment bezogen auf den Mittelwert", "folie": "6"},
    {"name": "Konstante Faktoren", "f": "\\beta = 1{,}10 \\ /\\ 1{,}40 \\ /\\ 1{,}50 \\ /\\ 1{,}35 \\ /\\ 1{,}20", "e": "Innen / Rand / Ecke / Wandende / Wandecke", "folie": "9"},
    {"name": "Sektorenmethode", "f": "\\beta = \\max_i \\dfrac{v_{Ed,i}}{v_{Ed,m}}, \\quad v_{Ed,i} = \\dfrac{e_d\\,A_i}{u_i\\,d}, \\quad v_{Ed,m} = \\dfrac{V_{Ed}}{u_1\\,d}", "e": "$V_{Ed} = e_d\\,A_{LE}$", "folie": "13"},
    {"name": "Regelmäßige Innenstütze (Sektoren)", "f": "\\beta = 2\\,(1 - \\tan 22{,}5°) \\approx 1{,}17", "e": "quadratische Einzugsfläche, 16 Sektoren", "folie": "16"},
    {"name": "Vollplastische Verteilung", "f": "\\beta = 1 + k\\,\\dfrac{M_{Ed}}{V_{Ed}}\\,\\dfrac{u_1}{W_1} \\ge 1{,}10", "e": "$W_1 = \\int_0^{u_1} e\\,\\mathrm{d}l$, $k$ nach $c_1/c_2$", "folie": "17–19"},
    {"name": "Runde Innenstütze", "f": "\\beta = 1 + 0{,}6\\,\\pi\\,\\dfrac{e}{D + 4d} \\ge 1{,}10", "e": "$e = \\sqrt{e_x^2 + e_y^2}$", "folie": "21"},
    {"name": "Rechteckige Innenstütze", "f": "\\beta = 1 + 1{,}8\\,\\sqrt{\\left(\\dfrac{e_y}{b_z}\\right)^2 + \\left(\\dfrac{e_z}{b_y}\\right)^2} \\ge 1{,}10", "e": "$b_y$, $b_z$: Maße des Rundschnitts", "folie": "22–23"},
]

PAARE = [
    ("$\\beta = 1{,}10$", "Innenstütze, konstanter Faktor", "9"),
    ("$\\beta = 1{,}40$", "Randstütze, konstanter Faktor", "9"),
    ("$\\beta = 1{,}50$", "Eckstütze, konstanter Faktor", "9"),
    ("$\\beta = 1{,}35$", "Wandende", "9"),
    ("$\\beta = 1{,}20$", "Wandecke", "9"),
    ("$e/c < 1{,}2$", "Randstützen mit geringer Ausmitte", "8"),
    ("$2\\,(1 - \\tan 22{,}5°)$", "Sektorenmethode an regelmäßiger Innenstütze", "16"),
    ("$k = 0{,}60$", "quadratische Stütze, $c_1/c_2 = 1$", "18"),
    ("$(1 - k)\\,M_{Ed}$", "Anteil über Biegung und Torsion", "19"),
    ("$\\sqrt{e_x^2 + e_y^2}$", "resultierende Ausmitte der Rundstütze", "21"),
]

MINDMAP = {"t": "Teil 2 · Lasterhöhungsfaktor β", "folie": "2–25", "c": [
    {"t": "Einwirkung", "folie": "3–6", "c": [{"t": "$v_{Ed} = V/(u_1 d) + M/W$"}, {"t": "$v_{Ed} = \\beta V_{Ed}/(u_1 d)$"}, {"t": "$\\beta = 1 + v_M/v_V$"}]},
    {"t": "Konstante Faktoren", "folie": "8–10", "c": [{"t": "Innen 1,10 · Rand 1,40 · Ecke 1,50"}, {"t": "Wandende 1,35 · Wandecke 1,20"},
                                                       {"t": "nur regelmäßig, ausgesteift, Gleichlast"}]},
    {"t": "Sektorenmethode", "folie": "11–16", "c": [{"t": "$A_{LE}$ in Sektoren $A_i$"}, {"t": "$\\beta = \\max v_i/v_m$"}, {"t": "regelmäßig: 1,17"}]},
    {"t": "Plastisch", "folie": "17–20", "c": [{"t": "$1 + k\\,(M/V)(u_1/W_1)$"}, {"t": "$k$ = 0,45 … 0,80"}]},
    {"t": "Genauer (innen)", "folie": "21–23", "c": [{"t": "rund: $1 + 0{,}6\\pi\\,e/(D + 4d)$"}, {"t": "rechteckig: $1 + 1{,}8\\sqrt{\\dots}$"}, {"t": "immer $\\ge 1{,}10$"}]},
]}


def q(d, folie, f, r, leicht, mittel, schwer, tipp, erkl):
    return {"d": d, "teil": T, "folie": folie, "f": f, "r": r,
            "falsch": {k: v for k, v in (("leicht", leicht), ("mittel", mittel), ("schwer", schwer)) if v}, "tipp": tipp, "erkl": erkl}


QUIZ = [
    q(1, "5", "Wie lautet die Einwirkung am Rundschnitt mit Lasterhöhungsfaktor?", "$v_{Ed} = \\beta\\,V_{Ed}/(u_1\\,d)$",
      ["$v_{Ed} = V_{Ed} \\cdot u_1 \\cdot d$"], ["$v_{Ed} = V_{Ed}/(\\beta\\,u_1\\,d)$", "$v_{Ed} = \\beta\\,V_{Ed}/u_0$"], ["$v_{Ed} = \\beta\\,V_{Ed}/(u_0\\,d)$", "$v_{Ed} = V_{Ed}/(u_1\\,h)$"],
      "Querkraft je Länge und Nutzhöhe, erhöht.", "$\\beta$ erhöht die mittlere Beanspruchung $V_{Ed}/(u_1\\,d)$ auf den maßgebenden Wert."),
    q(1, "9", "Welcher konstante Faktor gilt für eine Innenstütze?", "$\\beta = 1{,}10$",
      ["$\\beta = 2{,}0$"], ["$\\beta = 1{,}40$", "$\\beta = 1{,}50$"], ["$\\beta = 1{,}20$", "$\\beta = 1{,}35$"],
      "Der kleinste Wert.", "Innenstützen in regelmäßigen Systemen: $\\beta = 1{,}10$."),
    q(1, "9", "Welcher konstante Faktor gilt für eine Eckstütze?", "$\\beta = 1{,}50$",
      ["$\\beta = 1{,}00$"], ["$\\beta = 1{,}10$", "$\\beta = 1{,}40$"], ["$\\beta = 1{,}35$", "$\\beta = 1{,}20$"],
      "Der größte Wert.", "Eckstütze 1,50, Randstütze 1,40, Innenstütze 1,10."),
    q(1, "7", "Wodurch entsteht eine ungleichmäßige Schubbeanspruchung am Rundschnitt?", "Durch ein Moment aus ausmittiger Lasteinleitung",
      ["Durch Schwinden"], ["Durch eine zu große Betondeckung", "Durch die Höhe der Stütze"], ["Durch die Längsbewehrung allein", "Durch Temperaturänderungen der Decke"],
      "Exzentrizität.", "Ein Moment $M_{Ed}$ überlagert sich der Querkraft – auf einer Seite des Rundschnitts steigt die Beanspruchung."),
    q(2, "8", "Welche Voraussetzung gilt NICHT für konstante Faktoren?", "Einzellasten auf der Decke sind erlaubt",
      [], ["Ausgesteiftes Tragwerk", "$0{,}8 \\le l_x/l_y \\le 1{,}25$"], ["Randstützen mit $e/c < 1{,}2$", "$0{,}8 \\le l_1/l_2 \\le 1{,}25$"],
      "Welche Last ist vorausgesetzt?", "Konstante Faktoren gelten nur für Gleichlasten – Einzellasten schließen sie aus."),
    q(2, "11", "Wodurch wird die Lasteinzugsfläche bei der Sektorenmethode begrenzt?", "Durch die Lastscheiden mit $V_{Ed} = 0$",
      [], ["Durch die Stützenachsen", "Durch den Rundschnitt $u_1$"], ["Durch die Momentennullpunkte", "Durch die Gurtstreifen"],
      "Querkraft-Nulldurchgänge.", "Die Lasteinzugsfläche reicht bis zu den Linien, an denen die Querkraft null ist."),
    q(2, "13", "Wie wird β bei der Sektorenmethode bestimmt?", "Größte Sektorbeanspruchung durch Mittelwert",
      [], ["Mittelwert durch kleinste Sektorbeanspruchung", "Summe aller Sektoren"], ["Größte Sektorfläche durch $A_{LE}$", "Konstant 1,10"],
      "$\\max_i$.", "$\\beta = \\max_i (v_{Ed,i}/v_{Ed,m})$."),
    q(2, "16", "Welches β liefert die Sektorenmethode an einer regelmäßigen Innenstütze?", "$\\approx 1{,}17$",
      [], ["$\\approx 1{,}10$", "$\\approx 1{,}50$"], ["$\\approx 1{,}05$", "$\\approx 1{,}40$"],
      "$2\\,(1 - \\tan 22{,}5°)$.", "$2\\,(1 - 0{,}414) = 1{,}17$ – etwas über dem konstanten Wert 1,10."),
    q(2, "11", "Wie viele Sektoren sollten je Quadrant mindestens gewählt werden?", "Drei bis vier",
      [], ["Einer je Quadrant", "Zwanzig"], ["Zwei", "Acht bis zehn"],
      "Nach Vorlage.", "Empfohlen sind 3–4 Sektoren je Quadrant."),
    q(2, "18", "Welcher Beiwert $k$ gilt für eine quadratische Stütze?", "$k = 0{,}60$",
      [], ["$k = 0{,}45$", "$k = 0{,}80$"], ["$k = 0{,}70$", "$k = 1{,}00$"],
      "$c_1/c_2 = 1$.", "Tabelle: $c_1/c_2 = 1{,}0 \\to k = 0{,}60$."),
    q(2, "21", "Wie wird die Ausmitte bei einer runden Innenstütze angesetzt?", "Resultierend: $e = \\sqrt{e_x^2 + e_y^2}$",
      [], ["Nur die größere der beiden Ausmitten", "Die Summe $e_x + e_y$"], ["Nur die Ausmitte in $x$-Richtung", "Mittelwert $(e_x + e_y)/2$ der Ausmitten"],
      "Rotationssymmetrie.", "Bei Kreisstützen zählt nur der Betrag des resultierenden Momentenvektors."),
    q(3, "19", "Was passiert mit dem Anteil $(1 - k)\\,M_{Ed}$?", "Er geht über Biegung und Torsion in die Stütze",
      [], ["Er erzeugt zusätzliche Schubspannungen", "Er wird vernachlässigt, weil er null ist"], ["Er erhöht $u_1$", "Er wird über die Kollapsbewehrung abgetragen"],
      "Nur $k\\,M$ erzeugt Schub.", "Nur $k\\,M_{Ed}$ wirkt als Schub am Rundschnitt; der Rest läuft über Biegung und Torsion."),
    q(3, "22–23", "Was sind $b_y$ und $b_z$ in der Formel für rechteckige Innenstützen?", "Abmessungen des kritischen Rundschnitts",
      [], ["Abmessungen der Stütze", "Feldweiten"], ["Gurtstreifenbreiten", "Breiten der Lasteinzugsfläche"],
      "Abb. 17.", "$b_y$ und $b_z$ sind die Außenmaße des Rundschnitts, also Stützenseite plus $4d$."),
    q(3, "21–22", "Welche Untergrenze gilt bei den genaueren Formeln für β?", "$\\beta \\ge 1{,}10$",
      [], ["$\\beta \\ge 1{,}00$", "$\\beta \\ge 1{,}50$"], ["$\\beta \\ge 1{,}17$", "keine"],
      "Wie der konstante Innenwert.", "Rund-, Rechteck- und plastischer Ansatz: jeweils mindestens 1,10."),
    q(3, "10", "Warum sind konstante Faktoren in der Praxis oft nicht anwendbar?", "Die Spannweiten sind meist zu unregelmäßig",
      [], ["Sie sind zu ungenau für Innenstützen", "Sie gelten nur für Fundamente"], ["Sie erfordern FEM", "Sie gelten nur für Rundstützen"],
      "Voraussetzungen.", "Die Bedingungen (regelmäßige Spannweiten, Gleichlast, ausgesteift) sind oft nicht eingehalten."),
]

# ---------------------------------------------------------------- Übungsaufgaben
AUFGABEN = [
    {"titel": "Einwirkung mit konstantem Faktor", "teil": T,
     "text": "Eine #lage# einer regelmäßigen, ausgesteiften Flachdecke ($l_x/l_y$ innerhalb $0{,}8 \\dots 1{,}25$, Gleichlast) erhält $V_{Ed} = #V:0#\\,\\mathrm{kN}$. Der kritische Rundschnitt ist $u_1 = #u1:2#\\,\\mathrm{m}$, die mittlere Nutzhöhe $d = #d:0#\\,\\mathrm{mm}$. Bestimmen Sie $\\beta$ und $v_{Ed}$.",
     "params": {"art": {"werte": [0, 1, 2]}, "V": {"min": 250, "max": 900, "step": 10}, "u1": {"min": 2.0, "max": 5.0, "step": 0.05}, "d": {"min": 180, "max": 300, "step": 5}},
     "schritte": [
         {"titel": "Konstanter Faktor", "folie": "9", "text": "Innenstütze 1,10 – Randstütze 1,40 – Eckstütze 1,50.",
          "formel": ["\\beta = \\beta(\\text{Stützenlage})"], "einsetzen": [r"\text{#lage#: } \beta = #b:2#"],
          "werte": [{"id": "lage", "expr": "['Innenstütze', 'Randstütze', 'Eckstütze'][art]"}, {"id": "b", "expr": "[1.10, 1.40, 1.50][art]", "d": 2, "frage": True, "label": "\\beta", "einheit": "–"}]},
         {"titel": "Mittlere Beanspruchung", "folie": "4–5", "formel": ["v_{Ed,V} = \\dfrac{V_{Ed}}{u_1\\,d}"],
          "einsetzen": [r"v_{Ed,V} = \dfrac{#VMN:3#\,\mathrm{MN}}{#u1:2#\,\mathrm{m} \cdot #dm:3#\,\mathrm{m}} = #vV:3#\,\mathrm{MN/m^2}"],
          "werte": [{"id": "VMN", "expr": "V/1000", "d": 3}, {"id": "dm", "expr": "d/1000", "d": 3}, {"id": "vV", "expr": "VMN/(u1*dm)", "d": 3, "frage": True, "label": "v_{Ed,V}", "einheit": "MN/m²"}]},
         {"titel": "Maßgebende Einwirkung", "folie": "5", "formel": ["v_{Ed} = \\beta \\cdot v_{Ed,V}"],
          "einsetzen": [r"v_{Ed} = #b:2# \cdot #vV:3# = #vEd:3#\,\mathrm{MN/m^2}"],
          "werte": [{"id": "vEd", "expr": "b*vV", "d": 3, "frage": True, "label": "v_{Ed}", "einheit": "MN/m²"}]},
     ]},
    {"titel": "β an einer runden Innenstütze", "teil": T,
     "text": "Eine runde Innenstütze ($D = #D:0#\\,\\mathrm{cm}$) einer Flachdecke mit $d = #d:0#\\,\\mathrm{mm}$ wird mit den Ausmitten $e_x = #ex:1#\\,\\mathrm{cm}$ und $e_y = #ey:1#\\,\\mathrm{cm}$ belastet. Bestimmen Sie $\\beta$ nach dem genaueren Verfahren.",
     "params": {"D": {"werte": [30, 35, 40, 45, 50, 60]}, "d": {"min": 180, "max": 300, "step": 5}, "ex": {"min": 0, "max": 25, "step": 0.5}, "ey": {"min": 0, "max": 25, "step": 0.5}},
     "schritte": [
         {"titel": "Resultierende Ausmitte", "folie": "21", "formel": ["e = \\sqrt{e_x^2 + e_y^2}"],
          "einsetzen": [r"e = \sqrt{#ex:1#^2 + #ey:1#^2} = #e:2#\,\mathrm{cm}"],
          "werte": [{"id": "e", "expr": "Math.hypot(ex, ey)", "d": 2, "frage": True, "label": "e", "einheit": "cm"}]},
         {"titel": "Lasterhöhungsfaktor", "folie": "21", "formel": ["\\beta = 1 + 0{,}6\\,\\pi\\,\\dfrac{e}{D + 4d} \\ge 1{,}10"],
          "einsetzen": [r"\beta = 1 + 0{,}6\pi \cdot \dfrac{#e:2#}{#D:0# + 4 \cdot #dcm:1#} = #b0:3#",
                        {"wenn": "b0 < 1.1", "t": r"\quad < 1{,}10 \;\Rightarrow\; \beta = 1{,}10"},
                        {"wenn": "b0 >= 1.1", "t": r"\quad \ge 1{,}10 \;\checkmark"}],
          "werte": [{"id": "dcm", "expr": "d/10", "d": 1}, {"id": "b0", "expr": "1 + 0.6*Math.PI*e/(D + 4*dcm)", "d": 3},
                    {"id": "b", "expr": "Math.max(1.1, b0)", "d": 3, "frage": True, "label": "\\beta", "einheit": "–"}]},
     ]},
    {"titel": "β an einer rechteckigen Innenstütze", "teil": T,
     "text": "Eine rechteckige Innenstütze $c_y/c_z = #cy:0#/#cz:0#\\,\\mathrm{cm}$ ($c_y$ in $y$-, $c_z$ in $z$-Richtung) trägt eine Decke mit $d = #d:0#\\,\\mathrm{mm}$. Der Schwerpunkt der Lasteinzugsfläche liegt um $e_y = #ey:1#\\,\\mathrm{cm}$ und $e_z = #ez:1#\\,\\mathrm{cm}$ neben der Stützenmitte. Bestimmen Sie die Rundschnittmaße und $\\beta$.",
     "params": {"cy": {"werte": [30, 35, 40, 50]}, "cz": {"werte": [30, 40, 50, 60]}, "d": {"min": 180, "max": 300, "step": 5}, "ey": {"min": 0, "max": 30, "step": 0.5}, "ez": {"min": 0, "max": 30, "step": 0.5}},
     "schritte": [
         {"titel": "Abmessungen des Rundschnitts", "folie": "23", "text": "Stützenseite plus zweimal $2d$.", "formel": ["b_y = c_y + 4d, \\qquad b_z = c_z + 4d"],
          "einsetzen": [r"b_y = #cy:0# + 4 \cdot #dcm:1# = #by:1#\,\mathrm{cm}, \qquad b_z = #cz:0# + 4 \cdot #dcm:1# = #bz:1#\,\mathrm{cm}"],
          "werte": [{"id": "dcm", "expr": "d/10", "d": 1}, {"id": "by", "expr": "cy + 4*dcm", "d": 1, "frage": True, "label": "b_y", "einheit": "cm"},
                    {"id": "bz", "expr": "cz + 4*dcm", "d": 1}]},
         {"titel": "Lasterhöhungsfaktor", "folie": "22", "formel": ["\\beta = 1 + 1{,}8\\,\\sqrt{\\left(\\dfrac{e_y}{b_z}\\right)^2 + \\left(\\dfrac{e_z}{b_y}\\right)^2} \\ge 1{,}10"],
          "einsetzen": [r"\beta = 1 + 1{,}8 \cdot \sqrt{\left(\dfrac{#ey:1#}{#bz:1#}\right)^2 + \left(\dfrac{#ez:1#}{#by:1#}\right)^2} = #b0:3#",
                        {"wenn": "b0 < 1.1", "t": r"\quad < 1{,}10 \;\Rightarrow\; \beta = 1{,}10"},
                        {"wenn": "b0 >= 1.1", "t": r"\quad \ge 1{,}10 \;\checkmark"}],
          "werte": [{"id": "b0", "expr": "1 + 1.8*Math.sqrt(Math.pow(ey/bz, 2) + Math.pow(ez/by, 2))", "d": 3},
                    {"id": "b", "expr": "Math.max(1.1, b0)", "d": 3, "frage": True, "label": "\\beta", "einheit": "–"}]},
     ]},
    {"titel": "Vollplastischer Ansatz an einer Rechteckstütze", "teil": T,
     "text": "An einer rechteckigen Innenstütze $c_1/c_2 = #c1:0#/#c2:0#\\,\\mathrm{cm}$ ($c_1$ parallel zur Ausmitte) wirken $V_{Ed} = #V:0#\\,\\mathrm{kN}$ und $M_{Ed} = #M:0#\\,\\mathrm{kNm}$; $d = #d:0#\\,\\mathrm{mm}$. Das vollplastische Widerstandsmoment des Rundschnitts einer Rechteckstütze ist $W_1 = c_1^2/2 + c_1 c_2 + 4 c_2 d + 16 d^2 + 2\\pi d c_1$. Bestimmen Sie $k$ (linear interpoliert), $u_1$, $W_1$ und $\\beta$.",
     "params": {"c1": {"werte": [30, 40, 50, 60]}, "c2": {"werte": [30, 40, 50, 60]}, "V": {"min": 300, "max": 900, "step": 10}, "M": {"min": 10, "max": 90, "step": 5}, "d": {"min": 180, "max": 300, "step": 5}},
     "schritte": [
         {"titel": "Beiwert k", "folie": "18", "text": "Tabelle: ≤ 0,5 → 0,45; 1,0 → 0,60; 2,0 → 0,70; ≥ 3,0 → 0,80; dazwischen linear.",
          "formel": ["k = k\\left(c_1/c_2\\right)"], "einsetzen": [r"\dfrac{c_1}{c_2} = \dfrac{#c1:0#}{#c2:0#} = #r:2# \;\Rightarrow\; k = #k:3#"],
          "werte": [{"id": "r", "expr": "c1/c2", "d": 2},
                    {"id": "k", "expr": "r <= 0.5 ? 0.45 : r <= 1 ? 0.45 + (r - 0.5)*0.3 : r <= 2 ? 0.6 + (r - 1)*0.1 : r <= 3 ? 0.7 + (r - 2)*0.1 : 0.8", "d": 3, "frage": True, "label": "k", "einheit": "–"}]},
         {"titel": "Rundschnitt und Widerstandsmoment", "folie": "18–19", "formel": ["u_1 = 2\\,(c_1 + c_2) + 4\\pi d, \\qquad W_1 = \\tfrac{c_1^2}{2} + c_1 c_2 + 4 c_2 d + 16 d^2 + 2\\pi d c_1"],
          "einsetzen": [r"u_1 = 2 \cdot (#c1:0# + #c2:0#) + 4\pi \cdot #dcm:1# = #u1:1#\,\mathrm{cm}",
                        r"W_1 = \tfrac{#c1:0#^2}{2} + #c1:0# \cdot #c2:0# + 4 \cdot #c2:0# \cdot #dcm:1# + 16 \cdot #dcm:1#^2 + 2\pi \cdot #dcm:1# \cdot #c1:0# = #W1:0#\,\mathrm{cm^2}"],
          "werte": [{"id": "dcm", "expr": "d/10", "d": 1}, {"id": "u1", "expr": "2*(c1 + c2) + 4*Math.PI*dcm", "d": 1, "frage": True, "label": "u_1", "einheit": "cm"},
                    {"id": "W1", "expr": "c1*c1/2 + c1*c2 + 4*c2*dcm + 16*dcm*dcm + 2*Math.PI*dcm*c1", "d": 0, "frage": True, "label": "W_1", "einheit": "cm²"}]},
         {"titel": "Lasterhöhungsfaktor", "folie": "17", "text": "$M_{Ed}/V_{Ed}$ in cm einsetzen, damit die Einheiten zu $u_1/W_1$ in 1/cm passen.",
          "formel": ["\\beta = 1 + k\\,\\dfrac{M_{Ed}}{V_{Ed}}\\,\\dfrac{u_1}{W_1} \\ge 1{,}10"],
          "einsetzen": [r"\dfrac{M_{Ed}}{V_{Ed}} = \dfrac{#M:0#\,\mathrm{kNm}}{#V:0#\,\mathrm{kN}} = #eM:2#\,\mathrm{cm}",
                        r"\beta = 1 + #k:3# \cdot #eM:2# \cdot \dfrac{#u1:1#}{#W1:0#} = #b0:3#",
                        {"wenn": "b0 < 1.1", "t": r"\quad < 1{,}10 \;\Rightarrow\; \beta = 1{,}10"},
                        {"wenn": "b0 >= 1.1", "t": r"\quad \ge 1{,}10 \;\checkmark"}],
          "werte": [{"id": "eM", "expr": "M/V*100", "d": 2}, {"id": "b0", "expr": "1 + k*eM*u1/W1", "d": 3},
                    {"id": "b", "expr": "Math.max(1.1, b0)", "d": 3, "frage": True, "label": "\\beta", "einheit": "–"}]},
     ]},
]


def main():
    d = json.loads(ZIEL.read_text(encoding="utf-8"))
    alt = lambda L: [x for x in L if x.get("teil") != T]
    d["teile"] = [x for x in d.get("teile", []) if x["id"] != T] + [TEIL]
    d["karten"] = alt(d.get("karten", [])) + [{"v": v, "r": r, "folie": f, "teil": T} for f, v, r in KARTEN]
    d["formeln"] = alt(d.get("formeln", [])) + [{**x, "teil": T} for x in FORMELN]
    d["paare"] = alt(d.get("paare", [])) + [{"a": a, "b": b, "folie": f, "teil": T} for a, b, f in PAARE]
    d["quiz"] = alt(d.get("quiz", [])) + QUIZ
    d["aufgaben"] = alt(d.get("aufgaben", [])) + AUFGABEN
    d["mindmap"]["c"] = [c for c in d["mindmap"]["c"] if not c["t"].startswith("Teil 2")] + [MINDMAP]
    d["statusText"] = "Skript Teil 1 und 2 sind eingearbeitet – Folien wie im Skript. Weitere Teile folgen."
    ZIEL.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Durchstanzen Teil 2: {len(QUIZ)} Quizfragen, {len(KARTEN)} Karten, {len(FORMELN)} Formeln, {len(PAARE)} Paare, {len(AUFGABEN)} Aufgaben")


if __name__ == "__main__":
    main()

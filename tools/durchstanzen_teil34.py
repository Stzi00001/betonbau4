"""Durchstanzen, Skript Teil 3 „Nachweis ohne Durchstanzbewehrung“ und Teil 4 „Beispiel Platte ohne Durchstanzbewehrung“ –
ergänzt Quiz, Karteikarten, Formeln, Paare, Mindmap und Übungsaufgaben in content/03_durchstanzen.json.

Quelle: Vorlesungsskript Betonbau IV, Durchstanzen Teil 3 und 4 (nach Finckh, Stahlbetonkonstruktion, S. 298–307;
DIN EN 1992-1-1 mit NA). Folien wie im Skript; Texte eigene Formulierungen. Läuft nach durchstanzen_teil2.py.
"""
import json
from pathlib import Path

ZIEL = Path(__file__).resolve().parent.parent / "content" / "03_durchstanzen.json"
TEILE = [{"id": "3", "titel": "Teil 3 · Nachweis ohne Durchstanzbewehrung", "quelle": "Skript Durchstanzen Teil 3"},
         {"id": "4", "titel": "Teil 4 · Beispiel ohne Durchstanzbewehrung", "quelle": "Skript Durchstanzen Teil 4"}]

KARTEN = {
    "3": [
        ("2", "Bemessungsablauf in vier Teilen",
         "Teil 1: Rundschnitt $u_1$ und Nutzhöhe $d$. Teil 2: Einwirkung $v_{Ed}$ und $\\beta$. Teil 3: Widerstand $v_{Rd,c}$. Zusätzlich: Mindestmomente und Kollapsbewehrung."),
        ("3–4", "Nachweisbedingung ohne Durchstanzbewehrung",
         "$v_{Ed} = \\beta\\,V_{Ed}/(u_1\\,d) \\le v_{Rd,c}$. Einwirkung und Widerstand werden als Spannungen verglichen, z. B. in N/mm² bzw. MN/m²."),
        ("5", "Durchstanzwiderstand $v_{Rd,c}$",
         "$v_{Rd,c} = C_{Rd,c}\\,k\\,(100\\,\\rho_l\\,f_{ck})^{1/3} + 0{,}10\\,\\sigma_{cp} \\ge v_{min} + 0{,}10\\,\\sigma_{cp}$ – wie beim Querkraftnachweis ohne Querkraftbewehrung, aber mit eigenem Vorfaktor. Die Gleichung ist nicht dimensionsrein: $f_{ck}$ und $\\sigma_{cp}$ in N/mm²."),
        ("6", "Einflussgrößen auf $v_{Rd,c}$",
         "Vorfaktor $C_{Rd,c}$ (Stützengeometrie), Maßstabsfaktor $k$ (Nutzhöhe), Längsbewehrungsgrad $\\rho_l$, Betonfestigkeit $f_{ck}$, Normalspannung $\\sigma_{cp}$ (Druck positiv) und der Mindestwert $v_{min}$."),
        ("7–8", "Vorfaktor $C_{Rd,c}$",
         "Allgemein $C_{Rd,c} = 0{,}18/\\gamma_C = 0{,}12$. Bei Innenstützen mit $u_0/d < 4$ abgemindert: $C_{Rd,c} = \\dfrac{0{,}18}{\\gamma_C}\\left(0{,}1\\,\\dfrac{u_0}{d} + 0{,}6\\right) \\le \\dfrac{0{,}15}{\\gamma_C}$. Dafür wird $u_0$ (Stützenumfang) gebraucht, im Nachweis selbst $u_1$."),
        ("9", "Maßstabsfaktor $k$",
         "$k = 1 + \\sqrt{200/d} \\le 2{,}0$ mit $d$ in mm. Dickere Platten haben einen kleineren Faktor; bis $d = 200\\,\\mathrm{mm}$ gilt $k = 2{,}0$."),
        ("10–11", "Längsbewehrungsgrad $\\rho_l$",
         "Geometrisches Mittel beider Richtungen: $\\rho_l = \\sqrt{\\rho_{ly}\\,\\rho_{lz}} \\le 0{,}02$ und $\\le 0{,}5\\,f_{cd}/f_{yd}$. Gemittelt über eine Breite Stützenabmessung plus $3d$ je Seite; nur verankerte Zugbewehrung zählt."),
        ("12", "Mindestdurchstanzwiderstand",
         "$v_{min} = \\dfrac{0{,}0525}{\\gamma_C}\\,k^{3/2}\\,f_{ck}^{1/2}$ für $d \\le 600\\,\\mathrm{mm}$ und $\\dfrac{0{,}0375}{\\gamma_C}\\,k^{3/2}\\,f_{ck}^{1/2}$ für $d > 800\\,\\mathrm{mm}$."),
        ("13", "Betonnormalspannung $\\sigma_{cp}$",
         "$\\sigma_{cp} = (\\sigma_{cy} + \\sigma_{cz})/2$ mit $\\sigma_{cy} = N_{Ed,y}/A_{cy}$, $\\sigma_{cz} = N_{Ed,z}/A_{cz}$. Druck positiv; aus Normalkraft oder Vorspannung. Sie erhöht den Widerstand um $0{,}10\\,\\sigma_{cp}$."),
        ("14", "Ablauf des Widerstandsnachweises",
         "1. $V_{Ed}$, $u_1$, $d$, $\\beta$ übernehmen. 2. $k$ und $\\rho_l$. 3. $C_{Rd,c}$ und ggf. $\\sigma_{cp}$. 4. $v_{Rd,c}$ mit Mindestwert $v_{min}$. 5. $v_{Ed}$ mit $v_{Rd,c}$ vergleichen."),
        ("15", "Was tun, wenn $v_{Ed} > v_{Rd,c}$?",
         "Längsbewehrung erhöhen (größeres $\\rho_l$) oder Bauteilabmessungen anpassen (dickere Platte, größere Stütze). Alternativ Durchstanzbewehrung mit gesonderten Nachweisen."),
        ("16–18", "Mindestmomente im Stützenbereich",
         "$m_{Ed,z} = \\eta_z\\,V_{Ed}$ und $m_{Ed,y} = \\eta_y\\,V_{Ed}$ sichern die räumliche Tragwirkung. Maßgebend, wenn die Schnittgrößenermittlung keine größeren Momente liefert; angesetzt über festgelegte Breiten (innen $0{,}3\\,l$, am Rand $0{,}15\\,l$)."),
        ("19–21", "Kollapsbewehrung",
         "Untere Stäbe direkt über der Stütze, beidseits des möglichen Durchstanzkegels verankert. Sie sichern eine Resttragfähigkeit nach lokalem Versagen und verhindern einen fortschreitenden Einsturz – ersetzen aber keinen nicht erfüllten Durchstanznachweis."),
    ],
    "4": [
        ("3–5", "Beispiel: System",
         "Innenstütze S-B-2 einer Flachdecke $h = 30\\,\\mathrm{cm}$, Stütze $30 \\times 40\\,\\mathrm{cm}$, C30/37, XC3, Raster $4{,}00 \\times 5{,}50\\,\\mathrm{m}$. Ausbaulast $0{,}5$, Verkehrslast $5\\,\\mathrm{kN/m^2}$; vorhandene obere Bewehrung $9\\,\\mathrm{cm^2/m}$ kreuzweise."),
        ("6–7", "Beispiel: Last und Stützenkraft",
         "$e_d = 1{,}35\\,(25 \\cdot 0{,}30 + 0{,}5) + 1{,}5 \\cdot 5 = 18{,}3\\,\\mathrm{kN/m^2}$, Lasteinzugsfläche $6{,}05 \\times 4{,}572\\,\\mathrm{m}$, $V_{Ed} = 506\\,\\mathrm{kN}$."),
        ("8–9", "Beispiel: Nutzhöhe und Rundschnitt",
         "Ø16: $d_y = 25{,}7$, $d_x = 24{,}1$, $d_{eff} = 24{,}9\\,\\mathrm{cm}$. $u_0 = 140\\,\\mathrm{cm}$, $u_1 = 140 + 4\\pi \\cdot 24{,}9 = 452{,}9\\,\\mathrm{cm} \\approx 4{,}53\\,\\mathrm{m}$."),
        ("11–17", "Beispiel: drei Wege zu β",
         "Konstant 1,10 nicht zulässig ($l_y/l_x = 1{,}375 > 1{,}25$). Sektorenmethode: größter Sektor 2,81 m², $\\beta = 181{,}6/112 = 1{,}62$ (sehr sicher). Genaueres Verfahren mit $e_y = 14{,}2$, $e_z = 27{,}5\\,\\mathrm{cm}$: $\\beta = 1{,}423$ – damit wird weitergerechnet."),
        ("18–23", "Beispiel: Nachweis",
         "$v_{Ed} = 1{,}423 \\cdot 506/(4{,}53 \\cdot 0{,}249) = 0{,}636\\,\\mathrm{MN/m^2}$. $C_{Rd,c} = 0{,}12$, $k = 1{,}90$, $\\rho_l = 0{,}0036$, $v_{min} = 0{,}50$, $v_{Rd,c} = 0{,}50\\,\\mathrm{MN/m^2}$ – Nachweis nicht erfüllt."),
        ("24", "Beispiel: erforderliche Längsbewehrung",
         "Aus $0{,}228\\,(3000\\,\\rho_l)^{1/3} = 0{,}636$ folgt $\\rho_l = 0{,}0073$, also $a_s = 18{,}2\\,\\mathrm{cm^2/m}$; gewählt Ø16/10 $= 20\\,\\mathrm{cm^2/m}$. (Im Skript als Δ bezeichnet, gemeint ist die gesamte erforderliche Bewehrung.)"),
        ("25–28", "Beispiel: Mindestmoment und Kollapsbewehrung",
         "$m_{Ed} = 0{,}125 \\cdot 506 = 63\\,\\mathrm{kNm/m} \\to 6{,}5\\,\\mathrm{cm^2/m}$, nicht maßgebend. Kollaps: $e_k = 13\\,\\mathrm{kN/m^2}$, $V_{Ek} = 360\\,\\mathrm{kN}$, $A_s = 360/50 = 7{,}2\\,\\mathrm{cm^2}$, gewählt 4 Ø16 $= 8\\,\\mathrm{cm^2}$."),
    ],
}

FORMELN = {
    "3": [
        {"name": "Nachweis ohne Durchstanzbewehrung", "gl": "18", "f": "v_{Ed} = \\dfrac{\\beta\\,V_{Ed}}{u_1\\,d} \\le v_{Rd,c}", "e": "Einwirkung und Widerstand als Spannung", "folie": "3"},
        {"name": "Durchstanzwiderstand", "gl": "19", "f": "v_{Rd,c} = C_{Rd,c}\\,k\\,(100\\,\\rho_l\\,f_{ck})^{1/3} + 0{,}10\\,\\sigma_{cp} \\ge v_{min} + 0{,}10\\,\\sigma_{cp}", "e": "$f_{ck}$, $\\sigma_{cp}$ in N/mm²", "folie": "5"},
        {"name": "Vorfaktor allgemein", "gl": "20", "f": "C_{Rd,c} = \\dfrac{0{,}18}{\\gamma_C} = 0{,}12", "e": "$\\gamma_C = 1{,}5$", "folie": "7"},
        {"name": "Vorfaktor Innenstütze, $u_0/d < 4$", "gl": "21", "f": "C_{Rd,c} = \\dfrac{0{,}18}{\\gamma_C}\\left(0{,}1\\,\\dfrac{u_0}{d} + 0{,}6\\right) \\le \\dfrac{0{,}15}{\\gamma_C}", "e": "$u_0$ Umfang der Lasteinleitungsfläche", "folie": "7–8"},
        {"name": "Maßstabsfaktor", "gl": "22", "f": "k = 1 + \\sqrt{\\dfrac{200}{d}} \\le 2{,}0", "e": "$d$ in mm", "folie": "9"},
        {"name": "Längsbewehrungsgrad", "gl": "23", "f": "\\rho_l = \\sqrt{\\rho_{ly}\\,\\rho_{lz}} \\le \\min\\left(0{,}02;\\ 0{,}5\\,\\dfrac{f_{cd}}{f_{yd}}\\right)", "e": "Breite: Stütze plus $3d$ je Seite", "folie": "10–11"},
        {"name": "Mindestwiderstand", "gl": "24", "f": "v_{min} = \\dfrac{0{,}0525}{\\gamma_C}\\,k^{3/2}\\,f_{ck}^{1/2}", "e": "für $d \\le 600\\,\\mathrm{mm}$ ($0{,}0375$ für $d > 800\\,\\mathrm{mm}$)", "folie": "12"},
        {"name": "Betonnormalspannung", "gl": "26–27", "f": "\\sigma_{cp} = \\dfrac{\\sigma_{cy} + \\sigma_{cz}}{2}, \\quad \\sigma_{cy} = \\dfrac{N_{Ed,y}}{A_{cy}}", "e": "Druck positiv", "folie": "13"},
        {"name": "Mindestmomente", "gl": "28", "f": "m_{Ed,z} = \\eta_z\\,V_{Ed}, \\qquad m_{Ed,y} = \\eta_y\\,V_{Ed}", "e": "$\\eta$ nach Stützenlage", "folie": "16"},
    ],
    "4": [
        {"name": "Kollapsbewehrung", "f": "A_{s,erf} = \\dfrac{V_{Ek}}{f_{yk}}, \\qquad V_{Ek} = e_k \\cdot A_{LE}", "e": "charakteristische Stützenkraft", "folie": "27–28"},
        {"name": "Erforderlicher Bewehrungsgrad", "f": "\\rho_{l,erf} = \\dfrac{1}{100\\,f_{ck}}\\left(\\dfrac{v_{Ed}}{C_{Rd,c}\\,k}\\right)^3", "e": "aus $v_{Rd,c} = v_{Ed}$ aufgelöst", "folie": "24"},
        {"name": "Bewehrung aus Mindestmoment (Näherung)", "f": "a_{s,erf} = \\dfrac{m_{Ed}}{0{,}9\\,d \\cdot f_{yd}}", "e": "Hebelarm $z \\approx 0{,}9\\,d$", "folie": "26"},
    ],
}

PAARE = {
    "3": [
        ("$C_{Rd,c} = 0{,}12$", "Vorfaktor bei Flachdecken allgemein", "7"),
        ("$u_0/d < 4$", "abgeminderter Vorfaktor an Innenstützen", "7–8"),
        ("$k \\le 2{,}0$", "Obergrenze des Maßstabsfaktors", "9"),
        ("$\\sqrt{\\rho_{ly}\\,\\rho_{lz}}$", "maßgebender Längsbewehrungsgrad", "10"),
        ("$\\rho_l \\le 0{,}02$", "Obergrenze des Bewehrungsgrads", "10"),
        ("Stütze $+\\,3d$ je Seite", "Breite zur Mittelung der Bewehrung", "11"),
        ("$v_{min}$", "unterer Grenzwert des Widerstands", "12"),
        ("$0{,}10\\,\\sigma_{cp}$", "Zuschlag aus Druck-Normalspannung", "13"),
        ("Kollapsbewehrung", "Resttragfähigkeit nach Durchstanzen", "19"),
    ],
    "4": [
        ("$\\beta = 1{,}423$", "genaueres Verfahren im Beispiel", "17"),
        ("$\\beta = 1{,}62$", "Sektorenmethode im Beispiel", "15"),
        ("$v_{Ed} = 0{,}636\\,\\mathrm{MN/m^2}$", "Einwirkung im Beispiel", "18"),
        ("Ø16/10", "gewählte obere Bewehrung im Beispiel", "24"),
        ("4 Ø16", "Kollapsbewehrung im Beispiel", "28"),
    ],
}

MINDMAP = [
    {"t": "Teil 3 · Widerstand ohne Bewehrung", "folie": "2–22", "c": [
        {"t": "Nachweis", "folie": "3–4", "c": [{"t": "$v_{Ed} \\le v_{Rd,c}$"}, {"t": "als Spannung in N/mm²"}]},
        {"t": "$v_{Rd,c}$", "folie": "5–13", "c": [{"t": "$C_{Rd,c}\\,k\\,(100\\rho_l f_{ck})^{1/3}$"}, {"t": "$C_{Rd,c} = 0{,}12$ bzw. abgemindert"},
                                                   {"t": "$k = 1 + \\sqrt{200/d} \\le 2$"}, {"t": "$\\rho_l = \\sqrt{\\rho_{ly}\\rho_{lz}} \\le 0{,}02$"},
                                                   {"t": "$\\ge v_{min}$, $+0{,}10\\,\\sigma_{cp}$"}]},
        {"t": "Nicht erfüllt", "folie": "15", "c": [{"t": "mehr Längsbewehrung"}, {"t": "Abmessungen"}, {"t": "Durchstanzbewehrung"}]},
        {"t": "Mindestmomente", "folie": "16–18", "c": [{"t": "$m_{Ed} = \\eta\\,V_{Ed}$"}, {"t": "Breiten $0{,}3\\,l$ / $0{,}15\\,l$"}]},
        {"t": "Kollapsbewehrung", "folie": "19–21", "c": [{"t": "unten, durch die Stütze"}, {"t": "ersetzt keinen Nachweis"}]},
    ]},
    {"t": "Teil 4 · Beispiel S-B-2", "folie": "2–30", "c": [
        {"t": "Einwirkung", "folie": "5–10", "c": [{"t": "$e_d = 18{,}3$, $V_{Ed} = 506\\,\\mathrm{kN}$"}, {"t": "$d = 24{,}9\\,\\mathrm{cm}$, $u_1 = 4{,}53\\,\\mathrm{m}$"}]},
        {"t": "β", "folie": "11–17", "c": [{"t": "konstant: unzulässig"}, {"t": "Sektoren: 1,62"}, {"t": "genauer: 1,423"}]},
        {"t": "Nachweis", "folie": "18–24", "c": [{"t": "$0{,}636 > 0{,}50$"}, {"t": "Ø16/10 statt 9 cm²/m"}]},
        {"t": "Konstruktion", "folie": "25–29", "c": [{"t": "Mindestmoment nicht maßgebend"}, {"t": "Kollaps 4 Ø16"}]},
    ]},
]


def q(t, d, folie, f, r, leicht, mittel, schwer, tipp, erkl):
    return {"d": d, "teil": t, "folie": folie, "f": f, "r": r,
            "falsch": {k: v for k, v in (("leicht", leicht), ("mittel", mittel), ("schwer", schwer)) if v}, "tipp": tipp, "erkl": erkl}


QUIZ = [
    q("3", 1, "3", "Wie lautet der Nachweis ohne Durchstanzbewehrung?", "$v_{Ed} \\le v_{Rd,c}$",
      ["$V_{Ed} \\ge V_{Rd}$"], ["$v_{Ed} \\ge v_{Rd,c}$", "$v_{Ed} \\le v_{min}$"], ["$\\beta \\le v_{Rd,c}$", "$u_1 \\le u_0$"],
      "Einwirkung höchstens Widerstand.", "Die Einwirkung am kritischen Rundschnitt darf den Durchstanzwiderstand nicht überschreiten."),
    q("3", 1, "7", "Wie groß ist der Vorfaktor $C_{Rd,c}$ bei Flachdecken allgemein?", "$0{,}12$",
      ["$1{,}5$"], ["$0{,}18$", "$0{,}15$"], ["$0{,}10$", "$0{,}035$"],
      "$0{,}18/\\gamma_C$.", "$C_{Rd,c} = 0{,}18/1{,}5 = 0{,}12$."),
    q("3", 1, "9", "Bis zu welchem Wert ist der Maßstabsfaktor $k$ begrenzt?", "$2{,}0$",
      ["$10$"], ["$1{,}0$", "$1{,}5$"], ["$2{,}5$", "$3{,}0$"],
      "Wie beim Querkraftnachweis.", "$k = 1 + \\sqrt{200/d} \\le 2{,}0$."),
    q("3", 1, "9", "In welcher Einheit wird $d$ in die Formel für $k$ eingesetzt?", "Millimeter",
      ["Kilometer"], ["Meter", "Zentimeter"], ["Dezimeter", "ohne Einheit, als $d/h$"],
      "Die 200 ist ein Längenmaß.", "Die Formel ist nicht dimensionsrein – $d$ in mm."),
    q("3", 1, "19", "Wo liegt die Kollapsbewehrung?", "Unten, direkt über der Stütze",
      ["In der Stütze als Bügel"], ["Oben im Gurtstreifen", "Am Plattenrand"], ["Oben über der Stütze im Gurtstreifen", "Unten in Feldmitte zwischen den Stützen"],
      "Sie fängt die abgestürzte Platte auf.", "Untere Stäbe, die über die Stütze laufen und beidseits des Kegels verankert sind."),
    q("3", 2, "10", "Wie wird der maßgebende Längsbewehrungsgrad aus beiden Richtungen gebildet?", "Geometrisches Mittel $\\sqrt{\\rho_{ly}\\,\\rho_{lz}}$",
      [], ["Summe $\\rho_{ly} + \\rho_{lz}$ beider Richtungen", "Der größere der beiden Richtungswerte"], ["Arithmetisches Mittel $(\\rho_{ly} + \\rho_{lz})/2$", "Der kleinere der beiden Richtungswerte"],
      "Wurzel aus dem Produkt.", "$\\rho_l = \\sqrt{\\rho_{ly}\\,\\rho_{lz}}$, begrenzt auf 0,02 und $0{,}5\\,f_{cd}/f_{yd}$."),
    q("3", 2, "11", "Über welche Breite wird die Längsbewehrung gemittelt?", "Stützenabmessung plus $3d$ je Seite",
      [], ["Die ganze Feldbreite", "Nur die Stützenbreite"], ["Stützenabmessung plus $2d$ je Seite", "Gurtstreifenbreite $0{,}4\\,l$"],
      "Etwas breiter als der Rundschnitt.", "Gemittelt wird über die Stützenbreite zuzüglich $3d$ auf jeder Seite."),
    q("3", 2, "7–8", "Wann wird $C_{Rd,c}$ an einer Innenstütze abgemindert?", "Wenn $u_0/d < 4$ ist",
      [], ["Wenn $u_1/d > 4$ ist", "Immer bei Randstützen"], ["Wenn $d > 600\\,\\mathrm{mm}$ ist", "Wenn $\\beta > 1{,}5$ ist"],
      "Kleine Stütze, dicke Platte.", "Bei kleinem Stützenumfang im Verhältnis zur Nutzhöhe gilt $C_{Rd,c} = 0{,}12\\,(0{,}1\\,u_0/d + 0{,}6)$."),
    q("3", 2, "12", "Was ist $v_{min}$?", "Untere Grenze des Durchstanzwiderstands",
      [], ["Kleinste mögliche Einwirkung am Rundschnitt", "Mindestquerkraft der Stütze"], ["Mindestwert des Lasterhöhungsfaktors $\\beta$", "Obergrenze des Widerstands $v_{Rd,c}$"],
      "„≥ v_min“ in der Formel.", "$v_{Rd,c}$ darf nicht kleiner als $v_{min}$ angesetzt werden."),
    q("3", 2, "13", "Welches Vorzeichen hat Druck bei $\\sigma_{cp}$?", "Positiv – Druck erhöht den Widerstand",
      [], ["Negativ – Druck mindert den Widerstand", "Druck bleibt unberücksichtigt"], ["Positiv – Druck mindert den Widerstand", "Negativ – Druck erhöht den Widerstand"],
      "$+0{,}10\\,\\sigma_{cp}$.", "Druck ist positiv und erhöht $v_{Rd,c}$ um $0{,}10\\,\\sigma_{cp}$."),
    q("3", 2, "16", "Wann sind die Mindestmomente maßgebend?", "Wenn die Schnittgrößen kleinere Momente liefern",
      [], ["Immer, unabhängig von den Schnittgrößen", "Nur an Rand- und Eckstützen"], ["Nur bei vorgespannten Flachdecken", "Nur wenn der Durchstanznachweis fehlschlägt"],
      "Untergrenze.", "Mindestmomente sind eine Untergrenze für die Biegebemessung im Stützenbereich."),
    q("3", 3, "21", "Ersetzt Kollapsbewehrung einen nicht erfüllten Durchstanznachweis?", "Nein, sie sichert nur die Resttragfähigkeit",
      [], ["Ja, sie ersetzt ihn vollständig", "Ja, bei Innenstützen"], ["Nur zusammen mit Mindestmomenten", "Nur, wenn $\\beta \\le 1{,}10$"],
      "Wofür ist sie da?", "Sie verhindert einen fortschreitenden Einsturz nach lokalem Versagen – der reguläre Nachweis muss trotzdem erfüllt sein."),
    q("3", 3, "15", "Was hilft NICHT, wenn $v_{Ed} > v_{Rd,c}$?", "Mehr untere Feldbewehrung",
      [], ["Mehr obere Längsbewehrung über der Stütze", "Dickere Platte"], ["Größerer Stützenquerschnitt", "Durchstanzbewehrung"],
      "Welche Bewehrung geht in $\\rho_l$ ein?", "In $\\rho_l$ zählt die Zugbewehrung über der Stütze (oben); untere Feldbewehrung erhöht $v_{Rd,c}$ nicht."),
    q("4", 1, "7", "Wie groß ist die Stützenkraft $V_{Ed}$ im Beispiel S-B-2?", "$506\\,\\mathrm{kN}$",
      ["$50\\,\\mathrm{kN}$"], ["$360\\,\\mathrm{kN}$", "$636\\,\\mathrm{kN}$"], ["$495\\,\\mathrm{kN}$", "$560\\,\\mathrm{kN}$"],
      "$18{,}3 \\cdot 6{,}05 \\cdot 4{,}572$.", "$V_{Ed} = e_d\\,A_{LE} = 18{,}3 \\cdot 6{,}05 \\cdot 4{,}572 = 506\\,\\mathrm{kN}$."),
    q("4", 2, "11", "Warum darf im Beispiel $\\beta = 1{,}10$ nicht verwendet werden?", "$l_y/l_x = 1{,}375 > 1{,}25$",
      [], ["Weil es eine Randstütze ist", "Weil $u_0/d > 4$ ist"], ["Weil $d > 200\\,\\mathrm{mm}$ ist", "Weil Einzellasten wirken"],
      "Spannweitenverhältnis.", "Die Spannweiten unterscheiden sich um mehr als 25 % – konstante Faktoren sind unzulässig."),
    q("4", 2, "15–17", "Welches β wird im Beispiel weiterverwendet?", "$1{,}423$ (genaueres Verfahren)",
      [], ["$1{,}62$ (nach der Sektorenmethode)", "$1{,}10$ (konstanter Faktor)"], ["$1{,}17$ (regelmäßige Innenstütze)", "$1{,}50$ (wie bei einer Eckstütze)"],
      "Die Sektorenmethode liegt weit auf der sicheren Seite.", "Mit dem genaueren Verfahren für rechteckige Innenstützen ergibt sich 1,423."),
    q("4", 2, "23", "Ist der Durchstanznachweis mit 9 cm²/m erfüllt?", "Nein: $0{,}50 < 0{,}636\\,\\mathrm{MN/m^2}$",
      [], ["Ja: $0{,}636 < 0{,}70\\,\\mathrm{MN/m^2}$", "Ja, wegen $v_{min}$"], ["Nein: der Rundschnitt $u_1$ ist zu klein", "Ja, mit dem konstanten $\\beta = 1{,}10$"],
      "$v_{Rd,c}$ gegen $v_{Ed}$.", "$v_{Rd,c} = 0{,}50\\,\\mathrm{MN/m^2}$ ist kleiner als $v_{Ed} = 0{,}636\\,\\mathrm{MN/m^2}$."),
    q("4", 3, "24", "Welche obere Bewehrung wird im Beispiel gewählt?", "Ø16/10",
      [], ["Ø16/20", "Ø12/10"], ["Ø14/10", "Ø20/20"],
      "Erforderlich sind 18,2 cm²/m.", "$\\rho_l = 0{,}0073 \\Rightarrow 18{,}2\\,\\mathrm{cm^2/m}$, gewählt Ø16/10 mit 20 cm²/m."),
    q("4", 3, "27–28", "Woraus wird die Kollapsbewehrung bemessen?", "$V_{Ek}$ durch $f_{yk}$",
      [], ["$V_{Ed}$ durch $f_{yd}$", "Mindestmoment durch $0{,}9\\,d$"], ["$v_{Ed} \\cdot u_1$", "$V_{Ed}$ durch $f_{yk}$"],
      "Gebrauchslast, Fließgrenze.", "$A_s = V_{Ek}/f_{yk} = 360/50 = 7{,}2\\,\\mathrm{cm^2}$."),
]

# ---------------------------------------------------------------- Übungsaufgaben
AUFGABEN = [
    {"titel": "Durchstanzwiderstand ohne Durchstanzbewehrung", "teil": "3",
     "text": "Flachdecke aus #beton#, mittlere Nutzhöhe $d = #d:0#\\,\\mathrm{mm}$, obere Bewehrung über der Stütze $a_{s,y} = #asy:1#$ und $a_{s,z} = #asz:1#\\,\\mathrm{cm^2/m}$, Innenstütze mit $u_0 = #u0:0#\\,\\mathrm{cm}$, keine Normalspannung. Bestimmen Sie $C_{Rd,c}$, $k$, $\\rho_l$, $v_{min}$ und $v_{Rd,c}$.",
     "params": {"beton": {"werte": ["C25/30", "C30/37", "C35/45", "C40/50"]}, "d": {"min": 180, "max": 320, "step": 5},
                "asy": {"min": 6, "max": 25, "step": 0.5}, "asz": {"min": 6, "max": 25, "step": 0.5}, "u0": {"werte": [80, 100, 120, 140, 160, 200]}},
     "schritte": [
         {"titel": "Vorfaktor", "folie": "7–8", "formel": ["C_{Rd,c} = 0{,}12 \\ (u_0/d \\ge 4), \\qquad C_{Rd,c} = 0{,}12\\,(0{,}1\\,u_0/d + 0{,}6) \\le 0{,}10 \\ (u_0/d < 4)"],
          "einsetzen": [r"\dfrac{u_0}{d} = \dfrac{#u0:0#}{#dcm:1#} = #ud:2#",
                        {"wenn": "ud >= 4", "t": r"\ge 4 \;\Rightarrow\; C_{Rd,c} = 0{,}12"},
                        {"wenn": "ud < 4", "t": r"< 4 \;\Rightarrow\; C_{Rd,c} = 0{,}12 \cdot (0{,}1 \cdot #ud:2# + 0{,}6) = #C:3#"}],
          "werte": [{"id": "fck", "expr": "FCK(beton)", "d": 0}, {"id": "dcm", "expr": "d/10", "d": 1}, {"id": "ud", "expr": "u0/dcm", "d": 2},
                    {"id": "C", "expr": "ud >= 4 ? 0.12 : Math.min(0.1, 0.12*(0.1*ud + 0.6))", "d": 3, "frage": True, "label": "C_{Rd,c}", "einheit": "–"}]},
         {"titel": "Maßstabsfaktor", "folie": "9", "formel": ["k = 1 + \\sqrt{200/d} \\le 2{,}0"],
          "einsetzen": [r"k = 1 + \sqrt{\dfrac{200}{#d:0#}} = #k:3#"],
          "werte": [{"id": "k", "expr": "Math.min(2, 1 + Math.sqrt(200/d))", "d": 3, "frage": True, "label": "k", "einheit": "–"}]},
         {"titel": "Längsbewehrungsgrad", "folie": "10", "formel": ["\\rho_l = \\sqrt{\\rho_{ly}\\,\\rho_{lz}} \\le \\min(0{,}02;\\ 0{,}5\\,f_{cd}/f_{yd})"],
          "einsetzen": [r"\rho_{ly} = \dfrac{#asy:1#}{100 \cdot #dcm:1#} = #ry:4#, \qquad \rho_{lz} = \dfrac{#asz:1#}{100 \cdot #dcm:1#} = #rz:4#",
                        r"\rho_l = \sqrt{#ry:4# \cdot #rz:4#} = #r0:4# \;\Rightarrow\; \rho_l = #rho:4#"],
          "werte": [{"id": "ry", "expr": "asy/(100*dcm)", "d": 4}, {"id": "rz", "expr": "asz/(100*dcm)", "d": 4}, {"id": "r0", "expr": "Math.sqrt(ry*rz)", "d": 4},
                    {"id": "rho", "expr": "Math.min(r0, 0.02, 0.5*(0.85*fck/1.5)/435)", "d": 4, "frage": True, "label": "\\rho_l", "einheit": "–"}]},
         {"titel": "Mindestwiderstand", "folie": "12", "formel": ["v_{min} = \\dfrac{0{,}0525}{1{,}5}\\,k^{3/2}\\,f_{ck}^{1/2}"],
          "einsetzen": [r"v_{min} = 0{,}035 \cdot #k:3#^{3/2} \cdot #fck:0#^{1/2} = #vmin:3#\,\mathrm{N/mm^2}"],
          "werte": [{"id": "vmin", "expr": "0.035*Math.pow(k, 1.5)*Math.sqrt(fck)", "d": 3, "frage": True, "label": "v_{min}", "einheit": "N/mm²"}]},
         {"titel": "Durchstanzwiderstand", "folie": "5", "formel": ["v_{Rd,c} = C_{Rd,c}\\,k\\,(100\\,\\rho_l\\,f_{ck})^{1/3} \\ge v_{min}"],
          "einsetzen": [r"v_{Rd,c} = #C:3# \cdot #k:3# \cdot (100 \cdot #rho:4# \cdot #fck:0#)^{1/3} = #v0:3# \;\Rightarrow\; v_{Rd,c} = #vRc:3#\,\mathrm{N/mm^2}"],
          "werte": [{"id": "v0", "expr": "C*k*Math.cbrt(100*rho*fck)", "d": 3}, {"id": "vRc", "expr": "Math.max(v0, vmin)", "d": 3, "frage": True, "label": "v_{Rd,c}", "einheit": "N/mm²"}]},
     ]},
    {"titel": "Vollständiger Durchstanznachweis einer Innenstütze", "teil": "3",
     "text": "Innenstütze $#c1:0#/#c2:0#\\,\\mathrm{cm}$, Stützenkraft $V_{Ed} = #V:0#\\,\\mathrm{kN}$, $\\beta = #b:2#$, Decke #beton# mit $d = #d:0#\\,\\mathrm{mm}$ und $\\rho_l = #rho:4#$. Führen Sie den Durchstanznachweis ohne Durchstanzbewehrung.",
     "params": {"c1": {"werte": [30, 35, 40, 45]}, "c2": {"werte": [30, 40, 50]}, "V": {"min": 300, "max": 900, "step": 10}, "b": {"werte": [1.10, 1.15, 1.20, 1.25, 1.35]},
                "beton": {"werte": ["C25/30", "C30/37", "C35/45"]}, "d": {"min": 190, "max": 300, "step": 5}, "rho": {"werte": [0.004, 0.005, 0.006, 0.008, 0.010, 0.012]}},
     "schritte": [
         {"titel": "Kritischer Rundschnitt", "folie": "8", "formel": ["u_0 = 2\\,(c_1 + c_2), \\qquad u_1 = u_0 + 4\\pi\\,d"],
          "einsetzen": [r"u_0 = 2 \cdot (#c1:0# + #c2:0#) = #u0:0#\,\mathrm{cm}, \qquad u_1 = #u0:0# + 4\pi \cdot #dcm:1# = #u1:1#\,\mathrm{cm}"],
          "werte": [{"id": "fck", "expr": "FCK(beton)", "d": 0}, {"id": "dcm", "expr": "d/10", "d": 1}, {"id": "u0", "expr": "2*(c1 + c2)", "d": 0},
                    {"id": "u1", "expr": "u0 + 4*Math.PI*dcm", "d": 1, "frage": True, "label": "u_1", "einheit": "cm"}]},
         {"titel": "Einwirkung", "folie": "3", "formel": ["v_{Ed} = \\dfrac{\\beta\\,V_{Ed}}{u_1\\,d}"],
          "einsetzen": [r"v_{Ed} = \dfrac{#b:2# \cdot #VMN:3#\,\mathrm{MN}}{#u1m:3#\,\mathrm{m} \cdot #dm:3#\,\mathrm{m}} = #vEd:3#\,\mathrm{MN/m^2}"],
          "werte": [{"id": "VMN", "expr": "V/1000", "d": 3}, {"id": "u1m", "expr": "u1/100", "d": 3}, {"id": "dm", "expr": "d/1000", "d": 3},
                    {"id": "vEd", "expr": "b*VMN/(u1m*dm)", "d": 3, "frage": True, "label": "v_{Ed}", "einheit": "MN/m²"}]},
         {"titel": "Widerstand", "folie": "5–12", "formel": ["k = 1 + \\sqrt{200/d} \\le 2, \\quad v_{Rd,c} = C_{Rd,c}\\,k\\,(100\\rho_l f_{ck})^{1/3} \\ge v_{min}"],
          "einsetzen": [r"u_0/d = #ud:2# \Rightarrow C_{Rd,c} = #C:3#, \qquad k = #k:3#, \qquad v_{min} = #vmin:3#",
                        r"v_{Rd,c} = #C:3# \cdot #k:3# \cdot (100 \cdot #rho:4# \cdot #fck:0#)^{1/3} = #v0:3# \;\Rightarrow\; #vRc:3#\,\mathrm{MN/m^2}"],
          "werte": [{"id": "ud", "expr": "u0/dcm", "d": 2}, {"id": "C", "expr": "ud >= 4 ? 0.12 : Math.min(0.1, 0.12*(0.1*ud + 0.6))", "d": 3},
                    {"id": "k", "expr": "Math.min(2, 1 + Math.sqrt(200/d))", "d": 3}, {"id": "vmin", "expr": "0.035*Math.pow(k, 1.5)*Math.sqrt(fck)", "d": 3},
                    {"id": "v0", "expr": "C*k*Math.cbrt(100*rho*fck)", "d": 3}, {"id": "vRc", "expr": "Math.max(v0, vmin)", "d": 3, "frage": True, "label": "v_{Rd,c}", "einheit": "MN/m²"}]},
         {"titel": "Nachweis", "folie": "14–15", "formel": ["v_{Ed} \\le v_{Rd,c}"],
          "einsetzen": [r"\eta = \dfrac{#vEd:3#}{#vRc:3#} = #eta:2#",
                        {"wenn": "eta <= 1", "t": r"\quad\checkmark\ \text{erfüllt – keine Durchstanzbewehrung nötig}"},
                        {"wenn": "eta > 1", "t": r"\quad\text{nicht erfüllt – Längsbewehrung, Abmessungen oder Durchstanzbewehrung}"}],
          "werte": [{"id": "eta", "expr": "vEd/vRc", "d": 2, "frage": True, "label": "v_{Ed}/v_{Rd,c}", "einheit": "–"}]},
     ]},
    {"titel": "Mindestmoment und Kollapsbewehrung", "teil": "4",
     "text": "Eine Innenstütze trägt die Bemessungslast $V_{Ed} = #V:0#\\,\\mathrm{kN}$ bzw. die charakteristische Last $V_{Ek} = #Vk:0#\\,\\mathrm{kN}$; die Decke hat $d = #d:0#\\,\\mathrm{mm}$ und oben $a_{s} = #as:1#\\,\\mathrm{cm^2/m}$. Bestimmen Sie das Mindestmoment mit der zugehörigen Bewehrung und die Kollapsbewehrung aus Ø16.",
     "params": {"V": {"min": 300, "max": 900, "step": 10}, "d": {"min": 190, "max": 300, "step": 5}, "as": {"min": 6, "max": 20, "step": 0.5}},
     "schritte": [
         {"titel": "Mindestmoment", "folie": "25", "formel": ["m_{Ed} = 0{,}125 \\cdot V_{Ed}"],
          "einsetzen": [r"m_{Ed} = 0{,}125 \cdot #V:0# = #m:1#\,\mathrm{kNm/m}"],
          "werte": [{"id": "Vk", "expr": "Math.round(V/1.4/5)*5", "d": 0}, {"id": "m", "expr": "0.125*V", "d": 1, "frage": True, "label": "m_{Ed}", "einheit": "kNm/m"}]},
         {"titel": "Bewehrung aus dem Mindestmoment", "folie": "26", "formel": ["a_{s,erf} = \\dfrac{m_{Ed}}{0{,}9\\,d \\cdot 43{,}5\\,\\mathrm{kN/cm^2}}"],
          "einsetzen": [r"a_{s,erf} = \dfrac{#mc:0#\,\mathrm{kNcm/m}}{0{,}9 \cdot #dcm:1#\,\mathrm{cm} \cdot 43{,}5} = #asm:2#\,\mathrm{cm^2/m}",
                        {"wenn": "asm <= as", "t": r"\le #as:1# \;\Rightarrow\; \text{nicht maßgebend}"},
                        {"wenn": "asm > as", "t": r"> #as:1# \;\Rightarrow\; \text{maßgebend – Bewehrung erhöhen}"}],
          "werte": [{"id": "dcm", "expr": "d/10", "d": 1}, {"id": "mc", "expr": "m*100", "d": 0},
                    {"id": "asm", "expr": "mc/(0.9*dcm*43.5)", "d": 2, "frage": True, "label": "a_{s,erf}", "einheit": "cm²/m"}]},
         {"titel": "Kollapsbewehrung", "folie": "27–28", "formel": ["A_{s,erf} = \\dfrac{V_{Ek}}{f_{yk}}"],
          "einsetzen": [r"A_{s,erf} = \dfrac{#Vk:0#\,\mathrm{kN}}{50\,\mathrm{kN/cm^2}} = #Ak:2#\,\mathrm{cm^2} \;\Rightarrow\; #n:0#\,\varnothing 16 = #Ag:2#\,\mathrm{cm^2}"],
          "werte": [{"id": "Ak", "expr": "Vk/50", "d": 2, "frage": True, "label": "A_{s,erf}", "einheit": "cm²"},
                    {"id": "n", "expr": "Math.max(2, Math.ceil(Ak/2.011 - 1e-9))", "d": 0}, {"id": "Ag", "expr": "n*2.011", "d": 2}]},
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
    d["mindmap"]["c"] = [c for c in d["mindmap"]["c"] if not c["t"].startswith(("Teil 3", "Teil 4"))] + MINDMAP
    d["statusText"] = "Skript Teil 1 bis 4 sind eingearbeitet – Folien wie im Skript. Weitere Teile (Durchstanzbewehrung) folgen."
    ZIEL.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Durchstanzen Teil 3+4: {len(QUIZ)} Quizfragen, {sum(map(len, KARTEN.values()))} Karten, {sum(map(len, FORMELN.values()))} Formeln, "
          f"{sum(map(len, PAARE.values()))} Paare, {len(AUFGABEN)} Aufgaben")


if __name__ == "__main__":
    main()

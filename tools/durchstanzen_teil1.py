"""Durchstanzen, Skript Teil 1 „Grundlagen und kritischer Rundschnitt“ – Quiz, Karteikarten, Formeln, Paare,
Mindmap und Übungsaufgaben für content/03_durchstanzen.json.

Quelle: Vorlesungsskript Betonbau IV, Durchstanzen Teil 1 (nach Finckh, Stahlbetonkonstruktion, Abschn. 7.4.1–7.4.3,
S. 286–292). Folienangaben wie im Skript; Texte sind eigene Formulierungen, Abbildungen werden nicht übernommen.

Aufruf: python tools/durchstanzen_teil1.py   (setzt die Inhalte neu auf, Teil 2 hängt sich danach an)
"""
import json
from pathlib import Path

ZIEL = Path(__file__).resolve().parent.parent / "content" / "03_durchstanzen.json"
T = "1"
TEILE = [{"id": "1", "titel": "Teil 1 · Grundlagen und kritischer Rundschnitt", "quelle": "Skript Durchstanzen Teil 1"}]

KARTEN = [
    ("2", "Warum ist Durchstanzen bei Flachdecken wichtig?",
     "Die Deckenlasten gehen direkt in die Stützen. Im Stützenbereich treffen große Querkräfte und große Biegemomente zusammen – Durchstanzen ist dort ein Sonderfall des Querkraftversagens von Platten."),
    ("2", "Wo ist Durchstanzen besonders kritisch?",
     "Bei punktförmig gestützten Platten (Flachdecken, Fundamente) und bei konzentrierten Lasteinleitungen an Wandenden und Wandecken."),
    ("3", "Querkraftversagen vs. Durchstanzversagen",
     "Querkraftversagen: Bruch entlang einer Linie quer über die Platte, typisch bei einachsig gespannten Platten. Durchstanzversagen: lokaler Bruch rund um die Stütze – die Stütze stanzt einen Kegel aus der Platte."),
    ("4", "Kennzeichen des Durchstanzversagens",
     "Kegelförmiger Ausbruchkörper um die Stütze, Neigung des Bruchkegels etwa 30° bis 35°. Das Versagen ist spröde und kündigt sich kaum an; die Schädigung kann benachbarte Bereiche mitreißen."),
    ("5–6", "Pipers Row Car Park (1997)",
     "Parkhaus in Wolverhampton (Baujahr 1965), Flachdecken 23 cm dick. Die oberste Decke versagte an einer Innenstütze, danach an acht weiteren Stützen. Ursachen: Mängel in Planung und Ausführung sowie vorhandene Schäden."),
    ("7", "Sampoong (1995) und Gretzenbach (2004)",
     "Sampoong, Seoul: Einsturz eines Kaufhauses nach Durchstanzen – zu wenig Bewehrung und nachträgliche Umbauten. Tiefgarage Gretzenbach: Einsturz bei Löscharbeiten; u. a. zu hohe Erdüberdeckung, zu hoch betonierte Stütze und Mängel im Durchstanznachweis."),
    ("9", "Rissentwicklung bis zum Durchstanzen",
     "1. Biegerisse in der Platte. 2. Daraus schräge Schubrisse Richtung Stütze. 3. Die Rissspitzen laufen zum Stützenanschnitt. 4. Die Restdruckzone wird durch Druck und Schub beansprucht. 5. Ein kegelstumpfförmiger Körper löst sich."),
    ("10", "Rissbild bei Gebrauchslast und kurz vor Bruch",
     "Bei Gebrauchslast überwiegen radiale Risse, die von der Stütze ausgehen. Kurz vor dem Bruch kommen ringförmige (tangentiale) Risse hinzu – sie markieren den späteren Durchstanzkegel."),
    ("11", "Kraftübertragung im Stützenbereich",
     "Radiale Momente erzeugen an der Unterseite zur Stütze gerichtete Druckkräfte, tangentiale Momente umlaufende Druckkräfte (Druckring). Die Biegezugbewehrung nimmt die Zugkräfte auf. Über die geöffneten Risse geht wenig Schub – der Großteil der Querkraft läuft über die Druckzone in die Stütze."),
    ("13", "Ungleichmäßige Beanspruchung",
     "Rotationssymmetrische Beanspruchung ist nur ein Idealfall. Stützengeometrie, Bewehrung und Belastung führen zu örtlich höherer Beanspruchung am Rundschnitt – erfasst über einen Lasterhöhungsfaktor $\\beta$."),
    ("14", "Ablauf des Durchstanznachweises",
     "1. Kritischer Rundschnitt $u_1$. 2. Einwirkung $v_{Ed}$ am Rundschnitt. 3. Widerstand ohne Durchstanzbewehrung $v_{Rd,ct}$. 4. Vergleich: erfüllt → fertig; sonst Längsbewehrung bzw. Abmessungen anpassen oder Durchstanzbewehrung bemessen."),
    ("15", "Grundprinzip des Nachweises",
     "Die Bemessungsquerkraft wird auf die Fläche „Rundschnittumfang mal Nutzhöhe“ bezogen und mit einem versuchsgestützten Widerstand verglichen: $v_{Ed} \\le v_{Rd,ct}$. Der Rundschnitt selbst hat keine physikalische Bedeutung."),
    ("16", "Maßgebende Nutzhöhe",
     "Maßgebend ist die Nutzhöhe, die den Hebelarm im kritischen Riss beschreibt – bei einer normalen Ortbetonstütze die Nutzhöhe am Stützenanschnitt. Einbindende Stahlstützen, Arbeitsfugen oder Stützenkopfverstärkungen können sie verändern."),
    ("17", "Lage des kritischen Rundschnitts",
     "Im Abstand $2d$ vom Rand der Lasteinleitungsfläche; $d = (d_x + d_y)/2$ ist der Mittelwert der Nutzhöhen beider Bewehrungsrichtungen. Bei Vouten können weitere Nachweisschnitte nötig sein."),
    ("18", "Rundschnitt an Innenstützen",
     "Rundstütze: Kreis mit Radius $D/2 + 2d$. Rechteckstütze: Stützenumfang plus abgerundete Ecken mit Radius $2d$. T-Stütze: entsprechend der Kontur mit Abstand $2d$ und gerundeten Ecken."),
    ("19", "Besondere Lasteinleitungen",
     "Eingelassene Stahlplatten verringern die wirksame Nutzhöhe. Bei zu hoch betonierten Stützen ist die Kraftübertragung am Anschnitt gesondert zu prüfen (Gretzenbach!). Stützenkopfverstärkungen verschieben den maßgebenden Bereich."),
    ("20", "Rundschnitt an Rand- und Eckstützen",
     "Der Rundschnitt läuft zum freien Rand hin aus. Liegt die Stütze höchstens $3d$ vom Rand entfernt, gilt der Randfall; er darf nicht größer werden als der Rundschnitt einer Innenstütze. Ab $3d$ Randabstand gilt der Normalfall."),
    ("21–22", "Öffnungen in Stützennähe",
     "Öffnungen, deren Abstand zum Stützenrand höchstens $6d$ beträgt, verkleinern den wirksamen Rundschnitt: Der Teil zwischen den Verbindungslinien von der Stützenmitte zu den Öffnungsrändern zählt nicht mit. Bei $l_1 > l_2$ wird die Öffnung mit der Breite $\\sqrt{l_1\\,l_2}$ angesetzt."),
    ("23", "Zusammenfassung Teil 1",
     "Durchstanzen ist ein lokales, sprödes Querkraftversagen. Bemessen wird mit einem kritischen Rundschnitt im Abstand $2d$ und einem empirischen Widerstand; der Rundschnitt hängt von Stützenlage, Nutzhöhe und Öffnungen ab."),
]

FORMELN = [
    {"name": "Mittlere Nutzhöhe", "f": "d = \\dfrac{d_x + d_y}{2}", "e": "Mittelwert beider Bewehrungsrichtungen", "folie": "17"},
    {"name": "Abstand des kritischen Rundschnitts", "f": "a = 2\\,d", "e": "vom Rand der Lasteinleitungsfläche", "folie": "17"},
    {"name": "Grundnachweis", "f": "v_{Ed} \\le v_{Rd,ct}", "e": "Einwirkung je Länge und Nutzhöhe am Rundschnitt", "folie": "15"},
    {"name": "Rundschnitt Rechteckstütze (innen)", "f": "u_1 = 2\\,(c_1 + c_2) + 4\\pi\\,d", "e": "$u_0 = 2\\,(c_1 + c_2)$ plus vier Viertelkreise mit $r = 2d$", "folie": "18"},
    {"name": "Rundschnitt Rundstütze (innen)", "f": "u_1 = \\pi\\,(D + 4\\,d)", "e": "Kreis mit Radius $D/2 + 2d$", "folie": "18"},
    {"name": "Rundschnitt Randstütze", "f": "u_1 = 2\\,c_1 + c_2 + 2\\pi\\,d", "e": "Stütze bündig am Rand, $c_2$ parallel zum Rand", "folie": "20"},
    {"name": "Rundschnitt Eckstütze", "f": "u_1 = c_1 + c_2 + \\pi\\,d", "e": "Stütze bündig in der Ecke", "folie": "20"},
    {"name": "Grenzen Rand und Öffnung", "f": "a_{Rand} \\le 3\\,d, \\qquad a_{Öffnung} \\le 6\\,d", "e": "Randfall bzw. Abzug für Öffnungen", "folie": "20–21"},
]

PAARE = [
    ("$2d$", "Abstand des kritischen Rundschnitts vom Stützenrand", "17"),
    ("$(d_x + d_y)/2$", "maßgebende mittlere Nutzhöhe", "17"),
    ("30° bis 35°", "Neigung des Durchstanzkegels", "4"),
    ("$\\le 3d$", "Randabstand, ab dem der Randfall gilt", "20"),
    ("$\\le 6d$", "Öffnungen, die den Rundschnitt verkleinern", "21"),
    ("$\\sqrt{l_1\\,l_2}$", "Ersatzbreite einer Öffnung mit $l_1 > l_2$", "22"),
    ("$\\pi\\,(D + 4d)$", "Rundschnitt einer Rundstütze", "18"),
    ("Druckring", "umlaufende Druckkräfte an der Plattenunterseite", "11–12"),
    ("Pipers Row", "Parkhaus-Einsturz 1997 in Wolverhampton", "5"),
    ("Gretzenbach", "Tiefgarage, zu hoch betonierte Stütze", "7–8"),
    ("Lasterhöhungsfaktor $\\beta$", "ungleichmäßige Beanspruchung am Rundschnitt", "13"),
    ("$u_0$", "Umfang der Lasteinleitungsfläche", "18"),
]

MINDMAP = {"t": "Durchstanzen", "c": [
    {"t": "Teil 1 · Grundlagen", "folie": "2–23", "c": [
        {"t": "Phänomen", "folie": "2–4", "c": [{"t": "Sonderfall Querkraftversagen"}, {"t": "Kegel 30°–35°"}, {"t": "spröde, ohne Ankündigung"}]},
        {"t": "Schadensfälle", "folie": "5–8", "c": [{"t": "Pipers Row 1997"}, {"t": "Sampoong 1995"}, {"t": "Gretzenbach 2004"}]},
        {"t": "Tragverhalten", "folie": "9–13", "c": [{"t": "Biege- → Schubrisse"}, {"t": "Druckring, Druckzone"}, {"t": "ungleichmäßig → $\\beta$"}]},
        {"t": "Nachweis", "folie": "14–15", "c": [{"t": "$u_1$ → $v_{Ed}$ → $v_{Rd,ct}$"}, {"t": "$v_{Ed} \\le v_{Rd,ct}$"}]},
        {"t": "Rundschnitt", "folie": "16–22", "c": [{"t": "Abstand $2d$, $d = (d_x + d_y)/2$"}, {"t": "Rund-, Rechteck-, T-Stütze"},
                                                    {"t": "Rand/Ecke: $\\le 3d$"}, {"t": "Öffnungen: $\\le 6d$"}]},
    ]}]}


def q(d, folie, f, r, leicht, mittel, schwer, tipp, erkl):
    return {"d": d, "teil": T, "folie": folie, "f": f, "r": r,
            "falsch": {k: v for k, v in (("leicht", leicht), ("mittel", mittel), ("schwer", schwer)) if v}, "tipp": tipp, "erkl": erkl}


QUIZ = [
    q(1, "2", "Wo treffen bei Flachdecken große Querkräfte und Momente zusammen?", "Im Stützenbereich",
      ["In Feldmitte"], ["Am freien Deckenrand", "In den Feldstreifen"], ["Zwischen zwei Stützen", "An den Momentennullpunkten"],
      "Wohin fließt die Last?", "Die Last geht direkt in die Stütze – dort konzentrieren sich Querkraft und Stützmoment."),
    q(1, "3", "Wie sieht ein Durchstanzversagen aus?", "Lokaler Bruchkegel um die Stütze",
      ["Riss quer über die ganze Platte"], ["Abplatzen am Plattenrand", "Knicken der Stütze"], ["Längsriss entlang der Stützenreihe", "Biegebruch in Feldmitte der Platte"],
      "Die Stütze „stanzt“ durch die Platte.", "Beim Durchstanzen löst sich ein kegelförmiger Körper rund um die Stütze."),
    q(1, "4", "Wie kündigt sich Durchstanzen an?", "Kaum – es versagt spröde",
      ["Durch große Durchbiegungen"], ["Durch Fließen der Bewehrung", "Durch breite Biegerisse im Feld"], ["Durch langsames Kriechen", "Durch Knicken der Stütze"],
      "Denk an die Schadensfälle.", "Durchstanzen ist ein sprödes Versagen ohne nennenswerte Vorankündigung."),
    q(1, "4", "Welche Neigung hat der Durchstanzkegel etwa?", "30° bis 35°",
      ["90°"], ["45° bis 60°", "10° bis 15°"], ["20° bis 25°", "40° bis 45°"],
      "Flacher als 45°.", "Der Bruchkegel ist mit etwa 30°–35° recht flach geneigt."),
    q(1, "17", "In welchem Abstand vom Stützenrand liegt der kritische Rundschnitt?", "$2d$",
      ["$h$"], ["$d$", "$3d$"], ["$1{,}5\\,d$", "$0{,}5\\,d$"],
      "Zweimal die Nutzhöhe.", "Nach DIN EN 1992-1-1 liegt der kritische Rundschnitt im Abstand $2d$."),
    q(1, "17", "Welche Nutzhöhe wird für den Rundschnitt verwendet?", "Mittelwert aus $d_x$ und $d_y$",
      ["Plattendicke $h$"], ["Die kleinere der beiden Nutzhöhen", "Die größere der beiden Nutzhöhen"], ["Nur $d_x$ der äußeren Lage", "Der Wert $0{,}9 \\cdot d_y$ der inneren Lage"],
      "Zwei Bewehrungslagen.", "$d = (d_x + d_y)/2$."),
    q(1, "5", "Wo stand der Pipers Row Car Park?", "Wolverhampton, Großbritannien",
      ["Seoul, Südkorea"], ["Gretzenbach, Schweiz", "Berlin, Deutschland"], ["London, Großbritannien", "Zürich, Schweiz"],
      "Parkhaus von 1965.", "Das Parkhaus in Wolverhampton versagte 1997 durch Durchstanzen."),
    q(2, "10", "Welche Risse kommen kurz vor dem Durchstanzbruch hinzu?", "Ringförmige (tangentiale) Risse",
      [], ["Nur radiale Risse", "Risse an der Plattenunterseite im Feld"], ["Schwindrisse am Rand", "Längsrisse entlang der Bewehrung"],
      "Sie umschließen die Stütze.", "Bei Gebrauchslast überwiegen radiale Risse; kurz vor dem Bruch treten ringförmige Risse auf."),
    q(2, "11", "Wie gelangt im Bruchzustand der Großteil der Querkraft in die Stütze?", "Über die Betondruckzone",
      [], ["Über die geöffneten Schubrisse", "Über die obere Biegebewehrung"], ["Über die Stützenbügel", "Über die Plattenränder"],
      "Über offene Risse geht wenig.", "Die Schubübertragung über die Risse ist begrenzt – die Querkraft läuft über die Druckzone."),
    q(2, "12", "Was ist der Druckring?", "Umlaufende Druckkräfte an der Plattenunterseite um die Stütze",
      [], ["Ein einbetonierter Stahlring im Stützenkopf", "Die obere Bewehrungslage über der Stütze"], ["Die Rundschnittlinie im Abstand $2d$ um die Stütze", "Die Zugzone an der Oberseite über der Stütze"],
      "Tangentiale Momente.", "Tangentiale Momente erzeugen an der Unterseite einen ringförmigen Druckbereich um die Stütze."),
    q(2, "14", "Was ist zu tun, wenn $v_{Ed} > v_{Rd,ct}$ ist?", "Widerstand erhöhen (Bewehrung, Abmessungen)",
      [], ["Nichts – der Nachweis ist trotzdem erfüllt", "Nur die Betondeckung der Platte erhöhen"], ["Den Rundschnitt einfach auf $3d$ vergrößern", "Den Lasterhöhungsfaktor $\\beta$ weglassen"],
      "Ablaufdiagramm, Abzweig „nein“.", "Der Widerstand muss erhöht werden – über mehr Längsbewehrung, dickere Platte bzw. Stütze oder Durchstanzbewehrung."),
    q(2, "18", "Wie verläuft der Rundschnitt an einer Rechteckstütze?", "Parallel zu den Seiten mit gerundeten Ecken",
      [], ["Als Kreis um die Stützenmitte", "Mit scharfen Ecken im Abstand $2d$"], ["Nur parallel zu den langen Seiten", "Als Quadrat mit Seitenlänge $4d$"],
      "Viertelkreise an den Ecken.", "Rechteckstütze: gerade Abschnitte parallel zu den Seiten und Viertelkreise mit $r = 2d$ an den Ecken."),
    q(2, "20", "Ab welchem Randabstand gilt bei Randstützen wieder der Normalfall?", "Ab $3d$",
      [], ["Ab $d$", "Ab $6d$"], ["Ab $2d$", "Ab $h$"],
      "Zwischen $2d$ und $6d$.", "Ist die Stütze mehr als $3d$ vom Rand entfernt, gilt der Rundschnitt der Innenstütze."),
    q(2, "21", "Welche Öffnungen sind beim Rundschnitt zu berücksichtigen?", "Abstand zum Stützenrand höchstens $6d$",
      [], ["Alle Öffnungen im ganzen Deckenfeld", "Nur Öffnungen innerhalb von $2d$"], ["Abstand zum Stützenrand höchstens $3d$", "Nur Öffnungen größer als 1 m² Fläche"],
      "Größer als der Randabstand.", "Öffnungen bis $6d$ vom Stützenrand verkleinern den wirksamen Rundschnitt."),
    q(2, "19", "Warum war in Gretzenbach die zu hoch betonierte Stütze kritisch?", "Geschalte Stützenflächen übertragen die Kraft schlechter",
      [], ["Die Stütze war insgesamt zu kurz", "Die Platte wurde an der Stütze dicker"], ["Die Nutzhöhe der Platte wurde dadurch größer", "Der kritische Rundschnitt wurde zu groß"],
      "Arbeitsfuge oberhalb der Schalungsebene.", "Über die geschalten Seitenflächen kann die Druckkraft nur eingeschränkt eingeleitet werden – der Widerstand sinkt."),
    q(3, "15", "Welche Bedeutung hat die Lage des kritischen Rundschnitts?", "Rechengröße, an Versuchen kalibriert",
      [], ["Sie gibt den tatsächlichen Riss genau wieder", "Sie entspricht dem Bewehrungsende"], ["Sie ist die Lage des Druckrings", "Sie liegt immer am Stützenanschnitt"],
      "Empirisches Konzept.", "Der Rundschnitt hat keine physikalische Bedeutung; zusammen mit dem Widerstand ergibt er einen an Versuchen kalibrierten Rechenwert."),
    q(3, "16", "Was gilt bei einer eingelassenen Stahlplatte als Lasteinleitung?", "Die wirksame Nutzhöhe ist kleiner",
      [], ["Der Rundschnitt entfällt", "Die Nutzhöhe ist größer"], ["Der Abstand wird $3d$", "Es gilt immer $\\beta = 1{,}0$"],
      "Die Platte sitzt in der Decke.", "Eine eingelassene Stahlplatte verkürzt den Hebelarm – $d$ ist entsprechend abzumindern."),
    q(3, "22", "Wie wird eine Öffnung mit $l_1 > l_2$ angesetzt?", "Mit der Ersatzbreite $\\sqrt{l_1\\,l_2}$",
      [], ["Mit der vollen Breite $l_1$", "Gar nicht – sie zählt nicht"], ["Mit der kleineren Breite $l_2$", "Mit dem Mittelwert $(l_1 + l_2)/2$"],
      "Geometrisches Mittel.", "Liegt die längere Seite quer, wird die Öffnung mit $\\sqrt{l_1\\,l_2}$ berücksichtigt."),
    q(3, "13", "Wodurch wird die ungleichmäßige Beanspruchung am Rundschnitt erfasst?", "Durch den Lasterhöhungsfaktor $\\beta$",
      [], ["Durch einen größeren Abstand des Rundschnitts", "Durch eine kleinere Nutzhöhe"], ["Durch den Teilsicherheitsbeiwert $\\gamma_c$", "Durch den Maßstabsfaktor $k$"],
      "Thema von Teil 2.", "Die örtlich höhere Beanspruchung wird über $\\beta \\ge 1$ berücksichtigt."),
]

# ---------------------------------------------------------------- Übungsaufgaben
AUFGABEN = [
    {"titel": "Kritischer Rundschnitt einer Rechteckstütze", "teil": T,
     "text": "Eine Innenstütze $#c1:0#/#c2:0#\\,\\mathrm{cm}$ trägt eine Flachdecke mit den Nutzhöhen $d_x = #dx:0#\\,\\mathrm{mm}$ und $d_y = #dy:0#\\,\\mathrm{mm}$ (Stäbe Ø#phi:0#). Bestimmen Sie die mittlere Nutzhöhe, den Stützenumfang $u_0$ und den kritischen Rundschnitt $u_1$.",
     "params": {"c1": {"werte": [25, 30, 35, 40, 45]}, "c2": {"werte": [30, 40, 50, 60]}, "dx": {"min": 180, "max": 300, "step": 5}, "phi": {"werte": [10, 12, 14, 16]}},
     "schritte": [
         {"titel": "Mittlere Nutzhöhe", "folie": "17", "formel": ["d = \\dfrac{d_x + d_y}{2}"],
          "einsetzen": [r"d = \dfrac{#dx:0# + #dy:0#}{2} = #d:1#\,\mathrm{mm}"],
          "werte": [{"id": "dy", "expr": "dx - phi", "d": 0}, {"id": "d", "expr": "(dx + dy)/2", "d": 1, "frage": True, "label": "d", "einheit": "mm"}]},
         {"titel": "Umfang der Stütze", "folie": "18", "formel": ["u_0 = 2\\,(c_1 + c_2)"],
          "einsetzen": [r"u_0 = 2 \cdot (#c1:0# + #c2:0#) = #u0:0#\,\mathrm{cm}"],
          "werte": [{"id": "u0", "expr": "2*(c1 + c2)", "d": 0, "frage": True, "label": "u_0", "einheit": "cm"}]},
         {"titel": "Kritischer Rundschnitt", "folie": "17–18", "text": "Gerade Abschnitte wie $u_0$, dazu vier Viertelkreise mit Radius $2d$ – zusammen ein Vollkreis.",
          "formel": ["u_1 = u_0 + 2\\pi \\cdot 2d = u_0 + 4\\pi\\,d"],
          "einsetzen": [r"u_1 = #u0:0#\,\mathrm{cm} + 4\pi \cdot #dcm:2#\,\mathrm{cm} = #u1:1#\,\mathrm{cm} = #u1m:2#\,\mathrm{m}"],
          "werte": [{"id": "dcm", "expr": "d/10", "d": 2}, {"id": "u1", "expr": "u0 + 4*Math.PI*dcm", "d": 1, "frage": True, "label": "u_1", "einheit": "cm"},
                    {"id": "u1m", "expr": "u1/100", "d": 2}]},
     ]},
    {"titel": "Rundschnitt an Rund-, Rand- und Eckstütze", "teil": T,
     "text": "Die mittlere Nutzhöhe einer Flachdecke beträgt $d = #d:0#\\,\\mathrm{mm}$. Bestimmen Sie den kritischen Rundschnitt für eine runde Innenstütze mit $D = #D:0#\\,\\mathrm{cm}$, eine bündig am Rand stehende Randstütze $#c:0#/#c:0#\\,\\mathrm{cm}$ und eine Eckstütze gleicher Größe.",
     "params": {"d": {"min": 180, "max": 300, "step": 5}, "D": {"werte": [30, 35, 40, 45, 50]}, "c": {"werte": [25, 30, 35, 40]}},
     "schritte": [
         {"titel": "Rundstütze", "folie": "18", "text": "Kreis mit dem Radius $D/2 + 2d$.", "formel": ["u_1 = \\pi\\,(D + 4d)"],
          "einsetzen": [r"u_1 = \pi \cdot (#D:0# + 4 \cdot #dcm:1#)\,\mathrm{cm} = #uR:1#\,\mathrm{cm}"],
          "werte": [{"id": "dcm", "expr": "d/10", "d": 1}, {"id": "uR", "expr": "Math.PI*(D + 4*dcm)", "d": 1, "frage": True, "label": "u_{1,rund}", "einheit": "cm"}]},
         {"titel": "Randstütze", "folie": "20", "text": "Der Rundschnitt endet am freien Rand: drei Stützenseiten (zwei senkrecht, eine parallel zum Rand) und zwei Viertelkreise.",
          "formel": ["u_1 = 2\\,c_1 + c_2 + 2\\pi\\,d"],
          "einsetzen": [r"u_1 = 2 \cdot #c:0# + #c:0# + 2\pi \cdot #dcm:1# = #uRa:1#\,\mathrm{cm}"],
          "werte": [{"id": "uRa", "expr": "3*c + 2*Math.PI*dcm", "d": 1, "frage": True, "label": "u_{1,Rand}", "einheit": "cm"}]},
         {"titel": "Eckstütze", "folie": "20", "text": "Zwei Stützenseiten und ein Viertelkreis.", "formel": ["u_1 = c_1 + c_2 + \\pi\\,d"],
          "einsetzen": [r"u_1 = #c:0# + #c:0# + \pi \cdot #dcm:1# = #uE:1#\,\mathrm{cm}"],
          "werte": [{"id": "uE", "expr": "2*c + Math.PI*dcm", "d": 1, "frage": True, "label": "u_{1,Ecke}", "einheit": "cm"}]},
         {"titel": "Vergleich mit einer Innenstütze", "folie": "20", "text": "Der Randfall darf nicht größer sein als der Rundschnitt einer gleich großen Innenstütze.",
          "formel": ["u_{1,innen} = 4\\,c + 4\\pi\\,d"],
          "einsetzen": [r"u_{1,innen} = 4 \cdot #c:0# + 4\pi \cdot #dcm:1# = #uI:1#\,\mathrm{cm} \quad (\text{Rand: } #pR:0#\,\%,\ \text{Ecke: } #pE:0#\,\%)"],
          "werte": [{"id": "uI", "expr": "4*c + 4*Math.PI*dcm", "d": 1}, {"id": "pR", "expr": "uRa/uI*100", "d": 0}, {"id": "pE", "expr": "uE/uI*100", "d": 0}]},
     ]},
    {"titel": "Randabstand und Öffnung", "teil": T,
     "text": "Eine Stütze steht $a_R = #aR:0#\\,\\mathrm{cm}$ vom freien Deckenrand entfernt; in $a_O = #aO:0#\\,\\mathrm{cm}$ Abstand vom Stützenrand liegt eine Öffnung $l_1/l_2 = #l1:0#/#l2:0#\\,\\mathrm{cm}$ ($l_1$ radial zur Stütze). Die Decke hat $d = #d:0#\\,\\mathrm{mm}$. Prüfen Sie, ob Rand- und Öffnungsregel greifen, und geben Sie die Ersatzbreite der Öffnung an.",
     "params": {"aR": {"min": 40, "max": 120, "step": 5}, "aO": {"min": 60, "max": 220, "step": 10}, "l1": {"werte": [30, 40, 60, 80]}, "l2": {"werte": [30, 40, 50]}, "d": {"min": 180, "max": 280, "step": 10}},
     "schritte": [
         {"titel": "Randabstand", "folie": "20", "formel": ["a_R \\le 3d \\;\\Rightarrow\\; \\text{Randfall}"],
          "einsetzen": [r"3d = 3 \cdot #dcm:1# = #d3:1#\,\mathrm{cm}",
                        {"wenn": "aR <= d3", "t": r"\quad a_R = #aR:0#\,\mathrm{cm} \le 3d \;\Rightarrow\; \text{Randfall: Rundschnitt zum Rand führen}"},
                        {"wenn": "aR > d3", "t": r"\quad a_R = #aR:0#\,\mathrm{cm} > 3d \;\Rightarrow\; \text{Normalfall wie Innenstütze}"}],
          "werte": [{"id": "dcm", "expr": "d/10", "d": 1}, {"id": "d3", "expr": "3*dcm", "d": 1, "frage": True, "label": "3d", "einheit": "cm"}]},
         {"titel": "Öffnung berücksichtigen?", "folie": "21", "formel": ["a_O \\le 6d"],
          "einsetzen": [r"6d = 6 \cdot #dcm:1# = #d6:1#\,\mathrm{cm}",
                        {"wenn": "aO <= d6", "t": r"\quad a_O = #aO:0#\,\mathrm{cm} \le 6d \;\Rightarrow\; \text{Rundschnitt abmindern}"},
                        {"wenn": "aO > d6", "t": r"\quad a_O = #aO:0#\,\mathrm{cm} > 6d \;\Rightarrow\; \text{Öffnung ohne Einfluss}"}],
          "werte": [{"id": "d6", "expr": "6*dcm", "d": 1, "frage": True, "label": "6d", "einheit": "cm"}]},
         {"titel": "Ersatzbreite der Öffnung", "folie": "22", "text": "Für $l_1 \\le l_2$ zählt die Breite $l_1$, für $l_1 > l_2$ das geometrische Mittel.",
          "formel": ["b_O = l_1 \\ (l_1 \\le l_2), \\qquad b_O = \\sqrt{l_1\\,l_2} \\ (l_1 > l_2)"],
          "einsetzen": [{"wenn": "l1 <= l2", "t": r"l_1 = #l1:0# \le l_2 = #l2:0# \;\Rightarrow\; b_O = #bO:1#\,\mathrm{cm}"},
                        {"wenn": "l1 > l2", "t": r"l_1 = #l1:0# > l_2 = #l2:0# \;\Rightarrow\; b_O = \sqrt{#l1:0# \cdot #l2:0#} = #bO:1#\,\mathrm{cm}"}],
          "werte": [{"id": "bO", "expr": "l1 <= l2 ? l1 : Math.sqrt(l1*l2)", "d": 1, "frage": True, "label": "b_O", "einheit": "cm"}]},
     ]},
]


def main():
    d = json.loads(ZIEL.read_text(encoding="utf-8"))
    d["status"] = "teilweise"
    d["statusText"] = "Skript Teil 1 (Grundlagen und kritischer Rundschnitt) ist eingearbeitet – Folien wie im Skript. Weitere Teile folgen."
    d["teile"] = TEILE
    d["karten"] = [{"v": v, "r": r, "folie": f, "teil": T} for f, v, r in KARTEN]
    d["formeln"] = [{**x, "teil": T} for x in FORMELN]
    d["paare"] = [{"a": a, "b": b, "folie": f, "teil": T} for a, b, f in PAARE]
    d["mindmap"] = MINDMAP
    d["quiz"] = QUIZ
    d["aufgaben"] = AUFGABEN
    ZIEL.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Durchstanzen Teil 1: {len(QUIZ)} Quizfragen, {len(KARTEN)} Karten, {len(FORMELN)} Formeln, {len(PAARE)} Paare, {len(AUFGABEN)} Aufgaben")


if __name__ == "__main__":
    main()

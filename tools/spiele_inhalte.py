"""Inhalte für die Lernspiele: Abläufe zum Sortieren und Fachbegriffe für Kreuzworträtsel und Bingo.

Die Lernspiele „Ablauf sortieren“ nutzen zusätzlich automatisch die Schritte der Übungsaufgaben und Buchbeispiele,
„Formel-Puzzle“ die Formelsammlung, „Was wäre wenn?“ die Buchbeispiele und „Duell“ den Quizpool.
Hier stehen nur die von Hand formulierten Abläufe und Begriffe (eigene Formulierungen nach den Skripten).

Aufruf: python tools/spiele_inhalte.py   (läuft in alle.py nach allen Inhalts-Skripten)
"""
import json
from pathlib import Path

INHALT = Path(__file__).resolve().parent.parent / "content"

ABLAEUFE = {
    "torsion": [
        {"titel": "Torsionsbemessung nach DIN EN 1992-1-1", "quelle": "Skript Torsion Teil 5", "schritte": [
            "Schnittgrößen $T_{Ed}$, $V_{Ed}$, $M_{Ed}$ ermitteln",
            "Ersatzhohlkasten festlegen: $t_{ef}$, $A_k$, $u_k$",
            "Druckstrebenwinkel $\\theta$ wählen",
            "Druckstrebe prüfen: Interaktion $T_{Ed}/T_{Rd,max} + V_{Ed}/V_{Rd,max} \\le 1$",
            "Torsionsbügel $a_{sw}/s$ bemessen und zur Querkraft addieren",
            "Torsionslängsbewehrung $\\sum A_{sl}$ bemessen und mit der Biegezugbewehrung kombinieren",
            "Konstruktive Regeln: geschlossene Bügel, Bügelabstand, Längsstäbe in den Ecken"]},
        {"titel": "Tragverhalten im Versuch", "quelle": "Skript Torsion Teil 2", "schritte": [
            "Ungerissener Zustand: Schubspannungen nach Elastizitätstheorie",
            "Erste Schrägrisse unter etwa 45° an den Seitenflächen",
            "Abfall der Torsionssteifigkeit im gerissenen Zustand",
            "Fachwerkwirkung: Betondruckstreben, Bügel und Längsstäbe",
            "Fließen der Bewehrung bzw. Versagen der Druckstreben"]},
        {"titel": "Bemessung eines Bauteils mit Torsion (Rechenweg)", "quelle": "Buchbeispiele", "schritte": [
            "Lasten und Auflagerkräfte",
            "Biegebemessung",
            "Querkraftbemessung",
            "Torsionsbemessung",
            "Interaktionsnachweis",
            "Konstruktive Durchbildung"]},
    ],
    "flachdecken": [
        {"titel": "Gurtstreifenverfahren", "quelle": "Skript Flachdecken Teil 1 und 2", "schritte": [
            "Anwendungsgrenze prüfen: $0{,}8 \\le l_x/l_y \\le 1{,}25$",
            "Ersatzträger je Richtung mit der vollen Last bilden",
            "Feld- und Stützmomente mit Tabellenbeiwerten berechnen",
            "Randmoment mit dem $c_o$-$c_u$-Verfahren bestimmen",
            "Momente mit den Verteilungsfaktoren auf Gurt- und Feldstreifen verteilen",
            "Biegebewehrung je Meter bemessen",
            "Stützenkräfte über Lasteinzugsflächen und Mindestmomente prüfen"]},
        {"titel": "Randmoment am Deckenrand", "quelle": "Skript Flachdecken Teil 2", "schritte": [
            "Beiwerte $\\alpha$ bzw. $\\psi$ und $\\beta$ bzw. $\\lambda$ aus $d_s/l_2$",
            "Volleinspannmoment $M^{(0)}_{Rd}$",
            "Stützensteifigkeit $I_S$",
            "Mitwirkende Breite $b_m$ und Riegelsteifigkeit $I_R$",
            "Verteilungsbeiwerte $c_o$ und $c_u$",
            "Randmoment $M_{R,d}$"]},
        {"titel": "Stützenkraft und Mindestmoment", "quelle": "Skript Flachdecken Teil 2", "schritte": [
            "Querkraft-Nulldurchgänge unter Volllast bestimmen",
            "Lastscheiden als Grenzen der Einzugsfläche zeichnen",
            "Einzugsfläche der Stütze berechnen",
            "Stützenkraft $V_{Ed} = A \\cdot (g_d + q_d)$",
            "Mindestmoment $m_{Ed} = \\eta \\cdot V_{Ed}$ nach Stützenlage",
            "Mit dem Moment aus dem Gurtstreifenverfahren vergleichen"]},
    ],
    "durchstanzen": [
        {"titel": "Durchstanznachweis", "quelle": "Skript Durchstanzen Teil 1, Folie 14", "schritte": [
            "Kritischen Rundschnitt $u_1$ im Abstand $2d$ ermitteln",
            "Lasterhöhungsfaktor $\\beta$ bestimmen",
            "Einwirkung $v_{Ed} = \\beta V_{Ed}/(u_1 d)$ berechnen",
            "Durchstanzwiderstand $v_{Rd,c}$ ohne Durchstanzbewehrung",
            "Vergleich $v_{Ed} \\le v_{Rd,c}$",
            "Falls nicht erfüllt: Längsbewehrung oder Abmessungen anpassen bzw. Durchstanzbewehrung"]},
        {"titel": "Rissbildung bis zum Durchstanzversagen", "quelle": "Skript Durchstanzen Teil 1, Folie 9", "schritte": [
            "Biegerisse in der Platte",
            "Schräg zur Stütze geneigte Schubrisse",
            "Rissspitzen laufen zum Stützenanschnitt",
            "Restdruckzone unter Druck- und Scherbeanspruchung",
            "Kegelstumpfförmiger Körper löst sich"]},
        {"titel": "Sektorenmethode", "quelle": "Skript Durchstanzen Teil 2, Folie 11–13", "schritte": [
            "Lasteinzugsfläche $A_{LE}$ über die Lastscheiden begrenzen",
            "Jeden Quadranten in 3–4 Sektoren teilen",
            "Sektorflächen $A_i$ und Teilumfänge $u_i$ bestimmen",
            "Sektorbeanspruchung $v_{Ed,i} = e_d A_i/(u_i d)$",
            "Mittelwert $v_{Ed,m} = V_{Ed}/(u_1 d)$",
            "$\\beta = \\max(v_{Ed,i}/v_{Ed,m})$"]},
        {"titel": "Nutzhöhe und Rundschnitt", "quelle": "Skript Durchstanzen Teil 1", "schritte": [
            "Nutzhöhen $d_x$ und $d_y$ der beiden Lagen",
            "Mittlere Nutzhöhe $d = (d_x + d_y)/2$",
            "Stützenumfang $u_0$",
            "Rundschnitt im Abstand $2d$ mit gerundeten Ecken",
            "Abzüge für Rand ($\\le 3d$) und Öffnungen ($\\le 6d$)"]},

    {"titel": "Widerstandsnachweis ohne Durchstanzbewehrung", "quelle": "Skript Durchstanzen Teil 3, Folie 14", "schritte": [
        "$V_{Ed}$, $u_1$, $d$ und $\\beta$ übernehmen",
        "Maßstabsfaktor $k$ und Längsbewehrungsgrad $\\rho_l$",
        "Vorfaktor $C_{Rd,c}$ und ggf. $\\sigma_{cp}$",
        "$v_{Rd,c}$ berechnen, Mindestwert $v_{min}$ beachten",
        "$v_{Ed}$ mit $v_{Rd,c}$ vergleichen"]},
    {"titel": "Beispiel Innenstütze S-B-2", "quelle": "Skript Durchstanzen Teil 4, Folie 2", "schritte": [
        "System und Belastung der Flachdecke",
        "Lasteinzugsfläche und Bemessungsquerkraft",
        "Statische Nutzhöhen und kritischer Rundschnitt",
        "Lasterhöhungsbeiwert $\\beta$",
        "Durchstanznachweis und erforderliche Längsbewehrung",
        "Mindestmomente, Kollapsbewehrung und Bewehrungsskizze"]},
    ],
}

# Begriffe: Wort (für Kreuzworträtsel nur Buchstaben, Umlaute werden umgeschrieben) und Hinweis
BEGRIFFE = {
    "torsion": [
        ("Torsion", "Verdrehung eines Stabes um seine Längsachse"),
        ("Schubfluss", "Produkt aus Schubspannung und Wanddicke, im Hohlkasten konstant"),
        ("Hohlkasten", "Querschnittsform mit besonders großer Torsionssteifigkeit"),
        ("Ersatzhohlkasten", "Dünnwandiges Modell eines Vollquerschnitts für die Bemessung"),
        ("Kernfläche", "Von der Mittellinie der Wände eingeschlossene Fläche $A_k$"),
        ("Wanddicke", "$t_{ef}$ des Ersatzhohlkastens"),
        ("Druckstrebe", "Schräger Betonstab im Fachwerkmodell"),
        ("Bügel", "Geschlossene Querbewehrung, die Torsion aufnimmt"),
        ("Längsbewehrung", "Über den Umfang verteilte Stäbe für die Torsions-Längszugkraft"),
        ("Verwölbung", "Axiale Verschiebung der Querschnittspunkte bei Torsion"),
        ("Interaktion", "Gemeinsamer Nachweis der Druckstrebe für Querkraft und Torsion"),
        ("Fachwerk", "Tragmodell aus Druckstreben und Zugbändern"),
        ("Gleichgewicht", "Torsionsart, die für das Gleichgewicht erforderlich ist"),
        ("Verträglichkeit", "Torsionsart, die nur aus behinderter Verdrehung entsteht"),
        ("Bredt", "Name der Formeln für dünnwandige geschlossene Querschnitte"),
        ("Umfang", "$u_k$: Länge der Mittellinie des Ersatzhohlkastens"),
        ("Drillsteifigkeit", "Widerstand eines Querschnitts gegen Verdrehen"),
        ("Konsole", "Seitlicher Auflagervorsprung, der Torsion erzeugt"),
        ("Querkraft", "Kraft senkrecht zur Stabachse, interagiert mit Torsion"),
        ("Rissbildung", "Ursache für den Steifigkeitsabfall im Zustand II"),
    ],
    "flachdecken": [
        ("Flachdecke", "Platte direkt auf Stützen, ohne Unterzüge"),
        ("Pilzdecke", "Punktgestützte Platte mit verstärktem Stützenkopf"),
        ("Unterzugdecke", "Platte auf Unterzügen zwischen den Stützen"),
        ("Gurtstreifen", "Streifen über der Stützenachse mit den größten Stützmomenten"),
        ("Feldstreifen", "Mittlerer Streifen eines Feldes, Breite $0{,}6\\,l$"),
        ("Ersatzrahmen", "Rahmen aus Plattenstreifen und Stützen je Richtung"),
        ("Lastscheide", "Linie mit Querkraft null, Grenze der Einzugsfläche"),
        ("Einzugsfläche", "Fläche, deren Last eine Stütze aufnimmt"),
        ("Randmoment", "Moment am Deckenrand aus der Einspannung in die Randstütze"),
        ("Mindestmoment", "$\\eta \\cdot V_{Ed}$ an der Stütze"),
        ("Stützmoment", "Negatives Moment über der Stütze"),
        ("Feldmoment", "Positives Moment in Feldmitte"),
        ("Nutzhöhe", "Abstand von der Druckkante bis zur Zugbewehrung"),
        ("Durchlaufträger", "Ersatzsystem mit mehreren Feldern"),
        ("Riegel", "Plattenstreifen als Balken im Ersatzrahmen"),
        ("Steifigkeit", "$E \\cdot I$, bestimmt die Momentenverteilung"),
        ("Querbewehrung", "Mindestens 20 % der Längsbewehrung"),
        ("Verteilungsfaktor", "Zahl wie 2,1 oder 0,84 für die Streifenmomente"),
        ("Hauptmoment", "Größtes bzw. kleinstes Moment in einem Punkt"),
        ("Durchbiegung", "Neben Durchstanzen maßgebend für die Deckendicke"),
    ],
    "durchstanzen": [
        ("Durchstanzen", "Lokales Querkraftversagen der Platte an der Stütze"),
        ("Rundschnitt", "Nachweisschnitt im Abstand $2d$ um die Stütze"),
        ("Druckring", "Umlaufende Druckkräfte an der Plattenunterseite"),
        ("Bruchkegel", "Ausbruchkörper mit 30° bis 35° Neigung"),
        ("Sektorenmethode", "Verfahren für $\\beta$ über Teilflächen der Einzugsfläche"),
        ("Lastscheide", "Linie mit $V_{Ed} = 0$"),
        ("Kollapsbewehrung", "Untere Stäbe durch die Stütze gegen fortschreitenden Einsturz"),
        ("Mindestmoment", "$\\eta \\cdot V_{Ed}$ zur Sicherung des Durchstanzwiderstands"),
        ("Ausmitte", "Abstand des Lastschwerpunkts von der Stützenmitte"),
        ("Öffnung", "Deckendurchbruch, der den Rundschnitt verkleinert"),
        ("Randstütze", "Stütze am freien Deckenrand, konstant $\\beta = 1{,}40$"),
        ("Eckstütze", "Stütze in der Deckenecke, konstant $\\beta = 1{,}50$"),
        ("Innenstütze", "Stütze im Deckeninneren, konstant $\\beta = 1{,}10$"),
        ("Wandende", "Lasteinleitung mit $\\beta = 1{,}35$"),
        ("Wandecke", "Lasteinleitung mit $\\beta = 1{,}20$"),
        ("Nutzhöhe", "$d = (d_x + d_y)/2$"),
        ("Maßstabsfaktor", "$k = 1 + \\sqrt{200/d}$"),
        ("Bewehrungsgrad", "$\\rho_l$ der oberen Längsbewehrung"),
        ("Gretzenbach", "Tiefgarage, Einsturz 2004"),
        ("Stützenkopf", "Verstärkung, die den Bruchkegel vergrößert"),
        ("Schubriss", "Schräger Riss Richtung Stütze vor dem Bruch"),
        ("Exzentrizität", "Anderes Wort für Ausmitte $e$"),
        ("Vorfaktor", "$C_{Rd,c}$, allgemein 0,12"),
        ("Resttragfähigkeit", "Ziel der Kollapsbewehrung"),
        ("Normalspannung", "$\\sigma_{cp}$, Druck positiv"),
    ],
}


def main():
    for f in sorted(INHALT.glob("0*.json")):
        if f.name.endswith(".edits.json"):
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        if d["id"] in ABLAEUFE:
            d["ablaeufe"] = ABLAEUFE[d["id"]]
        if d["id"] in BEGRIFFE:
            d["begriffe"] = [{"w": w, "h": h} for w, h in BEGRIFFE[d["id"]]]
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Spiele-Inhalte:", {k: (len(ABLAEUFE.get(k, [])), len(BEGRIFFE.get(k, []))) for k in BEGRIFFE})


if __name__ == "__main__":
    main()

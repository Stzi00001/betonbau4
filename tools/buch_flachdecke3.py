"""Übung Flachdecke 2: Platte mit Kragrand, 2 × 2 Felder (6,0 / 5,0 m), Linienlager in Achse 3.

Vorlage ist eine Übungsausarbeitung nach ÖNORM B 1992-1-1 (Österreich). Hier neu gerechnet nach DIN EN 1992-1-1 mit NA
und dem Vorgehen im Skript (Gurtstreifenverfahren mit 2,10 / 1,40 / 0,50 bzw. 1,25 / 0,84, Lasteinzugsflächen über
Durchlauffaktoren, Mindestmomente, Durchstanzen mit β nach NA). Texte in eigenen Worten.
Läuft nach buch_uebungen.py (hängt an die Flachdecken-Beispiele an).
"""
import json
from pathlib import Path

CONTENT = Path(__file__).resolve().parent.parent / "content"
MN2 = r"\,\mathrm{MN/m^2}"
KNM = r"\,\mathrm{kNm/m}"
SF = "Skript Flachdecken Teil 2"
SD = "Skript Durchstanzen"
A1, A2, A3, A4, A5, A6 = ("1 Baustoffe, Nutzhöhen, Lasten", "2 Schnittgrößen (Ersatzträger)", "3 Verteilung auf die Streifen",
                          "4 Biegebemessung", "5 Stützenkräfte und Mindestmoment", "6 Durchstanzen")
LXS = "dltk([lx, lx], lu, 0)"
LYS = "dltk([ly, ly], lu, lu)"
# Positionen: (Kürzel, Art s/f, Index, Beschriftung)
PX = [("1", "s", 0, "Stütze 1 (Krag)"), ("I", "f", 0, "Feld 1–2"), ("2", "s", 1, "Stütze 2"), ("II", "f", 1, "Feld 2–3")]
PY = [("a", "s", 0, "Stütze a/c (Krag)"), ("I", "f", 0, "Feld a–b"), ("b", "s", 1, "Stütze b")]
K = {"G": {"s": 2.10, "f": 1.25}, "N": {"s": 1.40, "f": 1.25}, "F": {"s": 0.50, "f": 0.84}}
STR = {"G": "innerer Gurtstreifen", "N": "äußerer Gurtstreifen", "F": "Feldstreifen"}
WORTLAUT = {"quelle": "Übung", "wert": "Ausgangswert", "werte": "Ausgangswerte", "hinweis": "Hinweis", "seite": "Seite"}


def kz(v):
    return f"{v:.2f}".replace(".", "{,}")


def tabelle(kopf, zeilen):
    n = len(kopf)
    return (r"\begin{array}{l|" + "r" * n + r"}" + " & " + " & ".join(r"\text{" + k + "}" for k in kopf) + r"\\ \hline "
            + r" \\ ".join((z[1:] if z.startswith("§") else r"\text{" + z + "}") + " & " + " & ".join(w) for z, w in zeilen) + r"\end{array}")


def momente(r, pos, sys_):
    w, zeilen = [], [(r"§f_g", []), (r"§f_q", []), (r"§m_{Ed}\ [\mathrm{kNm/m}]", [])]
    for k, art, i, _ in pos:
        key = "s" if art == "s" else "f"
        w += [{"id": f"f{r}{k}g", "expr": f"{sys_}.g.{key}[{i}]", "d": 3}, {"id": f"f{r}{k}q", "expr": f"{sys_}.q.{key}[{i}]", "d": 3},
              {"id": f"m{r}{k}", "expr": f"gd*f{r}{k}g + qd*f{r}{k}q", "d": 2}]
        zeilen[0][1].append(f"#f{r}{k}g:3#"); zeilen[1][1].append(f"#f{r}{k}q:3#"); zeilen[2][1].append(f"#m{r}{k}:1#")
    return w, tabelle([b for *_, b in pos], zeilen)


def streifen(r, pos):
    w, zeilen = [], []
    for z in "GNF":
        werte = []
        for k, art, _, _ in pos:
            f = K[z][art]
            w.append({"id": f"s{r}{z}{k}", "expr": f"{f}*m{r}{k}", "d": 1})
            werte.append(f"{kz(f)} \\cdot #m{r}{k}:1# = #s{r}{z}{k}:1#" if False else f"#s{r}{z}{k}:1#")
        zeilen.append((f"{STR[z]} ({' / '.join(f'{K[z][a]:.2f}'.replace('.', ',') for _, a, _, _ in pos)})", werte))
    return w, tabelle([b for *_, b in pos], zeilen)


def bemessung(r, pos, d_id, dcm_id):
    w, zeilen = [], []
    for z in "GNF":
        mu, om, a_ = [], [], []
        for k, art, _, _ in pos:
            p = f"b{r}{z}{k}"
            w += [{"id": p + "u", "expr": f"Math.abs(s{r}{z}{k})/1000/(fcd*{d_id}*{d_id})", "d": 3},
                  {"id": p + "Z", "expr": f"Math.max(0.01, Math.min(Math.round({p}u*100 + 1e-9)/100, 0.37))", "d": 2},
                  {"id": p + "w", "expr": f"tafelZeile({p}Z).w", "d": 4},
                  {"id": p + "a", "expr": f"{p}w*100*{dcm_id}*fcd/435", "d": 2}]
            mu.append(f"#{p}u:3#"); om.append(f"#{p}w:4#"); a_.append(f"#{p}a:2#")
        zeilen += [(r"§\text{" + STR[z] + r":}\ \mu_{Eds}", mu), (r"§\omega\ (\text{Zeile gerundet})", om), (r"§a_{s,erf}\ [\mathrm{cm^2/m}]", a_)]
    return w, tabelle([b for *_, b in pos], zeilen)


WMX, TMX = momente("x", PX, LXS)
WMY, TMY = momente("y", PY, LYS)
WSX, TSX = streifen("x", PX)
WSY, TSY = streifen("y", PY)
WBX, TBX = bemessung("x", PX, "dx", "dxcm")
WBY, TBY = bemessung("y", PY, "dy", "dycm")

# Stützen: (Name, Achse x-Index, Achse y-Index, Lage, β)
STUETZEN = [("A", 0, 0, "Eckstütze", 1.5), ("B", 1, 0, "Randstütze", 1.4), ("C", 0, 1, "Randstütze", 1.4), ("D", 1, 1, "Innenstütze", 1.1)]
W_V = []
for n, ix, iy, _, _ in STUETZEN:
    W_V += [{"id": f"V{n}g", "expr": f"{LXS}.g.r[{ix}]*{LYS}.g.r[{iy}]", "d": 2}, {"id": f"V{n}q", "expr": f"{LXS}.q.r[{ix}]*{LYS}.q.r[{iy}]", "d": 2},
            {"id": f"V{n}", "expr": f"gd*V{n}g + qd*V{n}q", "d": 1}]
T_V = tabelle(["A (1/c)", "B (2/c)", "C (1/b)", "D (2/b)"],
              [(r"§A_g = r_{g,x}\,r_{g,y}\ [\mathrm{m^2}]", [f"#V{n}g:2#" for n, *_ in STUETZEN]),
               (r"§A_q = r_{q,x}\,r_{q,y}\ [\mathrm{m^2}]", [f"#V{n}q:2#" for n, *_ in STUETZEN]),
               (r"§V_{Ed}\ [\mathrm{kN}]", [f"#V{n}:1#" for n, *_ in STUETZEN])])

W_RAND = []
for n, _, _, _, b in STUETZEN[:3]:
    W_RAND += [{"id": f"vE{n}", "expr": f"{b}*V{n}/1000/(u1*d)", "d": 3}]
T_RAND = tabelle(["A (Ecke)", "B (Rand)", "C (Rand)"],
                 [(r"§\beta", [kz(b) for *_, b in STUETZEN[:3]]), (r"§V_{Ed}\ [\mathrm{kN}]", [f"#V{n}:1#" for n, *_ in STUETZEN[:3]]),
                  (r"§v_{Ed}\ [\mathrm{MN/m^2}]", [f"#vE{n}:3#" for n, *_ in STUETZEN[:3]]),
                  (r"§v_{Rd,c}\ [\mathrm{MN/m^2}]", ["#vRcR:3#"] * 3)])

SCHRITTE = [
    {"abschnitt": A1, "seite": 3, "titel": "Betondeckung, Nutzhöhen und Baustoffe", "skript": f"{SF}; DIN EN 1992-1-1/NA, 4.4.1",
     "frage": "Bestimme $c_{nom}$ für #xk# (Ø12 oben/unten), die Nutzhöhen $d_x$ (äußere Lage, größere Spannweite) und $d_y$ sowie $f_{cd}$ und $f_{yd}$.",
     "formel": [r"c_{nom} = \max(c_{min,b};\ c_{min,dur}) + \Delta c_{dev}, \qquad d_x = h - c_{nom} - \dfrac{\phi}{2}, \qquad d_y = d_x - \phi",
                r"f_{cd} = 0{,}85\,\dfrac{f_{ck}}{1{,}5}, \qquad f_{yd} = \dfrac{500}{1{,}15}"],
     "einsetzen": [r"c_{nom} = \max(12;\ #cdur:0#) + #dc:0# = #cnom:0#\,\mathrm{mm}",
                   r"d_x = #hmm:0# - #cnom:0# - 6 = #dxmm:0#\,\mathrm{mm}, \qquad d_y = #dxmm:0# - 12 = #dymm:0#\,\mathrm{mm}",
                   r"f_{cd} = 0{,}85 \cdot \dfrac{#fck:0#}{1{,}5} = #fcd:1#\,\mathrm{N/mm^2}, \qquad f_{yd} = 435\,\mathrm{N/mm^2}"],
     "notiz": "Die Vorlage ist nach ÖNORM gerechnet (B550A, c_min,dur = 15 mm, Δc_dev = 5 mm). In Deutschland: B500 und nach NA für XC1 c_min,dur = 10 mm, Δc_dev = 10 mm.",
     "pruefen": [{"id": "cnom", "label": "c_{nom}", "einheit": "mm"}, {"id": "dxmm", "label": "d_x", "einheit": "mm"}],
     "werte": [{"id": "fck", "expr": "FCK(beton)", "d": 0}, {"id": "hmm", "expr": "h*1000", "d": 0}, {"id": "cdur", "expr": "expo(xk).cdur", "d": 0},
               {"id": "dc", "expr": "expo(xk).dc", "d": 0}, {"id": "cnom", "expr": "Math.max(12, cdur) + dc", "d": 0},
               {"id": "dxmm", "expr": "hmm - cnom - 6", "d": 0}, {"id": "dymm", "expr": "dxmm - 12", "d": 0},
               {"id": "dx", "expr": "dxmm/1000", "d": 3}, {"id": "dy", "expr": "dymm/1000", "d": 3}, {"id": "dxcm", "expr": "dxmm/10", "d": 1},
               {"id": "dycm", "expr": "dymm/10", "d": 1}, {"id": "fcd", "expr": "Math.round(0.85*fck/1.5*10)/10", "d": 1}]},
    {"abschnitt": A1, "seite": 4, "titel": "Biegeschlankheit", "skript": "DIN EN 1992-1-1/NA, 7.4.2",
     "frage": "Prüfe die Deckendicke über die Biegeschlankheit (Flachdecke $K = 1{,}2$, maßgebend die größere Stützweite).",
     "formel": [r"\dfrac{l}{d} \le K \cdot 35, \qquad \dfrac{l}{d} \le \dfrac{K^2 \cdot 150}{l}\ \text{(Trennwände)}"],
     "einsetzen": [r"\dfrac{#lx:2#}{#dx:3#} = #schl:1# \;\le\; \min\!\left(1{,}2 \cdot 35;\ \dfrac{1{,}2^2 \cdot 150}{#lx:2#}\right) = #schlz:1#",
                   {"wenn": "schl <= schlz", "t": r"\quad\checkmark\ h = #hmm:0#\,\mathrm{mm}\ \text{reicht}"},
                   {"wenn": "schl > schlz", "t": r"\quad\Rightarrow\ \text{Platte dicker wählen oder Durchbiegung nachweisen}"}],
     "pruefen": [{"id": "schl", "label": "l/d", "einheit": ""}],
     "werte": [{"id": "schl", "expr": "lx/dx", "d": 1}, {"id": "schlz", "expr": "Math.min(1.2*35, 1.44*150/lx)", "d": 1}]},
    {"abschnitt": A1, "seite": 4, "titel": "Lasten und Bemessungswerte", "skript": f"{SF}",
     "frage": "Stelle $g_k$ und $q_k$ auf (Büro Kategorie B1 mit Trennwandzuschlag) und bilde $g_d$, $q_d$ und $e_d$.",
     "formel": [r"g_k = 25\,h + g_{k,2}, \qquad q_k = q_{k,1} + \Delta q_{Trennw}, \qquad e_d = 1{,}35\,g_k + 1{,}5\,q_k"],
     "einsetzen": [r"g_k = 25 \cdot #h:2# + #gk2:2# = #gk:2#\,\mathrm{kN/m^2}, \qquad q_k = #qk1:2# + #qk2:2# = #qk:2#\,\mathrm{kN/m^2}",
                   r"g_d = 1{,}35 \cdot #gk:2# = #gd:2#, \quad q_d = 1{,}5 \cdot #qk:2# = #qd:2#, \quad e_d = #ed:2#\,\mathrm{kN/m^2}"],
     "notiz": "Vorlage: Nutzlast 3,0 kN/m² nach ÖNORM (Kategorie B2). Nach DIN EN 1991-1-1/NA: Büroflächen B1 = 2,0 kN/m² plus Trennwandzuschlag 1,2 kN/m².",
     "pruefen": [{"id": "gk", "label": "g_k", "einheit": "kN/m²"}, {"id": "ed", "label": "e_d", "einheit": "kN/m²"}],
     "werte": [{"id": "gk", "expr": "25*h + gk2", "d": 2}, {"id": "qk", "expr": "qk1 + qk2", "d": 2}, {"id": "gd", "expr": "1.35*gk", "d": 3},
               {"id": "qd", "expr": "1.5*qk", "d": 2}, {"id": "ed", "expr": "gd + qd", "d": 2}]},

    {"abschnitt": A2, "seite": 5, "titel": "Ersatzträger in x-Richtung", "skript": f"{SF}, Ersatzträger",
     "frage": "Bestimme die Momente je Meter des Ersatzträgers in $x$: Kragarm $#lu:2#\\,\\mathrm{m}$ an Achse 1, zwei Felder $#lx:2#\\,\\mathrm{m}$, Linienlager in Achse 3 (gelenkig).",
     "text": "Ständige Last überall, Nutzlast feldweise ungünstig (auch auf dem Kragarm). Die Beiwerte $f$ gelten für eine Einheitslast von 1 kN/m.",
     "formel": [r"m_{Ed} = g_d\,f_g + q_d\,f_q, \qquad \text{Kragmoment: } f = -\dfrac{l_{\ddot{u}}^2}{2}"],
     "einsetzen": [TMX],
     "notiz": "Die Vorlage hat die Umhüllende mit einem Stabwerksprogramm (q = 3,0) ermittelt: −7,35 / 38,53 / −64,84 / 41,81 kNm/m. Mit q_k = 3,2 kN/m² liegen die Werte hier etwas höher.",
     "pruefen": [{"id": "mx2", "label": "m_{Ed,2}", "einheit": "kNm/m"}, {"id": "mxII", "label": "m_{Ed,2-3}", "einheit": "kNm/m"}],
     "werte": WMX},
    {"abschnitt": A2, "seite": 7, "titel": "Ersatzträger in y-Richtung", "skript": f"{SF}, Ersatzträger",
     "frage": "Bestimme die Momente des Ersatzträgers in $y$: Kragarme $#lu:2#\\,\\mathrm{m}$ an a und c, zwei Felder $#ly:2#\\,\\mathrm{m}$.",
     "formel": [r"m_{Ed} = g_d\,f_g + q_d\,f_q"],
     "einsetzen": [TMY, r"\text{Symmetrisch: Stütze c wie a, Feld b–c wie a–b.}"],
     "pruefen": [{"id": "myb", "label": "m_{Ed,b}", "einheit": "kNm/m"}],
     "werte": WMY},

    {"abschnitt": A3, "seite": 6, "titel": "Streifenmomente x-Richtung", "skript": f"{SF}, Verteilung auf die Streifen (Folie 14)",
     "frage": "Verteile die Momente je Meter mit den Faktoren aus dem Skript auf inneren und äußeren Gurtstreifen und Feldstreifen.",
     "text": "Stützmoment: 2,10 / 1,40 / 0,50; Feldmoment: 1,25 / 1,25 / 0,84. Das Kragmoment an Achse 1 wird wie ein Stützmoment verteilt.",
     "formel": [r"m_{Streifen} = k \cdot m_{Ed}"],
     "einsetzen": [TSX],
     "notiz": "Die Vorlage verteilt nach EC2 Anhang I pauschal 70/30 % (Stütze) bzw. 60/40 % (Feld) auf Gurt- und Feldstreifen; das Skript nutzt die Faktoren nach Heft 240 / Finckh.",
     "pruefen": [{"id": "sxG2", "label": "m_{G,2}", "einheit": "kNm/m"}],
     "werte": WSX},
    {"abschnitt": A3, "seite": 7, "titel": "Streifenmomente y-Richtung", "skript": f"{SF}, Verteilung auf die Streifen (Folie 14)",
     "frage": "Verteile die Momente in $y$ auf die Streifen.",
     "formel": [r"m_{Streifen} = k \cdot m_{Ed}"],
     "einsetzen": [TSY],
     "pruefen": [{"id": "syGb", "label": "m_{G,b}", "einheit": "kNm/m"}],
     "werte": WSY},

    {"abschnitt": A4, "seite": 8, "titel": "Biegebemessung x-Richtung", "skript": f"{SF}; mb-Tafel",
     "frage": "Bemesse alle Streifen in $x$ ($b = 1\\,\\mathrm{m}$, $d_x = #dxcm:1#\\,\\mathrm{cm}$).",
     "formel": [r"\mu_{Eds} = \dfrac{|m_{Ed}|}{b\,d^2\,f_{cd}} \;\rightarrow\; \omega, \qquad a_s = \dfrac{\omega\,b\,d\,f_{cd}}{f_{yd}}"],
     "einsetzen": [r"\text{z. B. Stütze 2, innerer Gurt: } \mu_{Eds} = \dfrac{#sxG2:1# \cdot 10^{-3}}{1 \cdot #dx:3#^2 \cdot #fcd:1#} = #bxG2u:3# \rightarrow \text{Zeile } #bxG2Z:2#,\ \omega = #bxG2w:4#,\ a_s = #bxG2a:2#\,\mathrm{cm^2/m}",
                   TBX],
     "notiz": "μ_Eds wird wie im Skript auf die nächste Zeile der mb-Tafel gerundet (ab 0,005 auf), ohne Interpolation. Felder und Kragrand bekommen mindestens die konstruktive Grundbewehrung.",
     "pruefen": [{"id": "bxG2a", "label": "a_{s,2}", "einheit": "cm²/m"}, {"id": "bxGIIa", "label": "a_{s,2-3}", "einheit": "cm²/m"}],
     "werte": WBX},
    {"abschnitt": A4, "seite": 11, "titel": "Biegebemessung y-Richtung", "skript": f"{SF}; mb-Tafel",
     "frage": "Bemesse die Streifen in $y$ ($d_y = #dycm:1#\\,\\mathrm{cm}$).",
     "formel": [r"\mu_{Eds} = \dfrac{|m_{Ed}|}{b\,d^2\,f_{cd}} \;\rightarrow\; \omega, \qquad a_s = \dfrac{\omega\,b\,d\,f_{cd}}{f_{yd}}"],
     "einsetzen": [TBY],
     "pruefen": [{"id": "byGba", "label": "a_{s,b}", "einheit": "cm²/m"}],
     "werte": WBY},

    {"abschnitt": A5, "seite": 13, "titel": "Stützenkräfte über die Durchlauffaktoren", "skript": f"{SF}, Lasteinzugsflächen",
     "frage": "Bestimme die Stützenkräfte A bis D aus den Auflagerkräften der beiden Ersatzträger (je Einheitslast, Kraglast eingeschlossen).",
     "text": "E und F liegen symmetrisch zu A und B. $r$ ist die Auflagerkraft des 1-m-Streifens für 1 kN/m.",
     "formel": [r"V_{Ed} = g_d\,r_{g,x}\,r_{g,y} + q_d\,r_{q,x}\,r_{q,y}"],
     "einsetzen": [T_V],
     "notiz": "Vorlage (ÖNORM, q = 3,0): A 159, B 340, C 308, D 658 kN – die Werte hier liegen wegen q_k = 3,2 kN/m² etwas darüber.",
     "pruefen": [{"id": "VD", "label": "V_{Ed,D}", "einheit": "kN"}, {"id": "VA", "label": "V_{Ed,A}", "einheit": "kN"}],
     "werte": W_V},
    {"abschnitt": A5, "seite": 14, "titel": "Mindestmoment an der Innenstütze D", "skript": f"{SF}, Mindestmomente",
     "frage": "Bestimme das Mindestmoment oben an D und vergleiche es mit den Gurtstreifenmomenten.",
     "formel": [r"m_{Ed,min} = \eta \cdot V_{Ed}, \qquad \eta = 0{,}125 \ \text{(Innenstütze, oben, Breite } 0{,}3\,l)"],
     "einsetzen": [r"m_{Ed,min} = 0{,}125 \cdot #VD:1# = #mmD:1#" + KNM,
                   r"x: |m_{G,2}| = #sxG2a:1#, \qquad y: |m_{G,b}| = #syGba:1#" + KNM,
                   {"wenn": "Math.min(sxG2a, syGba) >= mmD", "t": r"\Rightarrow\ \text{Mindestmoment nicht maßgebend}"},
                   {"wenn": "Math.min(sxG2a, syGba) < mmD", "t": r"\Rightarrow\ \text{Mindestmoment maßgebend – Bewehrung dafür erhöhen}"}],
     "notiz": "Die Vorlage prüft stattdessen die Mindestbiegebewehrung nach ÖNORM B 1992-1-1, 9.4 (e/b_eff). In Deutschland gelten die Mindestmomente nach NA.6.4.5.",
     "pruefen": [{"id": "mmD", "label": "m_{Ed,min}", "einheit": "kNm/m"}],
     "werte": [{"id": "mmD", "expr": "0.125*VD", "d": 1}, {"id": "sxG2a", "expr": "Math.abs(sxG2)", "d": 1}, {"id": "syGba", "expr": "Math.abs(syGb)", "d": 1}]},

    {"abschnitt": A6, "seite": 17, "titel": "Kritischer Rundschnitt und Einwirkung an D", "skript": f"{SD} Teil 1–2",
     "frage": "Bestimme $d$, $u_1$ (Abstand $2d$) und $v_{Ed}$ an der Innenstütze D ($#c:2# \\times #c:2#\\,\\mathrm{m}$, $\\beta = 1{,}10$).",
     "formel": [r"d = \dfrac{d_x + d_y}{2}, \qquad u_1 = 4c + 2\pi \cdot 2d, \qquad v_{Ed} = \dfrac{\beta\,V_{Ed}}{u_1\,d}"],
     "einsetzen": [r"d = \dfrac{#dxcm:1# + #dycm:1#}{2} = #dcm:2#\,\mathrm{cm}, \qquad u_1 = 4 \cdot #c:2# + 4\pi \cdot #d:4# = #u1:3#\,\mathrm{m}",
                   r"v_{Ed} = \dfrac{1{,}10 \cdot #VDMN:4#}{#u1:3# \cdot #d:4#} = #vEd:3#" + MN2],
     "notiz": "Nach ÖNORM gilt für Innenstützen β = 1,15, nach DIN EN 1992-1-1/NA (Bild NA.6.21.1) β = 1,10.",
     "pruefen": [{"id": "u1", "label": "u_1", "einheit": "m"}, {"id": "vEd", "label": "v_{Ed}", "einheit": "MN/m²"}],
     "werte": [{"id": "dcm", "expr": "(dxcm + dycm)/2", "d": 2}, {"id": "d", "expr": "dcm/100", "d": 4}, {"id": "dmm", "expr": "dcm*10", "d": 0},
               {"id": "VDMN", "expr": "VD/1000", "d": 4}, {"id": "u0", "expr": "4*c", "d": 2}, {"id": "u1", "expr": "4*c + 4*Math.PI*d", "d": 3},
               {"id": "beta", "expr": "1.1", "d": 2}, {"id": "vEd", "expr": "beta*VDMN/(u1*d)", "d": 3}]},
    {"abschnitt": A6, "seite": 18, "titel": "Durchstanzwiderstand an D", "skript": f"{SD} Teil 3 und 5",
     "frage": "Berechne $k$, $\\rho_l$ (gewählte obere Bewehrung über D), $v_{Rd,c}$ und $v_{Rd,max} = 1{,}4\\,v_{Rd,c}$.",
     "text": "Aus der Biegung reichen über D $a_{s,x} = #bxG2a:1#$ und $a_{s,y} = #byGba:1#\\,\\mathrm{cm^2/m}$; damit wäre $v_{Rd,max}$ zu klein. Deshalb wird über D mehr Bewehrung gewählt (Eingabe).",
     "formel": [r"k = 1 + \sqrt{200/d} \le 2, \quad \rho_l = \sqrt{\rho_{lx}\,\rho_{ly}} \le \min(0{,}02;\ 0{,}5\,f_{cd}/f_{yd})",
                r"v_{Rd,c} = 0{,}12\,k\,(100\,\rho_l\,f_{ck})^{1/3} \ge v_{min} = 0{,}035\,k^{3/2} f_{ck}^{1/2}, \qquad v_{Rd,max} = 1{,}4\,v_{Rd,c}"],
     "einsetzen": [r"k = 1 + \sqrt{\dfrac{200}{#dmm:0#}} = #k:3#, \quad \rho_{lx} = \dfrac{#asxD:1#}{100 \cdot #dxcm:1#} = #rx:4#, \quad \rho_{ly} = \dfrac{#asyD:1#}{100 \cdot #dycm:1#} = #ry:4#, \quad \rho_l = #rho:4#",
                   r"v_{min} = 0{,}035 \cdot #k:3#^{3/2} \cdot #fck:0#^{1/2} = #vmin:3#, \qquad v_{Rd,c} = 0{,}12 \cdot #k:3# \cdot (100 \cdot #rho:4# \cdot #fck:0#)^{1/3} = #vRc:3#" + MN2,
                   r"v_{Rd,max} = 1{,}4 \cdot #vRc:3# = #vmax:3#" + MN2,
                   {"wenn": "vEd <= vRc", "t": r"v_{Ed} = #vEd:3# \le v_{Rd,c} \;\Rightarrow\; \text{keine Durchstanzbewehrung nötig}"},
                   {"wenn": "vEd > vRc && vEd <= vmax", "t": r"v_{Rd,c} < v_{Ed} = #vEd:3# \le v_{Rd,max} \;\Rightarrow\; \text{Durchstanzbügel nötig und möglich}"},
                   {"wenn": "vEd > vmax", "t": r"v_{Ed} = #vEd:3# > v_{Rd,max} \;\Rightarrow\; \text{mehr Bewehrung über D, dickere Platte oder größere Stütze}"}],
     "notiz": "Nach ÖNORM darf mit Bügeln bis 1,65 v_Rd,c gegangen werden, nach DIN EN 1992-1-1/NA nur bis 1,4 v_Rd,c. Mit nur der Biegebewehrung über D wäre v_Rd,max hier zu klein; gewählt Ø16/10 in beiden Richtungen.",
     "pruefen": [{"id": "vRc", "label": "v_{Rd,c}", "einheit": "MN/m²"}, {"id": "vmax", "label": "v_{Rd,max}", "einheit": "MN/m²"}],
     "werte": [{"id": "k", "expr": "Math.min(2, 1 + Math.sqrt(200/dmm))", "d": 3}, {"id": "rx", "expr": "asxD/(100*dxcm)", "d": 4},
               {"id": "ry", "expr": "asyD/(100*dycm)", "d": 4}, {"id": "rho", "expr": "Math.min(Math.sqrt(rx*ry), 0.02, 0.5*fcd/435)", "d": 4},
               {"id": "vmin", "expr": "0.035*Math.pow(k, 1.5)*Math.sqrt(fck)", "d": 3},
               {"id": "vRc", "expr": "Math.max(0.12*k*Math.cbrt(100*rho*fck), vmin)", "d": 3}, {"id": "vmax", "expr": "1.4*vRc", "d": 3}]},
    {"abschnitt": A6, "seite": 21, "titel": "Durchstanzbügel an D", "skript": f"{SD} Teil 5",
     "frage": "Bestimme $A_{sw}$ je Reihe ($s_r = 0{,}75d$), $u_{out}$ mit $0{,}15/0{,}18 \\cdot v_{Rd,c}$, $r_{out}$ und die Zahl der Reihen.",
     "formel": [r"A_{sw} = \dfrac{(v_{Ed} - 0{,}75\,v_{Rd,c})\,u_1\,d}{1{,}5\,\frac{d}{s_r}\,f_{ywd,ef}}, \quad f_{ywd,ef} = 250 + 0{,}25\,d",
                r"u_{out} = \dfrac{\beta\,V_{Ed}}{\frac{0{,}15}{0{,}18}\,v_{Rd,c}\,d}, \quad r_{out} = \dfrac{u_{out} - 4c}{2\pi}, \quad n \ge \dfrac{r_{out} - 2d}{0{,}75\,d} + 1"],
     "einsetzen": [r"f_{ywd,ef} = 250 + 0{,}25 \cdot #dmm:0# = #fy:1#\,\mathrm{N/mm^2}, \qquad A_{sw} = \dfrac{(#vEd:3# - 0{,}75 \cdot #vRc:3#) \cdot #u1:3# \cdot #d:4#}{1{,}5 \cdot \frac{1}{0{,}75} \cdot #fy:1#} = #Asw:2#\,\mathrm{cm^2}",
                   r"u_{out} = \dfrac{1{,}10 \cdot #VDMN:4#}{0{,}833 \cdot #vRc:3# \cdot #d:4#} = #uout:2#\,\mathrm{m}, \qquad r_{out} = \dfrac{#uout:2# - #u0:2#}{2\pi} = #rout:3#\,\mathrm{m}",
                   r"n \ge \dfrac{#rout:3# - 2 \cdot #d:4#}{0{,}75 \cdot #d:4#} + 1 = #n0:2# \;\Rightarrow\; n = #n:0#",
                   r"A_{sw,1} = 2{,}5 \cdot #Asw:2# = #A1:2#, \quad A_{sw,2} = 1{,}4 \cdot #Asw:2# = #A2:2#, \quad A_{sw,i \ge 3} = #Asw:2#\,\mathrm{cm^2}"],
     "notiz": "Die Vorlage (ÖNORM) rechnet u_out ohne die Abminderung 0,15/0,18 und kommt auf 6,29 m und 4 Bewehrungslagen mit je 8 Schenkeln Ø12.",
     "pruefen": [{"id": "Asw", "label": "A_{sw}", "einheit": "cm²"}, {"id": "n", "label": "n", "einheit": "Reihen"}],
     "werte": [{"id": "fy", "expr": "Math.min(435, 250 + 0.25*dmm)", "d": 1},
               {"id": "Asw", "expr": "Math.max(0, vEd - 0.75*vRc)*u1*d/(1.5/0.75*fy)*1e4", "d": 2},
               {"id": "uout", "expr": "beta*VDMN/(0.15/0.18*vRc*d)", "d": 2}, {"id": "rout", "expr": "Math.max(0, (uout - u0)/(2*Math.PI))", "d": 3},
               {"id": "n0", "expr": "(rout - 2*d)/(0.75*d) + 1", "d": 2}, {"id": "n", "expr": "vEd > vRc ? Math.min(8, Math.max(2, Math.ceil(n0 - 1e-9))) : 0", "d": 0},
               {"id": "A1", "expr": "2.5*Asw", "d": 2}, {"id": "A2", "expr": "1.4*Asw", "d": 2},
               {"id": "s0", "expr": "0.5*d", "d": 4}, {"id": "sr", "expr": "0.75*d", "d": 4}]},
    {"abschnitt": A6, "seite": 20, "titel": "Rand- und Eckstützen A, B und C", "skript": f"{SD} Teil 2–3",
     "frage": "Prüfe die Rand- und Eckstützen mit konstantem β nach NA und der oberen Grundbewehrung $a_s = #asR:1#\\,\\mathrm{cm^2/m}$.",
     "text": "Wegen des Kragrands liegt $u_1$ vollständig in der Platte: Überstand ab Stützenrand $#lu:2# - #c:2#/2 = #ueb:2#\\,\\mathrm{m} \\ge 2d = #d2:3#\\,\\mathrm{m}$. β bleibt trotzdem der der Rand- bzw. Eckstütze (Lastexzentrizität).",
     "formel": [r"v_{Ed} = \dfrac{\beta\,V_{Ed}}{u_1\,d}, \qquad \beta_{Rand} = 1{,}40,\ \beta_{Ecke} = 1{,}50"],
     "einsetzen": [r"\rho_l = \sqrt{\dfrac{#asR:1#}{100 \cdot #dxcm:1#} \cdot \dfrac{#asR:1#}{100 \cdot #dycm:1#}} = #rhoR:4#, \qquad v_{Rd,c} = #vRcR:3#" + MN2,
                   T_RAND,
                   {"wenn": "Math.max(vEA, vEB, vEC) <= vRcR", "t": r"\Rightarrow\ \text{A, B und C ohne Durchstanzbewehrung}"},
                   {"wenn": "Math.max(vEA, vEB, vEC) > vRcR", "t": r"\Rightarrow\ \text{Stützen mit } v_{Ed} > v_{Rd,c} \text{ brauchen Bügel oder mehr obere Bewehrung}"}],
     "notiz": "Nach ÖNORM nimmt die Vorlage für Rand- und Eckstützen dieselben β (1,40 / 1,50). Die Grundbewehrung Ø12/10 = 11,31 cm²/m über den Randstützen ist vorgegeben (Eingabe).",
     "pruefen": [{"id": "vEB", "label": "v_{Ed,B}", "einheit": "MN/m²"}, {"id": "vRcR", "label": "v_{Rd,c}", "einheit": "MN/m²"}],
     "werte": [{"id": "ueb", "expr": "lu - c/2", "d": 2}, {"id": "d2", "expr": "2*d", "d": 3},
               {"id": "rhoR", "expr": "Math.min(Math.sqrt(asR/(100*dxcm)*asR/(100*dycm)), 0.02)", "d": 4},
               {"id": "vRcR", "expr": "Math.max(0.12*k*Math.cbrt(100*rhoR*fck), vmin)", "d": 3}] + W_RAND},
]

FD3 = {
    "id": "flachdecke3", "titel": "Übung: Flachdecke mit Kragrand", "system": "flachdecke3",
    "untertitel": "2 × 2 Felder mit 1 m Überstand und Linienlager – Gurtstreifen, Bemessung, Stützenkräfte und Durchstanzen nach DIN EN 1992-1-1",
    "quelle": "Übung Flachdecke 2", "auflage": "nach DIN EN 1992-1-1 mit NA neu gerechnet", "abschnitt": "Übung 2", "kap": "Ü2",
    "wortlaut": WORTLAUT,
    "abb2": "Bemessungsmomente im inneren Gurtstreifen",
    "aufgabe": ("Flachdecke eines Bürogebäudes, $h = 25\\,\\mathrm{cm}$, C25/30, XC1, B500. Stützenachsen 1–2–3 in $x$ mit $l_x = 6{,}0\\,\\mathrm{m}$, "
                "Achsen a–b–c in $y$ mit $l_y = 5{,}0\\,\\mathrm{m}$; Achse 3 ist ein Linienlager, an den anderen Rändern kragt die Platte $1{,}0\\,\\mathrm{m}$ über die Stützenachsen aus. "
                "Stützen A–F 30/30 cm. Lasten: Eigengewicht, Fußbodenaufbau und Putz $1{,}3\\,\\mathrm{kN/m^2}$, Büro-Nutzlast. "
                "Gesucht sind die Biegebewehrung (Gurtstreifenverfahren) und der Durchstanznachweis – nach deutscher Norm und dem Vorgehen im Skript."),
    "fest": [["Beton", "C25/30, XC1"], ["Stahl", "B500"], ["Stützen", "30/30 cm"], ["Lager", "Achse 3 Linienlager"]],
    "eingaben": [
        {"id": "beton", "label": "Betonfestigkeitsklasse", "typ": "auswahl", "wert": "C25/30", "werte": ["C20/25", "C25/30", "C30/37", "C35/45"]},
        {"id": "xk", "label": "Expositionsklasse", "typ": "auswahl", "wert": "XC1", "werte": ["XC1", "XC2", "XC3"]},
        {"id": "h", "label": "Deckendicke $h$", "einheit": "m", "wert": 0.25, "step": 0.01, "d": 2},
        {"id": "lx", "label": "Stützweite $l_x$", "einheit": "m", "wert": 6.0, "step": 0.05, "d": 2},
        {"id": "ly", "label": "Stützweite $l_y$", "einheit": "m", "wert": 5.0, "step": 0.05, "d": 2},
        {"id": "lu", "label": "Überstand $l_{\\ddot{u}}$", "einheit": "m", "wert": 1.0, "step": 0.05, "d": 2},
        {"id": "gk2", "label": "Fußbodenaufbau, Putz $g_{k,2}$", "einheit": "kN/m²", "wert": 1.3, "step": 0.05, "d": 2},
        {"id": "qk1", "label": "Nutzlast Büro $q_{k,1}$", "einheit": "kN/m²", "wert": 2.0, "step": 0.05, "d": 2},
        {"id": "qk2", "label": "Trennwandzuschlag", "einheit": "kN/m²", "wert": 1.2, "step": 0.05, "d": 2},
        {"id": "c", "label": "Stützenbreite $c$", "einheit": "m", "wert": 0.30, "step": 0.01, "d": 2},
        {"id": "asxD", "label": "Obere Bewehrung über D $a_{s,x}$", "einheit": "cm²/m", "wert": 20.1, "step": 0.1, "d": 1},
        {"id": "asyD", "label": "Obere Bewehrung über D $a_{s,y}$", "einheit": "cm²/m", "wert": 20.1, "step": 0.1, "d": 1},
        {"id": "asR", "label": "Obere Bewehrung Rand-/Eckstützen", "einheit": "cm²/m", "wert": 11.31, "step": 0.01, "d": 2},
    ],
    "konstanten": {},
    "ergebnisse": [
        {"titel": "Stütze 2, innerer Gurt", "wert": "sxG2", "d": 1, "einheit": "kNm/m", "sub": "$a_s = #bxG2a:1#\\,\\mathrm{cm^2/m}$"},
        {"titel": "Feld 2–3, Gurtstreifen", "wert": "sxGII", "d": 1, "einheit": "kNm/m", "sub": "$a_s = #bxGIIa:1#\\,\\mathrm{cm^2/m}$"},
        {"titel": "Stützenkraft D", "wert": "VD", "d": 0, "einheit": "kN", "sub": "A $#VA:0#$ · B $#VB:0#$ · C $#VC:0#$ kN"},
        {"titel": "Durchstanzen D", "wert": "vEd", "d": 3, "einheit": "MN/m²", "sub": "$v_{Rd,max} = #vmax:3#$, $#n:0#$ Bügelreihen"},
    ],
    "schritte": SCHRITTE,
    "einheiten": {},
}


def main():
    p = CONTENT / "02_flachdecken.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    bb = d["buchbeispiele"]
    bb["beispiele"] = [b for b in bb["beispiele"] if b["id"] != FD3["id"]] + [FD3]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{FD3['titel']}: {len(SCHRITTE)} Schritte")


if __name__ == "__main__":
    main()

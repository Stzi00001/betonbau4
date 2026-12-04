"""Fehlerdetektiv: typische Klausurfehler in den Rechenbeispielen (Flachdecken und Durchstanzen).

Je Fehler: Schritt (Index), geänderte Rechenausdrücke {id: expr}, Textersetzungen in den Einsetzzeilen [[alt, neu]],
Kurztitel und Erklärung. Die App rechnet das Beispiel mit Zufallswerten einmal richtig und einmal mit dem Fehler
(Folgefehler laufen mit) und lässt den ersten falschen Schritt suchen.
"""
import json
from pathlib import Path

CONTENT = Path(__file__).resolve().parent.parent / "content"


def F(schritt, werte, ersetze, titel, erkl):
    return {"schritt": schritt, "werte": werte, "ersetze": ersetze, "titel": titel, "erkl": erkl}


FEHLER = {
    "02_flachdecken.json": {
        "flachdecke": [
            F(0, {"qd": "1.35*qk"}, [[r"q_d = 1{,}5 \cdot #qk:2#", r"q_d = 1{,}35 \cdot #qk:2#"]],
              "Teilsicherheitsbeiwert der Nutzlast vertauscht", "Veränderliche Lasten werden mit γ_Q = 1,5 multipliziert, nur ständige mit γ_G = 1,35."),
            F(3, {"fcd": "Math.round(fck/1.5*10)/10"}, [[r"f_{cd} = 0{,}85 \cdot \dfrac", r"f_{cd} = \dfrac"]],
              "α_cc = 0,85 vergessen", "Nach NA gilt f_cd = α_cc · f_ck / γ_c mit α_cc = 0,85."),
            F(4, {"M1a": "(0.101*gd + 0.08*qd)*lx*ly*ly"},
              [[r"(0{,}08 \cdot #gd:1# + 0{,}101 \cdot #qd:2#)", r"(0{,}101 \cdot #gd:1# + 0{,}08 \cdot #qd:2#)"]],
              "Tafelbeiwerte für g und q vertauscht", "Im Endfeld des Dreifeldträgers gilt 0,080 für Volllast g und 0,101 für die ungünstige Stellung von q."),
            F(7, {"MR1": "c1/(1 + c1)*M01"},
              [[r"\dfrac{2 \cdot #c1:3#}{1 + 2 \cdot #c1:3#}", r"\dfrac{#c1:3#}{1 + #c1:3#}"]],
              "Nur eine Stütze für die Randeinspannung angesetzt", "Die Decke ist in die Stütze darunter und darüber eingespannt: c_o + c_u = 2c."),
            F(8, {"amFG1mu": "amFG1mn/(fcd*1.0*dy*dy)"}, [[r"(#dx:3#\,\mathrm{m})^2} = #amFG1mu:3#", r"(#dy:3#\,\mathrm{m})^2} = #amFG1mu:3#"]],
              "Nutzhöhe der falschen Bewehrungslage", "In y-Richtung (Spannrichtung l_y) liegt hier die äußere Lage: d_x ist anzusetzen, nicht d_y."),
            F(10, {"mSG1": "1.4*MBa/lx"}, [[r"m_{Bxx,SG} = 2{,}1 \cdot", r"m_{Bxx,SG} = 1{,}4 \cdot"]],
              "Verteilungsfaktor des äußeren Gurtstreifens benutzt", "Über der Stütze bekommt der innere Gurtstreifen 2,1 · M/l, der äußere 1,4 · M/l."),
        ],
        "flachdecke2": [
            F(2, {"M0g": "-gk*ly*lx*lx/12", "M0q": "-qk*ly*lx*lx/12"}, [[r"M^{(0)}_g = -#psiA:3# \cdot #gk:2#", r"M^{(0)}_g = -#gk:2#"]],
              "Abminderung ψ vergessen", "Das Volleinspannmoment am Rand wird mit ψ = 0,5 + 3 d_s/l_2 abgemindert."),
            F(3, {"MAg": "M0g*cA/(1 + cA)", "MAq": "M0q*cA/(1 + cA)"},
              [[r"\dfrac{2 \cdot #cA:2#}{1 + 2 \cdot #cA:2#}", r"\dfrac{#cA:2#}{1 + #cA:2#}"]],
              "Nur eine Stütze für die Randeinspannung angesetzt", "Stütze oben und unten wirken: c_o + c_u = 2c."),
            F(12, {"V3B": "1.35*(Vg3 + Vq3)"}, [],
              "Nutzlastanteil mit 1,35 statt 1,5", "V_Ed = 1,35 V_g + 1,5 V_q – nachrechnen mit den angegebenen V_g und V_q."),
            F(13, {"mm3": "0.25*V3B"}, [[r"m_{Ed} = -0{,}125 \cdot #V3B:0#", r"m_{Ed} = -0{,}25 \cdot #V3B:0#"]],
              "η der Randstütze statt der Innenstütze", "Für das obere Mindestmoment an einer Innenstütze gilt η = 0,125 (Randstütze 0,25, Ecke 0,5)."),
            F(13, {"mmxu": "mm3/1000/(dx*dx*fck)"}, [[r"#dx:3#^2 \cdot #fcd:1#} = #mmxu:3#", r"#dx:3#^2 \cdot #fck:0#} = #mmxu:3#"]],
              "μ mit f_ck statt f_cd", "Das bezogene Moment wird immer mit dem Bemessungswert f_cd gebildet."),
            F(14, {"u1": "2*(a + b) + 2*Math.PI*d"}, [[r"4\pi \cdot #d:3# = #u1:3#", r"2\pi \cdot #d:3# = #u1:3#"]],
              "Rundschnitt im Abstand d statt 2d", "Nach Eurocode liegt der kritische Rundschnitt u₁ im Abstand 2d vom Stützenrand: 2π · 2d."),
            F(14, {"vEd": "V3MN/(u1*d)"}, [[r"\dfrac{1{,}10 \cdot #V3MN:3#}", r"\dfrac{#V3MN:3#}"]],
              "Lasterhöhungsfaktor β vergessen", "Die ungleichmäßige Schubverteilung wird über β = 1,10 (Innenstütze) berücksichtigt."),
            F(15, {"vRc": "Math.max(0.18*k*Math.cbrt(100*rho*fck), vmin)"}, [[r"v_{Rd,c} = #CRd:2# \cdot", r"v_{Rd,c} = 0{,}18 \cdot"]],
              "C_Rd,c ohne γ_c", "C_Rd,c = 0,18/γ_c = 0,12 – das 0,18 allein ist ohne Teilsicherheitsbeiwert."),
            F(17, {"uout": "beta*V3MN/(vRc*d)"}, [[r"{0{,}833 \cdot #vRc:3# \cdot #d:3#}", r"{#vRc:3# \cdot #d:3#}"]],
              "u_out ohne Abminderung 0,15/0,18", "Im äußeren Rundschnitt gilt nach NA C_Rd,c = 0,15/γ_c, also 0,15/0,18 · v_Rd,c."),
        ],
    },
    "03_durchstanzen.json": {
        "uebung5": [
            F(1, {"VEd": "1.143*qEd*l*l"}, [[r"1{,}143 \cdot 1{,}143 \cdot #qEd:3#", r"1{,}143 \cdot #qEd:3#"]],
              "Durchlauffaktor nur in einer Richtung", "B/2 ist in beiden Richtungen erste Innenstütze: Faktor 1,143 in x und in y."),
            F(2, {"u1": "4*c + 2*Math.PI*d"}, [[r"4\pi \cdot #d:3# = #u1:2#", r"2\pi \cdot #d:3# = #u1:2#"]],
              "Rundschnitt im Abstand d statt 2d", "u₁ liegt im Abstand 2d: u₁ = 4c + 2π · 2d."),
            F(2, {"vEd": "VEdMN/(u1*d)"}, [[r"\dfrac{1{,}1 \cdot #VEdMN:4#}", r"\dfrac{#VEdMN:4#}"]],
              "Lasterhöhungsfaktor β vergessen", "Für die Innenstütze gilt β = 1,10."),
            F(3, {"k": "k0"}, [],
              "k nicht auf 2,0 begrenzt", "Der Maßstabsfaktor k = 1 + √(200/d) ist auf 2,0 begrenzt."),
            F(7, {"fy": "435"}, [[r"250 + 0{,}25 \cdot #dmm:0# = #fy:1#", r"f_{yd} = #fy:1#"]],
              "f_ywd,ef nicht abgemindert", "Bei Bügeln gilt f_ywd,ef = 250 + 0,25 d (d in mm) ≤ f_ywd."),
            F(7, {"Asw": "Math.max(0, vEd - vRc)*u1*d/(1.5/0.75*fy)*1e4"}, [[r"(#vEd:3# - 0{,}75 \cdot #vRc:3#)", r"(#vEd:3# - #vRc:3#)"]],
              "Betontraganteil voll statt 0,75 · v_Rd,c", "Mit Durchstanzbewehrung trägt der Beton nur noch 0,75 v_Rd,c."),
            F(8, {"A1": "Asw"}, [[r"A_{sw,1} = 2{,}5 \cdot #Asw:2#", r"A_{sw,1} = #Asw:2#"]],
              "Erhöhungsfaktor der 1. Reihe vergessen", "Nach NA bekommt die erste Reihe 2,5 · A_sw, die zweite 1,4 · A_sw."),
        ],
        "tiefgarage": [
            F(0, {"VEd": "(gk + qk)*lx*ly"}, [[r"(1{,}35 \cdot #gk:1# + 1{,}5 \cdot #qk:2#)", r"(#gk:1# + #qk:2#)"]],
              "Charakteristische statt Bemessungslasten", "V_Ed braucht die Teilsicherheitsbeiwerte 1,35 und 1,5."),
            F(2, {"dcm": "dxcm"}, [[r"d = #dcm:1#\,\mathrm{cm}", r"d = d_x = #dcm:1#\,\mathrm{cm}"]],
              "Nutzhöhe d_x statt Mittelwert", "Beim Durchstanzen gilt die mittlere Nutzhöhe d = (d_x + d_y)/2."),
            F(2, {"u1cm": "4*ccm + 2*Math.PI*dcm"}, [[r"4\pi \cdot #dcm:1#", r"2\pi \cdot #dcm:1#"]],
              "Rundschnitt im Abstand d statt 2d", "u₁ = 4c + 2π · 2d."),
            F(3, {"rx": "asx/(100*hcm)"}, [[r"\dfrac{#asx:1#}{100 \cdot #dxcm:1#}", r"\dfrac{#asx:1#}{100 \cdot #hcm:1#}"]],
              "Bewehrungsgrad auf h statt d bezogen", "ρ_lx = a_sx / (100 · d_x)."),
            F(4, {"vRc0": "0.18*k*Math.cbrt(100*rho*fck)"}, [[r"#CRd:3# \cdot #k:3#", r"0{,}18 \cdot #k:3#"]],
              "C_Rd,c ohne γ_c", "C_Rd,c = 0,18/γ_c = 0,12."),
            F(7, {"uout": "beta*VEdMN/(vRc*d)"}, [[r"{0{,}833 \cdot #vRc:3# \cdot #d:3#}", r"{#vRc:3# \cdot #d:3#}"]],
              "u_out ohne Abminderung 0,15/0,18", "Im äußeren Rundschnitt gilt C_Rd,c = 0,15/γ_c."),
            F(7, {"rout": "uout/(2*Math.PI)"}, [[r"\dfrac{#uout:2# - 4 \cdot #c:2#}{2\pi}", r"\dfrac{#uout:2#}{2\pi}"]],
              "Stützenumfang bei r_out nicht abgezogen", "u_out = 4c + 2π r_out, also r_out = (u_out − 4c)/(2π)."),
        ],
        "eckstuetze": [
            F(1, {"u1cm": "(2*dcm + Dcm/2)*Math.PI + 2*(Dcm/2 + Acm)"}, [[r"\right)\dfrac{\pi}{2} + 2", r"\right)\pi + 2"]],
              "Halbkreis statt Viertelkreis", "An der Eckstütze läuft der Rundschnitt nur über einen Viertelkreis (π/2) um die Stütze."),
            F(2, {"vEd": "1.1*VEdMN/(u1*d)"}, [[r"\dfrac{1{,}5 \cdot #VEdMN:3#", r"\dfrac{1{,}1 \cdot #VEdMN:3#"]],
              "β der Innenstütze statt der Eckstütze", "Konstanter Lasterhöhungsfaktor: Innen 1,10, Rand 1,40, Ecke 1,50."),
            F(6, {"uout": "VEdMN/(d*vmin)"}, [[r"\dfrac{1{,}5 \cdot #VEdMN:3#}{#d:3# \cdot #vmin:3#}", r"\dfrac{#VEdMN:3#}{#d:3# \cdot #vmin:3#}"]],
              "β im äußeren Rundschnitt vergessen", "Auch u_out wird mit β · V_Ed bestimmt."),
            F(8, {"fy": "435"}, [[r"250 + 0{,}25 \cdot #dmm:0# = #fy:1#", r"f_{yd} = #fy:1#"]],
              "f_ywd,ef nicht abgemindert", "Bei Bügeln gilt f_ywd,ef = 250 + 0,25 d (d in mm) ≤ f_ywd."),
        ],
    },
}


def zeilen(st):
    return [z for z in (st.get("formel", []) + st.get("einsetzen", [])) if isinstance(z, str)]


def main():
    for datei, beispiele in FEHLER.items():
        p = CONTENT / datei
        d = json.loads(p.read_text(encoding="utf-8"))
        for B in d["buchbeispiele"]["beispiele"]:
            liste = beispiele.get(B["id"])
            if not liste:
                B.pop("fehler", None)
                continue
            for f in liste:
                st = B["schritte"][f["schritt"]]
                ids = {w["id"] for w in st.get("werte", [])}
                for i in f["werte"]:
                    assert i in ids, (B["id"], f["titel"], i)
                for alt, _ in f["ersetze"]:
                    assert any(alt in z for z in st.get("einsetzen", []) if isinstance(z, str)), (B["id"], f["titel"], alt)
            B["fehler"] = liste
            print(f"{B['id']}: {len(liste)} Fehler")
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()

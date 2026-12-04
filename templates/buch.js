/* ---------- Buchbeispiele: Rechenwege aus dem Lehrbuch mit veränderbaren Ausgangswerten (±10 %) ---------- */
const BUCHFN = {
  /* Bemessungstafel Rechteck ohne Druckbewehrung: Parabel-Rechteck-Diagramm, B500 mit ansteigendem Ast
     (f_td = 1,05·f_yd bei ε_ud = 25 ‰). Liefert ω, σ_sd [N/mm²] und ξ für ein bezogenes Moment μ. */
  omegaTafel(mu){
    const eyd = 2.175, eud = 25, fyd = 435, ftd = 1.05 * 435;
    const sig = es => es <= eyd ? 200 * es : fyd + (es - eyd) / (eud - eyd) * (ftd - fyd);
    const block = ec => ec <= 2 ? {aR: ec / 12 * (6 - ec), ka: (8 - ec) / (4 * (6 - ec))}
                               : {aR: (3 * ec - 2) / (3 * ec), ka: (ec * (3 * ec - 4) + 2) / (2 * ec * (3 * ec - 2))};
    const zustand = xi => { let ec = 3.5, es = 3.5 * (1 - xi) / xi; if (es > eud){ es = eud; ec = eud * xi / (1 - xi); } return {ec, es, ...block(ec)}; };
    const muVon = xi => { const z = zustand(xi); return z.aR * xi * (1 - z.ka * xi); };
    let lo = 1e-4, hi = 0.6169;                        /* ξ bis ε_s = ε_yd */
    if (mu > muVon(hi)) return {w: NaN, s: NaN, xi: NaN, z: NaN};
    for (let i = 0; i < 80; i++){ const m = (lo + hi) / 2; if (muVon(m) < mu) lo = m; else hi = m; }
    const xi = (lo + hi) / 2, z = zustand(xi);
    return {w: z.aR * xi, s: sig(z.es), xi, z: 1 - z.ka * xi};
  },
    /* mb-Bemessungstafel 3.1 (mbAEC, Bemessungs- und Konstruktionshilfen nach EC2): Rechteck ohne Druckbewehrung, ≤ C50/60, B500
     Spalten: μEds, ω, ξ, ζ, εc2 [‰], εs1 [‰], σsd horizontal, σsd ansteigend [N/mm²] */
  MB_TAFEL: [[0.01,0.0101,0.03,0.99,-0.77,25.0,435.0,457.0],[0.02,0.0203,0.044,0.985,-1.15,25.0,435.0,457.0],[0.03,0.0306,0.055,0.98,-1.46,25.0,435.0,457.0],[0.04,0.041,0.066,0.976,-1.76,25.0,435.0,457.0],[0.05,0.0515,0.076,0.971,-2.06,25.0,435.0,457.0],[0.06,0.0621,0.086,0.967,-2.37,25.0,435.0,457.0],[0.07,0.0728,0.097,0.962,-2.68,25.0,435.0,457.0],[0.08,0.0836,0.107,0.956,-3.01,25.0,435.0,457.0],[0.09,0.0946,0.118,0.951,-3.35,25.0,435.0,457.0],[0.1,0.1057,0.131,0.946,-3.5,23.29,435.0,455.0],[0.11,0.117,0.145,0.94,-3.5,20.71,435.0,452.0],[0.12,0.1285,0.159,0.934,-3.5,18.55,435.0,450.0],[0.13,0.1401,0.173,0.928,-3.5,16.73,435.0,449.0],[0.14,0.1518,0.188,0.922,-3.5,15.16,435.0,447.0],[0.15,0.1638,0.202,0.916,-3.5,13.8,435.0,446.0],[0.16,0.1759,0.217,0.91,-3.5,12.61,435.0,445.0],[0.17,0.1882,0.232,0.903,-3.5,11.56,435.0,444.0],[0.18,0.2007,0.248,0.897,-3.5,10.62,435.0,443.0],[0.19,0.2134,0.264,0.89,-3.5,9.78,435.0,442.0],[0.2,0.2263,0.28,0.884,-3.5,9.02,435.0,441.0],[0.21,0.2395,0.296,0.877,-3.5,8.33,435.0,441.0],[0.22,0.2528,0.312,0.87,-3.5,7.71,435.0,440.0],[0.23,0.2665,0.329,0.863,-3.5,7.13,435.0,440.0],[0.24,0.2804,0.346,0.856,-3.5,6.6,435.0,439.0],[0.25,0.2946,0.364,0.849,-3.5,6.12,435.0,439.0],[0.26,0.3091,0.382,0.841,-3.5,5.67,435.0,438.0],[0.27,0.3239,0.4,0.834,-3.5,5.25,435.0,438.0],[0.28,0.3391,0.419,0.826,-3.5,4.86,435.0,437.0],[0.29,0.3546,0.438,0.818,-3.5,4.49,435.0,437.0],[0.3,0.3706,0.458,0.81,-3.5,4.15,435.0,437.0],[0.31,0.3869,0.478,0.801,-3.5,3.82,435.0,436.0],[0.32,0.4038,0.499,0.793,-3.5,3.52,435.0,436.0],[0.33,0.4211,0.52,0.784,-3.5,3.23,435.0,436.0],[0.34,0.4391,0.542,0.774,-3.5,2.95,435.0,436.0],[0.35,0.4576,0.565,0.765,-3.5,2.69,435.0,435.0],[0.36,0.4768,0.589,0.755,-3.5,2.44,435.0,435.0],[0.37,0.4968,0.614,0.745,-3.5,2.2,435.0,435.0],[0.38,0.5177,0.64,0.734,-3.5,1.97,395.0,395.0],[0.39,0.5396,0.667,0.723,-3.5,1.75,350.0,350.0],[0.4,0.5627,0.695,0.711,-3.5,1.54,307.0,307.0]],
  tafelZeile(mu){
    if (mu < 0.005) return {mu: 0, w: 0, xi: 0, z: 1, ec: 0, es: 25, s: 435, s2: 457};
    const k = Math.min(Math.max(Math.round(mu * 100) - 1, 0), BUCHFN.MB_TAFEL.length - 1), r = BUCHFN.MB_TAFEL[k];
    return {mu: r[0], w: r[1], xi: r[2], z: r[3], ec: r[4], es: r[5], s: r[6], s2: r[7]};
  },
  tafel(mu){
    const mu_u = Math.min(Math.floor(mu * 100 + 1e-9) / 100, 0.36), mu_o = mu_u + 0.01, f = (mu - mu_u) / 0.01;
    const u = BUCHFN.tafelZeile(mu_u), o = BUCHFN.tafelZeile(mu_o), ip = k => u[k] + (o[k] - u[k]) * f;
    return {mu_u, mu_o, u, o, w: ip("w"), xi: ip("xi"), z: ip("z")};
  },
  /* Expositionsklasse → Mindestbetondeckung c_min,dur, Vorhaltemaß Δc_dev [mm] und Mindestbetonfestigkeitsklasse
     (DIN EN 1992-1-1/NA, Tab. 4.4DE und E.1DE – auf diesen Werten beruhen die Zahlen im Buch) */
  expo: x => ({XC1: {cdur: 10, dc: 10, minC: "C16/20"}, XC2: {cdur: 20, dc: 15, minC: "C16/20"}, XC3: {cdur: 20, dc: 15, minC: "C20/25"},
               XC4: {cdur: 25, dc: 15, minC: "C25/30"}, XD1: {cdur: 40, dc: 15, minC: "C30/37"}, XD2: {cdur: 40, dc: 15, minC: "C35/45"},
               XS1: {cdur: 40, dc: 15, minC: "C30/37"}})[x],
  fctmVon: fck => ({20: 2.2, 25: 2.6, 30: 2.9, 35: 3.2, 40: 3.5, 45: 3.8, 50: 4.1})[fck] ?? 0.3 * Math.pow(fck, 2 / 3),
  stabA: (n, phi) => n * Math.PI * phi * phi / 400,                       /* cm² */
  stabTxt: (n, phi) => `${n}\\varnothing ${phi}`,
  /* Lagermatten (R-Matten): kleinste, die reicht */
  mattenWahl(erf){
    const M = [["R188A", 1.88], ["R257A", 2.57], ["R335A", 3.35], ["R424A", 4.24], ["R524A", 5.24]];
    const m = M.find(x => x[1] >= erf - 1e-9) || M[M.length - 1];
    return {txt: `\\text{${m[0]}}`, a: m[1]};
  },
  /* untere Lage: kleinste Kombination aus 2–6 Ø28 und 0–2 Ø16…Ø28, die reicht */
  wahlUnten(req){
    const opt = [];
    for (const n28 of [2, 3, 4, 5, 6]) for (const [n2, p2] of [[0, 0], [2, 16], [2, 20], [2, 25]]) {
      const A = BUCHFN.stabA(n28, 28) + (n2 ? BUCHFN.stabA(n2, p2) : 0);
      opt.push({A, txt: BUCHFN.stabTxt(n28, 28) + (n2 ? " + " + BUCHFN.stabTxt(n2, p2) : "")});
    }
    opt.sort((a, b) => a.A - b.A);
    return opt.find(o => o.A >= req - 1e-9) || opt[opt.length - 1];
  },
  /* zweischnittige Bügel: kleinster Durchmesser mit Abstand ≥ 10 cm, Abstand im Raster abgerundet und ≤ sMax */
  buegelWahl(erf, phis, sMax, raster){
    for (const phi of phis){
      const s = Math.min(raster * Math.floor(2 * BUCHFN.stabA(1, phi) / erf * 100 / raster + 1e-9), sMax);
      if (s >= 10 || phi === phis[phis.length - 1]){
        const sf = Math.max(s, raster);
        return {phi, s: sf, a: 2 * BUCHFN.stabA(1, phi) / (sf / 100), txt: `\\varnothing ${phi}/${String(sf).replace(".", "{,}")}`, dcm: (phi / 10).toFixed(1).replace(".", "{,}")};
      }
    }
  },
  /* steilerer Druckstrebenwinkel in Stufen von 0,2 (wie im Buch), bis die lineare Interaktion erfüllt ist */
  /* Sektorenmethode: Flächen der 16 Sektoren (je Quadrant 4 × 22,5°) einer rechteckigen Lasteinzugsfläche um die Stütze;
     links/rechts xl, xr und oben/unten yo, yu (Abstände der Lastscheiden von der Stützenmitte). Reihenfolge je Quadrant ab der x-Achse. */
  sektoren(xl, xr, yo, yu){
    const bis = (ax, by, t) => { if (t >= Math.PI / 2 - 1e-12) return ax * by; const q = Math.tan(t); return ax * q <= by ? ax * ax * q / 2 : ax * by - by * by / (2 * q); };
    const out = [];
    for (const [ax, by] of [[xr, yo], [xl, yo], [xl, yu], [xr, yu]])
      for (let i = 0; i < 4; i++) out.push(bis(ax, by, (i + 1) * Math.PI / 8) - bis(ax, by, i * Math.PI / 8));
    return out;
  },
  /* Durchlaufträger mit gelenkigen Endauflagern (Dreimomentengleichung), Stützweiten L[]:
     g = Volllast 1, q = ungünstigste feldweise Laststellung 1. Liefert Stützmomente s (≤ 0), Feldmomente f (max) und Auflagerkräfte r (max), je Einheitslast. */
  dlt(L){
    const key = L.join("/"); BUCHFN._dlt ??= {}; if (BUCHFN._dlt[key]) return BUCHFN._dlt[key];
    const n = L.length;
    const stuetz = w => { const m = n - 1, A = [...Array(m)].map(() => Array(m).fill(0)), b = Array(m).fill(0);
      for (let i = 0; i < m; i++){ const a = L[i], c = L[i + 1]; A[i][i] = 2 * (a + c); if (i) A[i][i - 1] = a; if (i < m - 1) A[i][i + 1] = c; b[i] = -(w[i] * a ** 3 + w[i + 1] * c ** 3) / 4; }
      for (let i = 1; i < m; i++){ const f = A[i][i - 1] / A[i - 1][i - 1]; A[i][i] -= f * A[i - 1][i]; A[i][i - 1] = 0; b[i] -= f * b[i - 1]; }
      const M = Array(m).fill(0); for (let i = m - 1; i >= 0; i--) M[i] = (b[i] - (i < m - 1 ? A[i][i + 1] * M[i + 1] : 0)) / A[i][i];
      return [0, ...M, 0]; };
    const auswerten = w => { const M = stuetz(w), f = [], r = Array(n + 1).fill(0);
      L.forEach((l, i) => { const Va = w[i] * l / 2 + (M[i + 1] - M[i]) / l; r[i] += Va; r[i + 1] += w[i] * l - Va;
        f.push(w[i] > 0 ? M[i] + Va * Va / (2 * w[i]) : -Infinity); });
      return {M, f, r}; };
    const g = auswerten(Array(n).fill(1)), q = {s: Array(n + 1).fill(0), f: Array(n).fill(0), r: Array(n + 1).fill(0)};
    for (let k = 1; k < 1 << n; k++){ const w = L.map((_, i) => (k >> i) & 1), e = auswerten(w);
      e.M.forEach((v, i) => q.s[i] = Math.min(q.s[i], v)); e.f.forEach((v, i) => q.f[i] = Math.max(q.f[i], v)); e.r.forEach((v, i) => q.r[i] = Math.max(q.r[i], v)); }
    return BUCHFN._dlt[key] = {g: {s: g.M, f: g.f, r: g.r}, q};
  },
  /* Wie dlt, aber mit Kragarmen ka (links) und ke (rechts): Stützmomente s[0] und s[n] sind die Kragmomente,
     Auflagerkräfte r enthalten die Kraglast. Laststellungen über alle Felder und Kragarme. */
  dltk(L, ka = 0, ke = 0){
    const key = L.join("/") + "|" + ka + "|" + ke; BUCHFN._dltk ??= {}; if (BUCHFN._dltk[key]) return BUCHFN._dltk[key];
    const n = L.length;
    const loese = w => {   /* w = [Kragarm links, Felder …, Kragarm rechts] */
      const M = Array(n + 1).fill(0); M[0] = -w[0] * ka * ka / 2; M[n] = -w[n + 1] * ke * ke / 2;
      const m = n - 1;
      if (m > 0){
        const A = [...Array(m)].map(() => Array(m).fill(0)), b = Array(m).fill(0);
        for (let i = 0; i < m; i++){ const a = L[i], c = L[i + 1]; A[i][i] = 2 * (a + c); if (i) A[i][i - 1] = a; if (i < m - 1) A[i][i + 1] = c;
          b[i] = -(w[i + 1] * a ** 3 + w[i + 2] * c ** 3) / 4; if (i === 0) b[i] -= a * M[0]; if (i === m - 1) b[i] -= c * M[n]; }
        for (let i = 1; i < m; i++){ const f = A[i][i - 1] / A[i - 1][i - 1]; A[i][i] -= f * A[i - 1][i]; A[i][i - 1] = 0; b[i] -= f * b[i - 1]; }
        const X = Array(m).fill(0); for (let i = m - 1; i >= 0; i--) X[i] = (b[i] - (i < m - 1 ? A[i][i + 1] * X[i + 1] : 0)) / A[i][i];
        X.forEach((v, i) => M[i + 1] = v);
      }
      const f = [], r = Array(n + 1).fill(0); r[0] += w[0] * ka; r[n] += w[n + 1] * ke;
      L.forEach((l, i) => { const wi = w[i + 1], Va = wi * l / 2 + (M[i + 1] - M[i]) / l; r[i] += Va; r[i + 1] += wi * l - Va; f.push(wi > 0 ? M[i] + Va * Va / (2 * wi) : -Infinity); });
      return {M, f, r};
    };
    const g = loese(Array(n + 2).fill(1)), q = {s: Array(n + 1).fill(0), f: Array(n).fill(0), r: Array(n + 1).fill(0)};
    for (let k = 1; k < 1 << (n + 2); k++){ const w = [...Array(n + 2)].map((_, i) => (k >> i) & 1);
      if ((!ka && w[0]) || (!ke && w[n + 1])) continue;
      const e = loese(w);
      e.M.forEach((v, i) => q.s[i] = Math.min(q.s[i], v)); e.f.forEach((v, i) => q.f[i] = Math.max(q.f[i], v)); e.r.forEach((v, i) => q.r[i] = Math.max(q.r[i], v)); }
    return BUCHFN._dltk[key] = {g: {s: g.M, f: g.f, r: g.r}, q};
  },
  cotStufe(summe, nfcd){
    for (const c of [1.8, 1.6, 1.4, 1.2, 1.0]) if (summe / (nfcd / (c + 1 / c)) <= 1) return c;
    return 1.0;
  }
};

function Buch(t, el){
  const BB = t.buchbeispiele;
  let wahl = null;                                   /* zuerst Auswahl einfach / komplex */
  waehlen();

  function waehlen(){
    const quellen = [...new Set(BB.beispiele.map(b => `${b.quelle || BB.quelle} (${b.auflage || BB.auflage})`))];
    el.innerHTML = `<p class="note">Rechenbeispiele aus ${quellen.map(esc).join(" und ")}. Die Ausgangswerte lassen sich um ±10 % verändern; System, Rechenweg und Ergebnisse rechnen mit.</p>
    <div class="bb-wahl">${BB.beispiele.map((b, k) => `
      <button class="bb-karte" type="button" data-k="${k}">
        <svg viewBox="0 0 120 80" aria-hidden="true">${({kern: ICON_KERN, balken: ICON_BALKEN, kragarm: ICON_KRAGARM, kreuz: ICON_KREUZ, bruecke: ICON_BRUECKE, flachdecke: ICON_FLACHDECKE, flachdecke2: ICON_FLACHDECKE, flachdecke3: ICON_FLACHDECKE, durchstanzen: ICON_DURCHSTANZ, stanz_ecke: ICON_STANZ_ECKE, stanz_innen: ICON_STANZ, stanz_duebel: ICON_DUEBEL})[b.system] || ICON_TRAEGER}</svg>
        <span class="label">${esc((b.quelle || BB.quelle).split(":")[0])} · ${esc(b.abschnitt)}</span>
        <h3>${esc(b.titel)}</h3>
        <p>${esc(b.untertitel)} · ${b.schritte.length} Schritte</p>
      </button>`).join("")}</div>`;
    el.querySelectorAll(".bb-karte").forEach(x => x.onclick = () => { wahl = +x.dataset.k; zeigen(); window.scrollTo(0, 0); });
  }

  function zeigen(){
    const B = BB.beispiele[wahl], key = "buch-" + t.id + "-" + B.id, W = wortlaut(B);
    const p = Object.fromEntries(B.eingaben.map(e => [e.id, e.wert]));
    const gespeichert = store.get(key, {});
    B.eingaben.forEach(e => { const v = gespeichert[e.id];
      if (e.typ === "auswahl" ? e.werte.includes(v) : Number.isFinite(v) && v >= grenze(e, -1) && v <= grenze(e, 1)) p[e.id] = v; });
    const NUM = B.eingaben.filter(e => e.typ !== "auswahl"), SEL = B.eingaben.filter(e => e.typ === "auswahl");
    let modus = store.get("buch-modus", "alle"), k = 1, stufe = 0, ctxJetzt = null;
    const richtig = new Set(), versucht = new Set();
    const FCK = MATHCTX.FCK;   /* stufe des aktuellen Schritts: 0 Aufgabe, 1 Tipp, 2 Lösung */

    el.innerHTML = `
    <div class="bb-top"><button class="back" id="bb-zur" type="button">← Beispiel wählen</button>
      <div class="seg qkarten bb-tabs" id="bb-sel">${BB.beispiele.map((b, i) => `<button type="button" data-k="${i}" class="${i === wahl ? "on" : ""}" title="${esc(b.untertitel)}">
        <svg class="qsym" viewBox="0 0 120 80" aria-hidden="true">${({kern: ICON_KERN, balken: ICON_BALKEN, kragarm: ICON_KRAGARM, kreuz: ICON_KREUZ, bruecke: ICON_BRUECKE, flachdecke: ICON_FLACHDECKE, flachdecke2: ICON_FLACHDECKE, flachdecke3: ICON_FLACHDECKE, durchstanzen: ICON_DURCHSTANZ, stanz_ecke: ICON_STANZ_ECKE, stanz_innen: ICON_STANZ, stanz_duebel: ICON_DUEBEL})[b.system] || ICON_TRAEGER}</svg>
        <span class="qt">${esc(b.titel).replace(/(Plattenbalken|Torsions|Hohlkasten)(?=\p{Ll})/gu, "$1&shy;")}</span><span class="qq">${esc((b.quelle || BB.quelle).split(":")[0])}</span></button>`).join("")}</div></div>
    <div class="bb-head"><span class="label">${esc(B.quelle || BB.quelle)} · ${esc(B.abschnitt)}</span><h3>${esc(B.untertitel)}</h3><p>${B.aufgabe}</p>
</div>
    <div class="bb-grid">
      <figure class="bb-sys"><svg id="bb-svg" viewBox="0 0 720 600" role="img" aria-label="Statisches System mit Lasten und Querschnitt"></svg>
        <svg id="bb-sg" class="bb-sg" viewBox="0 0 720 210" role="img" aria-label="Schnittgrößenverläufe"></svg>
        <figcaption class="bb-fest" id="bb-fest"></figcaption></figure>
      <div class="panel bb-in"><h3>Ausgangswerte</h3><p class="bb-hint">Spielraum ±10 % um die ${W.werte}</p>
        ${SEL.map(e => `<div class="bb-sl bb-sel" data-e="${e.id}"><label for="bb-${e.id}">${e.label}</label>
          <select id="bb-${e.id}">${e.werte.map(w => `<option ${w === p[e.id] ? "selected" : ""}>${esc(w)}</option>`).join("")}</select>
          <div class="bb-rg"><span>${W.quelle}: ${esc(e.wert)}</span><span class="bb-dev" id="bb-d-${e.id}"></span></div></div>`).join("")}
        ${NUM.map(e => `<div class="bb-sl" data-e="${e.id}">
          <label for="bb-${e.id}">${e.label}</label><output id="bb-o-${e.id}"></output>
          <input type="range" id="bb-${e.id}" min="${grenze(e, -1)}" max="${grenze(e, 1)}" step="${e.step}" value="${p[e.id]}">
          <div class="bb-rg"><span>${fmt(grenze(e, -1), e.d)}</span><span class="bb-dev" id="bb-d-${e.id}"></span><span>${fmt(grenze(e, 1), e.d)}</span></div></div>`).join("")}
        <div class="bb-btns"><button class="btn" id="bb-zufall" type="button">Zufallswerte</button><button class="btn ghost" id="bb-reset" type="button">${W.werte} laden</button></div>
        ${SEL.length ? `<label class="bb-chk"><input type="checkbox" id="bb-zsel"> Beton und Expositionsklasse mitwürfeln</label>` : ""}</div>
    </div>
    ${(B.videos || []).length ? `<div class="bb-vids">${B.videos.map(v => `<figure class="bb-vid"><video src="${videoPfad(v.datei)}"${v.bild ? ` poster="${videoPfad(v.bild)}"` : ""} controls muted loop playsinline preload="metadata"></video>
      <figcaption><b>${esc(v.titel)}</b>${v.text ? ` – ${esc(v.text)}` : ""}</figcaption></figure>`).join("")}</div>` : ""}
    ${B.system?.startsWith("flachdecke") ? fd3dHtml() : ""}
    <div class="results" id="bb-res" style="margin-top:16px"></div>
    <section class="rw">
      <div class="row bb-druck">${IN_FRAME ? `<p class="note" style="margin:0">PDF-Export: in der Web-App unter ${esc((DATA.site || "").replace(/^https?:\/\//, ""))} öffnen.</p>`
        : `<button class="btn" id="bb-pdf" type="button">Rechenweg als PDF</button><button class="btn ghost" id="bb-pdf-a" type="button">Aufgabenblatt als PDF</button>`}</div>
      <div class="rw-head"><h3>Bemessung Schritt für Schritt</h3>
        <div class="seg bb-modus" id="bb-modus"><button type="button" data-m="einzeln">Einzeln aufdecken</button><button type="button" data-m="alle">Alle Schritte</button></div></div>
      <div class="rw-doc" id="bb-rw"></div>
      <figure class="bb-sys bb-bew" id="bb-bewfig"><h4 class="bb-ab">Bewehrungsskizze</h4><svg id="bb-bew" viewBox="0 0 720 380" role="img" aria-label="Bewehrungsskizze"></svg>
        <figcaption class="bb-fest" id="bb-bewcap"></figcaption></figure>
      <div class="row bb-nav" id="bb-nav"><button class="btn" id="bb-next" type="button">Tipp anzeigen</button><button class="btn ghost" id="bb-loes" type="button">Lösung zeigen</button><button class="btn ghost" id="bb-allk" type="button">Alle Schritte zeigen</button><span class="label" id="bb-cnt"></span></div>
      <p class="bb-score" id="bb-score"></p>
    </section>`;

    const v3 = B.system?.startsWith("flachdecke") ? fd3d($("#bb-3d"), B.system) : null;
    $("#bb-zur").onclick = () => { waehlen(); window.scrollTo(0, 0); };
    el.querySelectorAll("#bb-sel button").forEach(b => b.onclick = () => { wahl = +b.dataset.k; zeigen(); });
    if ($("#bb-pdf")){
      $("#bb-pdf").onclick = () => { const {ctx, digits} = ctxNeu(); druckBuch(BB, B, ctx, digits, true, $("#bb-svg").innerHTML, $("#bb-sg").innerHTML, bewehrung(B, ctx)); };
      $("#bb-pdf-a").onclick = () => { const {ctx, digits} = ctxNeu(); druckBuch(BB, B, ctx, digits, false, $("#bb-svg").innerHTML); };
    }
    $("#bb-zufall").onclick = () => {
      NUM.forEach(e => {
        const lo = grenze(e, -1), n = Math.round((grenze(e, 1) - lo) / e.step);
        p[e.id] = +(lo + Math.floor(Math.random() * (n + 1)) * e.step).toFixed(6);
        $("#bb-" + e.id).value = p[e.id];
      });
      if ($("#bb-zsel") && $("#bb-zsel").checked){
        const zuf = a => a[Math.floor(Math.random() * a.length)];
        const xe = SEL.find(e => e.id === "xk"), be = SEL.find(e => e.id === "beton");
        if (xe) p.xk = zuf(xe.werte);
        if (be){ const min = xe ? FCK(BUCHFN.expo(p.xk).minC) : 0; p.beton = zuf(be.werte.filter(w => FCK(w) >= min)); }
        SEL.forEach(e => $("#bb-" + e.id).value = p[e.id]);
      }
      store.set(key, p); k = 1; stufe = 0; richtig.clear(); sofort(); rechnen();
    };
    $("#bb-reset").onclick = () => { store.set(key, {}); B.eingaben.forEach(e => { p[e.id] = e.wert; $("#bb-" + e.id).value = e.wert; }); sofort(); rechnen(); };
    el.querySelectorAll("#bb-modus button").forEach(b => b.onclick = () => { modus = b.dataset.m; store.set("buch-modus", modus); k = 1; stufe = 0; sichtbar(); });
    const weiter = () => {
      const N = el.querySelectorAll(".bb-step").length;
      if (stufe < 2) stufe++; else if (k < N){ k++; stufe = 0; }
      if (stufe === 1 && !el.querySelectorAll(".bb-step")[k - 1]?.querySelector(".bb-tipp")?.textContent.trim()) stufe = 2;
      sichtbar();
      const s = el.querySelectorAll(".bb-step")[k - 1];
      if (s) (stufe === 0 ? s : s.querySelector(stufe === 1 ? ".bb-tipp" : ".bb-loes") || s).scrollIntoView({behavior: "smooth", block: "nearest"});
    };
    $("#bb-next").onclick = weiter;
    $("#bb-loes").onclick = () => { stufe = 2; sichtbar(); };
    $("#bb-allk").onclick = () => { modus = "alle"; store.set("buch-modus", modus); sichtbar(); };
    let timer;
    B.eingaben.forEach(e => $("#bb-" + e.id).addEventListener(e.typ === "auswahl" ? "change" : "input", ev => {
      p[e.id] = e.typ === "auswahl" ? ev.target.value : +ev.target.value; store.set(key, p); sofort();
      clearTimeout(timer); timer = setTimeout(rechnen, 180);
    }));
    tex(el.querySelector(".bb-head")); tex(el.querySelector(".bb-in"));
    sofort(); rechnen();

    function ctxNeu(){
      const ctx = {...MATHCTX, ...BUCHFN, ...B.konstanten, ...p}, digits = {};
      B.eingaben.forEach(e => digits[e.id] = e.d ?? 0);
      compute(B.schritte, ctx, digits);
      return {ctx, digits};
    }
    /* Anzeige der Regler und Skizze sofort, Rechenweg kurz verzögert (MathJax) */
    function sofort(){
      SEL.forEach(e => {
        const geaendert = p[e.id] !== e.wert;
        $("#bb-d-" + e.id).textContent = geaendert ? "geändert" : W.wert;
        el.querySelector(`.bb-sl[data-e="${e.id}"]`).classList.toggle("chg", geaendert);
      });
      $("#bb-fest").innerHTML = B.fest.map(([a, b]) => {
        const g = a === "Beton" && ["beton", "xk"].some(id => p[id] !== undefined && p[id] !== B.eingaben.find(e => e.id === id).wert);
        const txt = a === "Beton" ? b.replace(/C\d+\/\d+/, p.beton || "$&").replace(/X[CDS]\d/, p.xk || "$&") : b;
        return `<span class="${g ? "chg" : ""}"><b>${esc(a)}</b> ${esc(txt)}</span>`;
      }).join("");
      NUM.forEach(e => {
        const dv = (p[e.id] / e.wert - 1) * 100, geaendert = Math.abs(dv) > 0.05;
        $("#bb-o-" + e.id).textContent = `${fmt(p[e.id], e.d)} ${e.einheit}`;
        $("#bb-d-" + e.id).textContent = geaendert ? `${dv > 0 ? "+" : "−"}${fmt(Math.abs(dv), 1)} %` : W.wert;
        el.querySelector(`.bb-sl[data-e="${e.id}"]`).classList.toggle("chg", geaendert);
      });
      const {ctx} = ctxNeu();
      $("#bb-sg").innerHTML = svgSchnitt(B, ctx).replace(/bb-(pf|pk|ms|hatch)/g, "sg-$1");
      if (v3) v3.update(ctx);
      $("#bb-svg").innerHTML = (({kern: svgKern, balken: svgBalken, kragarm: svgKragarm, kreuz: svgKreuz, bruecke: svgBruecke, flachdecke: svgFlachdecke, flachdecke2: svgFD2, flachdecke3: svgFD3, durchstanzen: svgDurchstanzen, stanz_ecke: (c, k) => svgStanz(c, k, "ecke"), stanz_innen: (c, k) => svgStanz(c, k, "innen"), stanz_duebel: (c, k) => svgStanz(c, k, "duebel")})[B.system] || svgTraeger)(ctx, id => { const e = B.eingaben.find(x => x.id === id); return !!e && (typeof e.wert === "string" ? p[id] !== e.wert : Math.abs(p[id] / e.wert - 1) > 0.0005); });
    }
    function rechnen(){
      const {ctx, digits} = ctxNeu(); ctxJetzt = ctx; richtig.clear(); versucht.clear();
      $("#bb-res").innerHTML = (B.ergebnisse || []).map(x => {
        const v = evalExpr(x.wert, ctx), eta = x.eta ? evalExpr(x.eta, ctx) : undefined;
        const cls = eta === undefined ? "" : eta <= 1 ? "ok" : "bad";
        const bar = eta === undefined ? "" : `<div class="util"><i style="width:${Math.min(eta, 1) * 100}%;background:var(${eta <= 1 ? "--good" : "--bad"})"></i></div>`;
        return `<div class="res ${cls}"><span class="label">${x.titel}</span><span class="v">${fmtVal(v, x.d ?? 2)}</span><span class="u">${esc(x.einheit || "")}${x.sub ? " · " + fill(x.sub, ctx, digits) : ""}</span>${bar}</div>`;
      }).join("");
      let n = 0, ab = "";
      $("#bb-rw").innerHTML = B.schritte.filter(st => cond(st, ctx)).map(st => {
        n++;
        const f = lines(st.formel, ctx), e = lines(st.einsetzen, ctx);
        const kopf = st.abschnitt !== ab ? `<h4 class="bb-ab" data-ab="${esc(st.abschnitt)}">${esc(st.abschnitt)}</h4>` : "";
        ab = st.abschnitt;
        const formeln = (arr, cls) => arr.length ? `<div class="${cls}">${arr.map(x => `<div>$\\displaystyle ${fill(x, ctx, digits, B.einheiten)}$</div>`).join("")}</div>` : "";
        const ansatz = e.length ? formeln(f, "rw-f") : "", loesung = e.length ? formeln(e, "rw-e") : formeln(f, "rw-e");
        const tipp = (st.text ? `<p>${fill(st.text, ctx, digits)}</p>` : "") + ansatz;
        return kopf + `<section class="rw-step bb-step" data-ab="${esc(st.abschnitt)}"><h4><span class="rw-n">${n}</span><span>${esc(st.titel)}</span><span class="rw-q">${W.seite || W.quelle + " S."} ${st.seite}${st.skript ? ` · <b class="bb-skr">${esc(st.skript)}</b>` : ""}</span></h4>
          ${st.frage ? `<p class="bb-frage"><b>Aufgabe:</b> ${fill(st.frage, ctx, digits)}</p>` : ""}
          ${(st.pruefen || []).length ? `<div class="bb-ask"><span class="bb-tag">Dein Ergebnis</span>${st.pruefen.map(q => `<div class="ask"><label for="bb-a-${n}-${q.id}">$${q.label}$</label><input id="bb-a-${n}-${q.id}" data-id="${q.id}" inputmode="decimal" autocomplete="off"><span class="unit">${esc(q.einheit)}</span><span class="mk"></span></div>`).join("")}
            <div class="row"><button class="btn ghost bb-pruef" type="button">Prüfen</button><span class="bb-fb"></span></div></div>` : ""}
          <div class="bb-tipp">${tipp ? `<span class="bb-tag">Tipp</span>${tipp}` : ""}</div>
          <div class="bb-loes"><span class="bb-tag">Lösung</span>${loesung}
            ${st.notiz ? `<p class="bb-notiz"><b>${W.hinweis}:</b> ${esc(st.notiz)}</p>` : ""}</div>
        </section>`;
      }).join("");
      el.querySelectorAll(".bb-ask").forEach(a => {
        a.querySelector(".bb-pruef").onclick = () => pruefe(a);
        a.querySelectorAll("input").forEach(i => i.addEventListener("keydown", ev => { if (ev.key === "Enter") pruefe(a); }));
      });
      const bw = bewehrung(B, ctx);
      $("#bb-bew").innerHTML = bw.svg; $("#bb-bewcap").textContent = bw.cap;
      sichtbar();
      tex($("#bb-res")); tex($("#bb-rw"));
    }
    /* eigenes Ergebnis prüfen: ±2 % (wie bei den Übungsaufgaben), Komma oder Punkt */
    function pruefe(a){
      let ok = 0, alle = 0;
      a.querySelectorAll(".ask").forEach(r => {
        const inp = r.querySelector("input"), mk = r.querySelector(".mk"), soll = ctxJetzt[inp.dataset.id];
        const raw = inp.value.trim().replace(/\s/g, "").replace(",", ".");
        inp.classList.remove("ok", "no"); mk.className = "mk"; mk.textContent = "";
        alle++;
        if (!raw) return;
        const ist = parseFloat(raw), gut = Number.isFinite(ist) && Math.abs(ist - soll) <= Math.max(Math.abs(soll) * 0.02, 0.005);
        inp.classList.add(gut ? "ok" : "no"); mk.classList.add(gut ? "ok" : "no"); mk.textContent = gut ? "✓" : "✗";
        const key = inp.id; versucht.add(key); if (gut) richtig.add(key); else richtig.delete(key);
        if (gut) ok++;
      });
      a.querySelector(".bb-fb").textContent = ok === alle ? "Alles richtig – weiter zur Lösung." : ok ? `${ok} von ${alle} richtig.` : "Noch nicht – schau dir den Tipp an.";
      a.querySelector(".bb-fb").className = "bb-fb " + (ok === alle ? "ok" : "no");
      zaehler();
    }
    function zaehler(){
      const N = el.querySelectorAll(".bb-ask .ask").length;
      $("#bb-score").textContent = versucht.size ? `Selbst gerechnet: ${richtig.size} von ${N} Werten richtig` : "";
    }
    function sichtbar(){
      const steps = [...el.querySelectorAll(".bb-step")], N = steps.length;
      if (k > N) k = N;
      const alle = modus === "alle";
      steps.forEach((s, i) => {
        s.hidden = !alle && i >= k;
        const aktiv = !alle && i === k - 1, st = aktiv ? stufe : 2;
        const tp = s.querySelector(".bb-tipp"), lo = s.querySelector(".bb-loes");
        if (tp) tp.hidden = st < 1 || !tp.textContent.trim();
        if (lo) lo.hidden = st < 2;
        const ak = s.querySelector(".bb-ask");
        if (ak) ak.hidden = alle;
        s.classList.toggle("bb-aktiv", aktiv);
        s.querySelectorAll(".bb-tag").forEach(x => x.hidden = alle);
      });
      el.querySelectorAll(".bb-ab").forEach(h => h.hidden = !steps.some(s => !s.hidden && s.dataset.ab === h.dataset.ab));
      el.querySelectorAll("#bb-modus button").forEach(b => b.classList.toggle("on", b.dataset.m === modus));
      $("#bb-nav").hidden = modus === "alle";
      const tippLeer = !steps[k - 1]?.querySelector(".bb-tipp")?.textContent.trim();
      const ende = k >= N && stufe === 2;
      $("#bb-next").textContent = stufe === 0 ? (tippLeer ? "Lösung zeigen" : "Tipp anzeigen") : stufe === 1 ? "Lösung zeigen" : "Nächster Schritt";
      $("#bb-next").disabled = ende;
      $("#bb-loes").hidden = stufe !== 0 || tippLeer;
      zaehler();
      $("#bb-cnt").textContent = `Schritt ${Math.min(k, N)} von ${N} · ${["Aufgabe", "Tipp", "Lösung"][stufe]}`;
      $("#bb-bewfig").hidden = !(modus === "alle" || ende) || !$("#bb-bew").innerHTML.trim();
    }
  }
}
/* ---------- Druckansicht im Stil des Lehrbuchs (Rechenweg bzw. Aufgabenblatt) ---------- */
function druckBuch(BB, B, ctx, digits, mitLoesung, svg, svg2 = "", bew = null){
  let box = document.getElementById("printarea");
  if (!box){ box = document.createElement("div"); box.id = "printarea"; document.body.appendChild(box); }
  const kap = (B.abschnitt.match(/\d+\.\d+/) || [B.kap || ""])[0], Q = B.quelle || BB.quelle, AUFL = B.auflage || BB.auflage;
  const datum = new Date().toLocaleDateString("de-DE");
  const geaendert = B.eingaben.some(e => ctx[e.id] !== e.wert);
  const wert = e => e.typ === "auswahl" ? esc(ctx[e.id]) : `${fmt(ctx[e.id], e.d)}${e.einheit ? " " + esc(e.einheit) : ""}`;
  const daten = B.eingaben.map(e => `<span>${e.label}</span><span class="n">${wert(e)}</span>`).join("");
  const fest = B.fest.filter(([a]) => a !== "Beton").map(([a, b]) => `<span>${esc(a)}</span><span class="n">${esc(b)}</span>`).join("");
  const abb = svg.replace(/bb-(pf|pk|ms|hatch|clip)/g, "pr-$1");
  const anm = [];
  let ab = "", nr = 0, html = "";
  for (const st of B.schritte){
    if (!cond(st, ctx)) continue;
    nr++;
    if (st.abschnitt !== ab && ab && mitLoesung && svg2 && !html.includes("bd-abb2")) html += `<figure class="bd-abb bd-abb2"><div class="bb-sys"><svg viewBox="0 0 720 210">${svg2.replace(/sg-(pf|pk|ms|hatch)/g, "p2-$1")}</svg></div><figcaption><b>Abb. 2</b>&ensp;${esc(B.abb2 || "Schnittgrößenverläufe")}</figcaption></figure>`;
    if (st.abschnitt !== ab){ ab = st.abschnitt; const [num, ...rest] = ab.split(" "); html += `<h3 class="bd-h3"><span>${esc(num)}</span>${esc(rest.join(" "))}</h3>`; }
    if (!mitLoesung){
      html += `<div class="bd-auf"><span class="bd-nr">${nr}</span><div><p>${fill(st.frage || st.titel, ctx, digits)}</p>${(st.pruefen || []).length
        ? `<p class="bd-erg">${st.pruefen.map(q => `$${q.label}$ = <span class="bd-luecke"></span>${q.einheit ? " " + esc(q.einheit) : ""}`).join("&emsp;")}</p>` : ""}</div></div>`;
      continue;
    }
    const f = lines(st.formel, ctx), e = lines(st.einsetzen, ctx);
    let fn = "";
    if (st.notiz){ anm.push(st.notiz); fn = `<sup class="bd-fn">${anm.length}</sup>`; }
    html += `<div class="bd-step">${st.skript ? `<p class="bd-skr">${esc(st.skript)}</p>` : ""}<p>${st.text ? fill(st.text, ctx, digits) : `<b>${esc(st.titel)}</b>`}${fn}</p>
      <div class="bd-eq">${[...f, ...e].map(x => `<div>$\\displaystyle ${fill(x, ctx, digits, B.einheiten)}$</div>`).join("")}</div></div>`;
  }
  box.innerHTML = `<div class="buchdruck">
    <div class="bd-kopf"><span>${esc(Q)} · ${esc(B.abschnitt)}</span><span>Betonbau 4 · ${mitLoesung ? "Rechenweg" : "Aufgabenblatt"} · ${datum}</span></div>
    <h2 class="bd-h2"><span>${esc(kap)}</span>${esc(B.titel)}${/torsion/i.test(B.titel) || /^(flachdecke|durchstanzen|stanz_)/.test(B.system || "") ? "" : " Torsionsbemessung"}</h2>
    <h3 class="bd-h3"><span>${esc(kap)}.1</span>Aufgabenstellung</h3>
    <p>${fill(B.aufgabe, ctx, digits)}${geaendert ? ` Die Ausgangswerte sind gegenüber ${B.wortlaut ? "der Vorgabe" : "dem Buch"} verändert (Werte siehe Tabelle).` : ""}</p>
    <figure class="bd-abb"><div class="bb-sys"><svg viewBox="0 0 720 600">${abb}</svg></div>
      <figcaption><b>Abb. 1</b>&ensp;${esc(B.untertitel)} – statisches System, Querschnitt und Lasten</figcaption></figure>
    <div class="bd-tab">${daten}${fest}</div>
    ${html}
    ${mitLoesung && bew && bew.svg ? `<figure class="bd-abb"><div class="bb-sys"><svg viewBox="0 0 720 380">${bew.svg.replace(/bb-(pf|pk|ms|hatch)/g, "p3-$1")}</svg></div><figcaption><b>Abb. 3</b>&ensp;Bewehrungsskizze – ${esc(bew.cap)}</figcaption></figure>` : ""}
    ${mitLoesung && anm.length ? `<div class="bd-anm">${anm.map((a, i) => `<p><sup>${i + 1}</sup> ${esc(a)}</p>`).join("")}</div>` : ""}
    ${!mitLoesung ? `<p class="bd-hinweis">Lösungen: in der Lernplattform unter Buchbeispiele mit denselben Werten (${geaendert ? "Werte wie oben einstellen" : wortlaut(B).werte}).</p>` : ""}
    <p class="bd-fuss">Rechenweg nach ${esc(Q)} (${esc(AUFL)}), erstellt mit der Betonbau-4-Lernplattform. Ohne Gewähr.</p></div>`;
  const go = () => { document.body.classList.add("printing"); setTimeout(() => window.print(), 50); };
  window.addEventListener("afterprint", () => document.body.classList.remove("printing"), {once: true});
  if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([box]).then(go).catch(go); else go();
}
/* ---------- Eigene Unterlagen je Beispiel: im Browser (IndexedDB) auf dem Gerät, nie hochgeladen ---------- */
const UDB = {
  db: null,
  async open(){
    if (this.db) return this.db;
    this.db = await new Promise((ok, fail) => {
      const r = indexedDB.open("betonbau4-unterlagen", 1);
      r.onupgradeneeded = () => r.result.createObjectStore("dateien", {keyPath: "id", autoIncrement: true}).createIndex("bsp", "bsp");
      r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error);
    });
    return this.db;
  },
  async tx(mode, fn){ const db = await this.open(); return new Promise((ok, fail) => { const t = db.transaction("dateien", mode), st = t.objectStore("dateien"); const r = fn(st); t.oncomplete = () => ok(r && r.result); t.onerror = () => fail(t.error); }); },
  liste(bsp){ return this.tx("readonly", st => st.index("bsp").getAll(bsp)); },
  add(bsp, f){ return this.tx("readwrite", st => st.add({bsp, name: f.name, typ: f.type, groesse: f.size, datei: f, zeit: Date.now()})); },
  del(id){ return this.tx("readwrite", st => st.delete(id)); }
};
async function unterlagen(bsp, ul, inp, zahl){
  const zeichnen = async () => {
    let L = [];
    try { L = await UDB.liste(bsp) || []; }
    catch(e){ ul.innerHTML = `<li class="bb-hint">In dieser Ansicht kann der Browser keine Dateien speichern – bitte die Web-App direkt öffnen.</li>`; inp.disabled = true; return; }
    zahl.textContent = L.length ? `(${L.length})` : "";
    ul.innerHTML = L.length ? L.map(d => `<li><button type="button" class="linkbtn" data-o="${d.id}">${esc(d.name)}</button><span class="bb-hint">${fmt(d.groesse / 1048576, 1)} MB</span><button type="button" class="linkbtn bb-del" data-d="${d.id}" aria-label="${esc(d.name)} entfernen">entfernen</button></li>`).join("")
      : `<li class="bb-hint">Noch keine eigenen Unterlagen zu diesem Beispiel.</li>`;
    ul.querySelectorAll("[data-o]").forEach(b => b.onclick = () => { const d = L.find(x => x.id === +b.dataset.o); if (d) window.open(URL.createObjectURL(d.datei), "_blank"); });
    ul.querySelectorAll("[data-d]").forEach(b => b.onclick = async () => { await UDB.del(+b.dataset.d); zeichnen(); });
  };
  inp.onchange = async () => { for (const f of inp.files) { try { await UDB.add(bsp, f); } catch(e){} } inp.value = ""; zeichnen(); };
  zeichnen();
}
/* Videos liegen neben der Web-App unter videos/; in der Vorschau (eine Datei ohne Nachbardateien) von der Website laden */
function videoPfad(datei){
  const site = (typeof DATA !== "undefined" && DATA.site) ? DATA.site.replace(/\/$/, "") : "";
  return /github\.io$/.test(location.hostname) || !site ? `videos/${datei}` : `${site}/videos/${datei}`;
}
function wortlaut(B){ return Object.assign({quelle: "Buch", wert: "Buchwert", werte: "Buchwerte", hinweis: "Hinweis zum Buch"}, B.wortlaut || {}); }
function grenze(e, s){ const v = e.wert * (1 + s * 0.1); return +(Math.round(v / e.step) * e.step).toFixed(6); }

/* ---------- Skizzen ---------- */
const ICON_TRAEGER = '<path d="M10 52h100" stroke-width="4"/><path d="M14 52l-6 10h12zM106 52l-6 10h12z"/><path d="M60 14v32M55 38l5 9 5-9"/><path d="M14 30h92M24 30v18M44 30v18M76 30v18M96 30v18"/>';
const ICON_BALKEN = '<path d="M10 56h100" stroke-width="4"/><path d="M14 56l-6 10h12zM106 56l-6 10h12z"/><path d="M14 28h92M26 28v20M44 28v20M62 28v20M80 28v20M98 28v20"/><path d="M48 70a12 6 0 1 0 24 0"/><path d="M72 70l-6-1M72 70l1 5"/>';
const ICON_KRAGARM = '<path d="M14 10v60" stroke-width="2"/><path d="M8 14l6-4M8 24l6-4M8 34l6-4M8 44l6-4M8 54l6-4M8 64l6-4"/><path d="M14 30L58 56h50" stroke-width="4"/><path d="M92 26v24M87 42l5 9 5-9"/>';
const ICON_KREUZ = '<path d="M14 10v44" stroke-width="2"/><path d="M8 14l6-4M8 24l6-4M8 34l6-4M8 44l6-4M8 54l6-4"/><path d="M14 24L96 70" stroke-width="4"/><path d="M40 52h72" stroke-width="4"/><path d="M42 30v18M37 40l5 9 5-9M96 50v16M91 58l5 9 5-9"/>';
const ICON_BRUECKE = '<path d="M6 22h108" stroke-width="4"/><path d="M24 24l4 26h14l4-26M74 24l4 26h14l4-26"/><path d="M20 66h80M28 60l-4 6h8zM60 60l-4 6h8zM92 60l-4 6h8z"/>';
const ICON_FLACHDECKE = '<rect x="10" y="12" width="100" height="56" stroke-width="3"/><path d="M35 12v56M60 12v56M85 12v56M10 31h100M10 50h100" stroke-dasharray="3 3"/><path d="M33 29h4v4h-4zM58 29h4v4h-4zM83 29h4v4h-4zM33 48h4v4h-4zM58 48h4v4h-4zM83 48h4v4h-4z" fill="currentColor"/>';
const ICON_DURCHSTANZ = '<path d="M8 30h104v12H8z" stroke-width="2.5"/><path d="M52 42v32M68 42v32" stroke-width="3"/><path d="M52 42L30 30M68 42L90 30" stroke-dasharray="4 3"/><path d="M60 64v-14M55 56l5-6 5 6"/>';
const ICON_STANZ = '<path d="M8 28h104v14H8z" stroke-width="2.5"/><path d="M53 42v32M67 42v32" stroke-width="3"/><path d="M38 30v10M30 30v10M22 30v10M82 30v10M90 30v10M98 30v10" stroke-width="2.5"/>';
const ICON_STANZ_ECKE = '<path d="M14 10v60h96" stroke-width="2.5"/><circle cx="30" cy="54" r="7" fill="currentColor"/><path d="M14 30h16a24 24 0 0 1 24 24v16" stroke-dasharray="4 3"/><path d="M14 18h16a36 36 0 0 1 36 36v16" stroke-dasharray="2 4"/>';
const ICON_DUEBEL = '<rect x="50" y="30" width="20" height="20" fill="currentColor"/><path d="M60 26V6M60 54v20M46 40H16M74 40h30" stroke-width="3"/><path d="M60 18h0M60 10h0M60 62h0M60 70h0M28 40h0M20 40h0M92 40h0M100 40h0" stroke-width="7" stroke-linecap="round"/>';
const ICON_KERN = '<path d="M30 74h40M50 74V10" stroke-width="4"/><path d="M14 22h30M38 18l6 4-6 4M14 46h30M38 42l6 4-6 4"/><rect x="78" y="22" width="34" height="34"/><rect x="85" y="29" width="20" height="20"/>';

function bbTxt(x, y, haupt, index, wert, cls = "", anchor = "start"){
  return `<text x="${x}" y="${y}" text-anchor="${anchor}" class="${cls}">${haupt}${index ? `<tspan class="ix" dy="4">${index}</tspan><tspan dy="-4"> </tspan>` : " "}${wert}</text>`;
}
function bbPfeil(x1, y1, x2, y2, cls = "ld"){ return `<line class="${cls}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" marker-end="url(#bb-pf)"/>`; }
function bbMass(x1, y1, x2, y2, text, quer = false){
  const mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
  const tx = quer ? `<text x="${mx - 8}" y="${my}" text-anchor="middle" transform="rotate(-90 ${mx - 8} ${my})">${text}</text>`
                  : `<text x="${mx}" y="${my - 6}" text-anchor="middle">${text}</text>`;
  return `<line class="dim" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" marker-start="url(#bb-ms)" marker-end="url(#bb-ms)"/>${tx}`;
}
const BB_DEFS = `<defs>
  <marker id="bb-pf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah"/></marker>
  <marker id="bb-pk" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ahk"/></marker>
  <marker id="bb-ms" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1L7 4L0 7" class="dh"/></marker>
  <pattern id="bb-hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" class="hl"/></pattern></defs>`;

/* Maßkette mit Schrägstrichen wie in Bauzeichnungen; pts in Zeichnungskoordinaten, labels zwischen den Punkten */
function bbKette(pts, fest, labels, horiz, cls = []){
  const tick = q => horiz ? `<line class="dim" x1="${q - 4}" y1="${fest + 4}" x2="${q + 4}" y2="${fest - 4}"/><line class="dim" x1="${q}" y1="${fest - 6}" x2="${q}" y2="${fest + 6}"/>`
                          : `<line class="dim" x1="${fest - 4}" y1="${q + 4}" x2="${fest + 4}" y2="${q - 4}"/><line class="dim" x1="${fest - 6}" y1="${q}" x2="${fest + 6}" y2="${q}"/>`;
  let s = horiz ? `<line class="dim" x1="${pts[0] - 6}" y1="${fest}" x2="${pts[pts.length - 1] + 6}" y2="${fest}"/>`
                : `<line class="dim" x1="${fest}" y1="${pts[0] - 6}" x2="${fest}" y2="${pts[pts.length - 1] + 6}"/>`;
  pts.forEach(q => s += tick(q));
  labels.forEach((t, i) => {
    if (t === "") return;
    const m = (pts[i] + pts[i + 1]) / 2, c = cls[i] || "";
    s += horiz ? `<text x="${m}" y="${fest - 5}" text-anchor="middle" class="dl ${c}">${t}</text>`
               : `<text x="${fest - 5}" y="${m}" text-anchor="middle" class="dl ${c}" transform="rotate(-90 ${fest - 5} ${m})">${t}</text>`;
  });
  return s;
}
const bbCm = v => fmt(v * 100, 0);

/* ---------- Isometrie: Quader mit Ober-, Vorder- und Seitenfläche; x nach rechts hinten, y nach links hinten, z nach oben ---------- */
const ISO_C = Math.cos(Math.PI / 6), ISO_S = 0.5;
function isoRaum(punkte, box){   /* Maßstab und Lage so wählen, dass alle Punkte in box = [x, y, w, h] passen */
  const roh = punkte.map(([x, y, z]) => [(x - y) * ISO_C, -(x + y) * ISO_S - z]);
  const u0 = Math.min(...roh.map(p => p[0])), u1 = Math.max(...roh.map(p => p[0])), v0 = Math.min(...roh.map(p => p[1])), v1 = Math.max(...roh.map(p => p[1]));
  const s = Math.min(box[2] / (u1 - u0), box[3] / (v1 - v0));
  const ox = box[0] + (box[2] - (u1 - u0) * s) / 2 - u0 * s, oy = box[1] + (box[3] - (v1 - v0) * s) / 2 - v0 * s;
  const P = (x, y, z) => [ox + (x - y) * ISO_C * s, oy - ((x + y) * ISO_S + z) * s];
  const pt = a => a.map(p => P(...p).map(v => v.toFixed(1)).join(",")).join(" ");
  return {P, s,
    quader(x0, x1, y0, y1, z0, z1, cls){
      return `<g class="iso ${cls}"><polygon class="f-l" points="${pt([[x0, y0, z0], [x0, y1, z0], [x0, y1, z1], [x0, y0, z1]])}"/>`
        + `<polygon class="f-v" points="${pt([[x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]])}"/>`
        + `<polygon class="f-o" points="${pt([[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]])}"/></g>`;
    },
    verdeckt(x0, x1, y0, y1, z0, z1){        /* Kanten eines verdeckten Quaders gestrichelt */
      const k = [[[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], [x0, y0, z1]], [[x1, y0, z0], [x1, y0, z1]], [[x1, y1, z0], [x1, y1, z1]], [[x0, y1, z0], [x0, y1, z1]], [[x0, y1, z0], [x1, y1, z0], [x1, y0, z0]]];
      return k.map(l => `<polyline class="iso-hid" points="${pt(l)}"/>`).join("");
    },
    poly(a, cls){ return `<polygon class="${cls}" points="${pt(a)}"/>`; },
    linie(a, b, cls, marker){ const [p, q] = [P(...a), P(...b)]; return `<line class="${cls}" x1="${p[0].toFixed(1)}" y1="${p[1].toFixed(1)}" x2="${q[0].toFixed(1)}" y2="${q[1].toFixed(1)}"${marker ? ` marker-end="url(#${marker})"` : ""}/>`; },
    pfad(a, cls, marker){ return `<polyline class="${cls}" points="${pt(a)}"${marker ? ` marker-end="url(#${marker})"` : ""}/>`; },
    text(p, t, cls = "", anchor = "start", dx = 0, dy = 0){ const q = P(...p); return `<text x="${(q[0] + dx).toFixed(1)}" y="${(q[1] + dy).toFixed(1)}" text-anchor="${anchor}" class="${cls}">${t}</text>`; }
  };
}
const bbIdx = (h, i) => `${h}<tspan class="ix" dy="4">${i}</tspan><tspan dy="-4"> </tspan>`;

/* ---------- Schräge Parallelprojektion wie in den Buchabbildungen: y frontal nach rechts, x schräg nach rechts hinten, z nach oben ---------- */
const OBL_K = 0.9, OBL_W = 16 * Math.PI / 180;
function oblRaum(punkte, box){
  const roh = punkte.map(([x, y, z]) => [y + x * OBL_K * Math.cos(OBL_W), -(z + x * OBL_K * Math.sin(OBL_W))]);
  const u0 = Math.min(...roh.map(p => p[0])), u1 = Math.max(...roh.map(p => p[0])), v0 = Math.min(...roh.map(p => p[1])), v1 = Math.max(...roh.map(p => p[1]));
  const s = Math.min(box[2] / (u1 - u0), box[3] / (v1 - v0));
  const ox = box[0] + (box[2] - (u1 - u0) * s) / 2 - u0 * s, oy = box[1] + (box[3] - (v1 - v0) * s) / 2 - v0 * s;
  const P = (x, y, z) => [ox + (y + x * OBL_K * Math.cos(OBL_W)) * s, oy - (z + x * OBL_K * Math.sin(OBL_W)) * s];
  const pt = a => a.map(p => P(...p).map(v => v.toFixed(1)).join(",")).join(" ");
  const R = {P, s, pt,
    quader(x0, x1, y0, y1, z0, z1, cls){       /* sichtbar: Vorderseite (x0), Oberseite (z1), rechte Seite (y1) */
      return `<g class="iso ${cls}"><polygon class="f-l" points="${pt([[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]])}"/>`
        + `<polygon class="f-o" points="${pt([[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]])}"/>`
        + `<polygon class="f-v" points="${pt([[x0, y0, z0], [x0, y1, z0], [x0, y1, z1], [x0, y0, z1]])}"/></g>`;
    },
    poly: (a, cls) => `<polygon class="${cls}" points="${pt(a)}"/>`,
    linie(a, b, cls, marker){ const [p, q] = [P(...a), P(...b)]; return `<line class="${cls}" x1="${p[0].toFixed(1)}" y1="${p[1].toFixed(1)}" x2="${q[0].toFixed(1)}" y2="${q[1].toFixed(1)}"${marker ? ` marker-end="url(#${marker})"` : ""}/>`; },
    text(p, t, cls = "", anchor = "start", dx = 0, dy = 0, rot = 0){ const q = P(...p), x = (q[0] + dx).toFixed(1), y = (q[1] + dy).toFixed(1);
      return `<text x="${x}" y="${y}" text-anchor="${anchor}" class="${cls}"${rot ? ` transform="rotate(${rot} ${x} ${y})"` : ""}>${t}</text>`; },
    /* Maßkette entlang a→b mit Schrägstrichen, Texte zwischen den Punkten */
    kette(pkte, labels, cls = [], unten = true, rot = 0){
      let s = `<polyline class="dim" points="${pt(pkte)}"/>`;
      pkte.forEach(p => { const [x, y] = P(...p); s += `<line class="dim" x1="${x - 4}" y1="${y + 4}" x2="${x + 4}" y2="${y - 4}"/>`; });
      labels.forEach((t, i) => { const [x1, y1] = P(...pkte[i]), [x2, y2] = P(...pkte[i + 1]), x = (x1 + x2) / 2, y = (y1 + y2) / 2;
        s += `<text x="${x}" y="${y}" dy="${unten ? 14 : -5}" text-anchor="middle" class="dl ${cls[i] || ""}"${rot ? ` transform="rotate(${rot} ${x} ${y})"` : ""}>${t}</text>`; });
      return s;
    }
  };
  return R;
}
const OBL_ROT = -Math.atan2(OBL_K * Math.sin(OBL_W), OBL_K * Math.cos(OBL_W) * 1) * 180 / Math.PI;   /* Schriftwinkel entlang der x-Achse */
const bbU = (x, y, t, anchor = "start") => `<text x="${x}" y="${y}" text-anchor="${anchor}" class="ttl-u">${t}</text>`;

/* Torsionsbalken mit Kragplatte (Wendehorst, sinngemäß): Isometrie, statisches System, Baustoffe/Lasten, Schnitt */
function svgBalken(c, chg){
  const k = id => chg(id) ? "chg" : "";
  const l = c.l, t = c.tW, b = c.b, h = c.h, hp = c.hp, lk = c.lk, xe = l + t;
  let s = BB_DEFS;

  /* Isometrie: Balkenachse frontal (y), Kragplatte nach hinten (x), Wände quer zur Balkenachse */
  const I = oblRaum([[-0.35, -t - 0.1, -1.0], [b + lk + 0.1, xe + 0.1, h + 0.75], [b + lk, -t, h + 0.75], [-0.35, xe, -1.0]], [12, 36, 432, 236]);
  s += bbU(40, 24, "Isometrie");
  const wand = y0 => I.quader(-0.35, b + 0.35, y0, y0 + t, -1.0, 0, "sup");
  s += wand(-t) + wand(l);
  s += I.quader(b, b + lk, -t, xe, h - hp, h, "neben");
  s += I.quader(0, b, -t, xe, 0, h, "haupt");
  for (let i = 0; i <= 9; i++){ const y = 0.15 + i * (l - 0.3) / 9; s += I.linie([b + lk * 0.55, y, h + 0.6], [b + lk * 0.55, y, h + 0.03], "ld thin", "bb-pf"); }
  s += I.linie([b + lk * 0.55, 0.15, h + 0.6], [b + lk * 0.55, l - 0.15, h + 0.6], "ld thin");
  s += I.text([b + lk * 0.55, l * 0.5, h + 0.6], `${bbIdx("q", "k")}= ${fmt(c.qk, 1)} kN/m²`, "lt " + k("qk"), "middle", 0, -8);
  s += I.text([b + lk * 0.2, l * 0.5, h], "Kragplatte", "lbl2", "middle", 0, 4);
  s += I.text([0, l * 0.5, h * 0.5], "Balken", "lbl2", "middle", 0, 5);
  s += I.text([-0.35, xe, -0.55], "Wand", "lbl2", "start", 6, 0);
  /* statisches System: Einfeldträger mit Gabellagern, g+q und Streckentorsion m_T */
  const S = oblRaum([[0, 0, -1.2], [c.leff, 0, -1.2], [c.leff, 0, 1.4], [0, 0, 1.2], [0, 0.6, 0], [c.leff, -0.6, 0]], [458, 34, 250, 236]);
  s += bbU(704, 24, "statisches System", "end");
  for (let i = 0; i <= 14; i++){ const x = i * c.leff / 14; s += S.linie([x, 0, 0.9], [x, 0, 0.04], "ld thin", "bb-pf"); }
  s += S.linie([0, 0, 0.9], [c.leff, 0, 0.9], "ld thin");
  s += S.text([c.leff * 0.1, 0, 0.9], `${bbIdx("g", "d")}+ ${bbIdx("q", "d")}= ${fmt(c.gd + c.qd, 2)} kN/m`, "lt " + (k("qk") || k("hp") || k("lk") || k("b") || k("h")), "start", 0, -6, OBL_ROT);
  s += S.linie([0, 0, 0], [c.leff, 0, 0], "bb-beam");
  for (const x of [0, c.leff]){
    const [px, py] = S.P(x, 0, 0);
    s += `<path class="bb-sup" d="M${px} ${py}l-8 13h16z"/><line class="bb-gnd" x1="${px - 11}" y1="${py + 13}" x2="${px + 11}" y2="${py + 13}"/>`
      + `<path class="bb-sup" d="M${px - 9} ${py - 14}v14M${px + 9} ${py - 14}v14" fill="none"/>`;            /* Gabel */
  }
  /* Streckentorsion: Momentenvektoren mit Doppelpfeil unter der Achse */
  for (let i = 1; i <= 6; i++){ const x = i * c.leff / 7; s += S.linie([x - 0.18, 0, -0.45], [x + 0.18, 0, -0.45], "ld thin", "bb-pf") + S.linie([x - 0.18, 0, -0.45], [x + 0.12, 0, -0.45], "ld thin", "bb-pf"); }
  s += S.text([c.leff * 0.5, 0, -0.45], `${bbIdx("m", "T,d")}= ${fmt(c.mT, 2)} kNm/m`, "lt " + (k("qk") || k("lk") || k("hp")), "middle", 0, 18, OBL_ROT);
  s += S.kette([[0, 0, -1.0], [c.leff, 0, -1.0]], [`${bbIdx("l", "eff")}= ${fmt(c.leff, 2)} m`], [k("l")], true, OBL_ROT);

  /* untere Reihe: Baustoffe, Lasten, Schnitt durch Balken und Platte */
  s += `<g transform="translate(0 290)">`;
  s += `<text x="20" y="40" class="in2 ${k("beton") || k("xk")}">Beton: ${esc(c.beton)}; ${esc(c.xk)}</text>
    <text x="20" y="62" class="in2">Bewehrung: B500 B</text>
    <text x="20" y="98" class="in2">Lasten Platte:</text>
    <text x="20" y="120" class="in2 gr ${k("hp")}">g<tspan class="ix" dy="4">k</tspan><tspan dy="-4"> = ${fmt(c.gkp, 2)} kN/m²</tspan></text>
    <text x="20" y="142" class="in2 gr ${k("qk")}">q<tspan class="ix" dy="4">k</tspan><tspan dy="-4"> = ${fmt(c.qk, 1)} kN/m²</tspan></text>
    <text x="20" y="178" class="in2">lichte Weite:</text>
    <text x="20" y="200" class="in2 gr ${k("l")}">l = ${fmt(c.l, 2)} m</text>`;
  const sc = 200, x0 = 300, y0 = 82, wb = b * sc, hb = h * sc, wp = lk * sc, hpp = hp * sc;
  s += bbU(x0 - 20, 30, "Querschnitt am Auflager");
  const umriss = `M${x0} ${y0}h${wb + wp}v${hpp}h${-wp}v${hb - hpp}h${-wb}z`;
  s += `<path class="conc" d="${umriss}"/><path class="hatchd" d="${umriss}"/>`;
  s += `<rect class="conc" x="${x0 - 12}" y="${y0 + hb}" width="${wb + 24}" height="60" fill="url(#bb-hatch)"/><text x="${x0 + wb / 2}" y="${y0 + hb + 50}" text-anchor="middle" class="lbl2">Wand</text>`;
  for (let i = 0; i <= 6; i++){ const x = x0 + wb + 6 + i * (wp - 12) / 6; s += bbPfeil(x, y0 - 34, x, y0 - 3, "ld thin"); }
  s += `<line class="ld thin" x1="${x0 + wb + 6}" y1="${y0 - 34}" x2="${x0 + wb + wp - 6}" y2="${y0 - 34}"/>`;
  s += `<text x="${x0 + wb + wp / 2}" y="${y0 - 40}" text-anchor="middle" class="in2 gr ${k("qk") || k("hp")}">g<tspan class="ix" dy="4">k</tspan><tspan dy="-4"> + q</tspan><tspan class="ix" dy="4">k</tspan></text>`;
  s += bbKette([x0, x0 + wb, x0 + wb + wp], y0 + hb + 78, [bbCm(b), bbCm(lk)], true, [k("b"), k("lk")]);
  s += bbKette([y0, y0 + hb], x0 - 24, [bbCm(h)], false, [k("h")]);
  s += bbKette([y0, y0 + hpp], x0 + wb + wp + 18, [bbCm(hp)], false, [k("hp")]);
  return s + `</g>`;
}

/* Kragarm mit Endausleger (Hausübung 6a, sinngemäß): Isometrie, statisches System, Baustoffe/Lasten, Schnitte 1–1 und 2–2 */
function svgKragarm(c, chg){
  const k = id => chg(id) ? "chg" : "";
  const lK = c.lK, lE = c.lE, a = c.a, bK = c.bK, bE = c.bE, h = c.h;
  let s = BB_DEFS;
  const mass = (S, p, q, t, cls, dx = 0, dy = 14) => {      /* einfache Maßlinie zwischen zwei Raumpunkten */
    const [x1, y1] = S.P(...p), [x2, y2] = S.P(...q);
    return `<line class="dim" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" marker-start="url(#bb-ms)" marker-end="url(#bb-ms)"/>`
      + `<text x="${(x1 + x2) / 2 + dx}" y="${(y1 + y2) / 2 + dy}" text-anchor="middle" class="dl ${cls}">${t}</text>`;
  };

  /* Isometrie wie im Aufgabenblatt: Wand oben links, Kragbalken schräg nach vorn, Endausleger nach rechts */
  const yQ = bE / 2, xQ = bK + lE - a;
  const I = isoRaum([[-0.7, lK + 0.4, h + 1.0], [bK + 0.7, lK + 0.4, -1.0], [bK + lE, 0, h + 1.3], [0, 0, -0.2], [bK + lE, bE, -0.2]], [12, 36, 432, 236]);
  s += bbU(40, 24, "Isometrie");
  s += I.quader(-0.7, bK + 0.7, lK, lK + 0.4, -1.0, h + 1.0, "sup");
  s += I.quader(bK, bK + lE, 0, bE, 0, h, "neben");
  s += I.quader(0, bK, 0, lK, 0, h, "haupt");
  s += I.linie([xQ, yQ, h + 1.2], [xQ, yQ, h + 0.03], "ld big", "bb-pf");
  s += I.text([xQ, yQ, h + 1.2], bbIdx("Q", "k") + `= ${fmt(c.Qk, 0)} kN`, "lt " + k("Qk"), "start", 6, 4);
  s += I.text([0, lK * 0.5, h * 0.3], "Kragbalken", "lbl2", "end", -8, 4);
  s += I.text([bK + lE * 0.5, 0, h * 0.25], "Endausleger", "lbl2", "start", 0, 18);
  s += I.text([-0.7, lK + 0.4, h + 1.0], "Wand", "lbl2", "start", 4, -6);

  /* statisches System */
  const S = isoRaum([[0, lK + 0.2, 1.3], [0, lK + 0.2, -0.9], [lE, 0, 1.6], [lE, 0, -0.9], [0, -0.4, -0.9], [lE + 0.2, 0, 0]], [458, 34, 250, 236]);
  s += bbU(704, 24, "statisches System", "end");
  s += S.linie([0, lK, 0], [0, 0, 0], "bb-beam") + S.linie([0, 0, 0], [lE, 0, 0], "bb-beam");
  const [wx, wy] = S.P(0, lK, 0);
  s += `<rect x="${wx - 9}" y="${wy - 22}" width="9" height="44" fill="url(#bb-hatch)"/><line class="bb-gnd" x1="${wx}" y1="${wy - 22}" x2="${wx}" y2="${wy + 22}"/>`;
  for (let i = 0; i <= 8; i++){ const y = 0.1 + i * (lK - 0.2) / 8; s += S.linie([0, y, 0.6], [0, y, 0.04], "ld thin", "bb-pf"); }
  s += S.linie([0, 0.1, 0.6], [0, lK - 0.1, 0.6], "ld thin");
  for (let i = 0; i <= 7; i++){ const x = 0.1 + i * (lE - 0.2) / 7; s += S.linie([x, 0, 0.6], [x, 0, 0.04], "ld thin", "bb-pf"); }
  s += S.linie([0.1, 0, 0.6], [lE - 0.1, 0, 0.6], "ld thin");
  s += S.linie([lE - a, 0, 1.45], [lE - a, 0, 0.04], "ld big", "bb-pf") + S.text([lE - a, 0, 1.45], bbIdx("Q", "Ed"), "lt " + k("Qk"), "start", 6, 4);
  s += S.text([0, lK * 0.6, 0.6], bbIdx("g", "Ed,K"), "lt " + (k("bK") || k("h")), "end", -4, -4);
  s += S.text([lE * 0.35, 0, 0.6], bbIdx("g", "Ed,E"), "lt " + (k("bE") || k("h")), "middle", 0, -8);
  s += mass(S, [0, 0, -0.6], [0, lK, -0.6], fmt(lK, 2), k("lK"), -18, 8);
  s += mass(S, [0, 0, -0.6], [lE - a, 0, -0.6], fmt(lE - a, 2), k("lE") || k("a"), 6, 16);
  s += mass(S, [lE - a, 0, -0.6], [lE, 0, -0.6], fmt(a, 2), k("a"), 6, 16);

  /* untere Reihe: Baustoffe und Lasten, Schnitte 1–1 (Kragbalken) und 2–2 (Endausleger), Maße in cm */
  s += `<g transform="translate(0 290)">`;
  s += `<text x="20" y="40" class="in2 ${k("beton") || k("xk")}">Beton: ${esc(c.beton)}; ${esc(c.xk)}</text>
    <text x="20" y="62" class="in2">Bewehrung: B500</text>
    <text x="20" y="98" class="in2">Bemessungslasten:</text>
    <text x="20" y="120" class="in2 gr ${k("bE") || k("h")}">g<tspan class="ix" dy="4">Ed,E</tspan><tspan dy="-4"> = ${fmt(c.gE, 2)} kN/m</tspan></text>
    <text x="20" y="142" class="in2 gr ${k("bK") || k("h")}">g<tspan class="ix" dy="4">Ed,K</tspan><tspan dy="-4"> = ${fmt(c.gK, 2)} kN/m</tspan></text>
    <text x="20" y="164" class="in2 gr ${k("Qk")}">Q<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.QEd, 1)} kN</tspan></text>`;
  const sc = 180 / 0.88, y0 = 60, hh = h * sc;
  const q1 = 300, q2 = 300 + bK * sc + 110;
  s += bbU(q1 - 10, 30, "Schnitt 1–1 (Kragbalken)") + bbU(q2 - 10, 30, "Schnitt 2–2 (Endausleger)");
  for (const [x, bw, kb] of [[q1, bK * sc, "bK"], [q2, bE * sc, "bE"]]){
    s += `<rect class="conc" x="${x}" y="${y0}" width="${bw}" height="${hh}"/><rect class="hatchd" x="${x}" y="${y0}" width="${bw}" height="${hh}"/>`;
    s += bbKette([x, x + bw], y0 + hh + 18, [bbCm(kb === "bK" ? bK : bE)], true, [k(kb)]);
    s += bbKette([y0, y0 + hh], x + bw + 16, [bbCm(h)], false, [k("h")]);
  }
  return s + `</g>`;
}

/* Kragbalken mit Querbalken (Klausur 2018, Aufg. 3, sinngemäß): Isometrie, statisches System, Lasten, Schnitte 1–1 und 2–2 */
function svgKreuz(c, chg){
  const k = id => chg(id) ? "chg" : "";
  const L = c.L, l1 = c.l1, l2 = c.l2, a1 = c.a1, a2 = c.a2, b1 = c.b1, b2 = c.b2, h = c.h;
  let s = BB_DEFS;
  const mass = (S, p, q, t, cls, dx = 0, dy = 14) => {
    const [x1, y1] = S.P(...p), [x2, y2] = S.P(...q);
    return `<line class="dim" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" marker-start="url(#bb-ms)" marker-end="url(#bb-ms)"/>`
      + `<text x="${(x1 + x2) / 2 + dx}" y="${(y1 + y2) / 2 + dy}" text-anchor="middle" class="dl ${cls}">${t}</text>`;
  };

  /* Isometrie */
  const I = isoRaum([[-0.7, L + 0.4, h + 0.6], [0.7, L + 0.4, -0.8], [-a1, l2, h + 1.3], [a2, l2, h], [0, 0, h + 1.3], [0, 0, -0.2], [-a1, l2, -0.2]], [20, 44, 420, 226]);
  s += bbU(250, 24, "Isometrie");
  s += I.quader(-0.7, 0.7, L, L + 0.4, -0.8, h + 0.6, "sup");
  s += I.quader(b2 / 2, a2, l2 - b1 / 2, l2 + b1 / 2, 0, h, "neben");
  s += I.quader(-b2 / 2, b2 / 2, l2 + b1 / 2, L, 0, h, "haupt");
  s += I.quader(-b2 / 2, b2 / 2, 0, l2 + b1 / 2, 0, h, "haupt");
  s += I.quader(-a1, -b2 / 2, l2 - b1 / 2, l2 + b1 / 2, 0, h, "neben");
  s += I.linie([-a1 + 0.08, l2, h + 1.2], [-a1 + 0.08, l2, h + 0.03], "ld big", "bb-pf") + I.text([-a1 + 0.08, l2, h + 1.2], bbIdx("Q", "k1") + `= ${fmt(c.Qk1, 0)} kN`, "lt " + k("Qk1"), "start", 6, 4);
  s += I.linie([0, 0.08, h + 1.2], [0, 0.08, h + 0.03], "ld big", "bb-pf") + I.text([0, 0.08, h + 1.2], bbIdx("Q", "k2") + `= ${fmt(c.Qk2, 0)} kN`, "lt " + k("Qk2"), "start", 6, 4);
  s += I.text([-b2 / 2, L - 0.4, 0], "Stab 2", "lbl2", "start", 4, 18);
  s += I.text([a2 * 0.6, l2 - b1 / 2, h * 0.3], "Stab 1", "lbl2", "start", 6, 14);
  s += I.text([-0.7, L, -0.8], "Wand", "lbl2", "end", -4, 0);

  /* statisches System */
  const S = isoRaum([[0, L + 0.2, 1.8], [0, L + 0.2, -0.6], [-a1, l2, 1.8], [-a1, l2, -0.6], [a2, l2, 0], [0, -0.3, 1.8], [0, -0.3, -0.6]], [450, 40, 262, 236]);
  s += bbU(704, 24, "statisches System", "end");
  s += S.linie([0, L, 0], [0, 0, 0], "bb-beam") + S.linie([-a1, l2, 0], [a2, l2, 0], "bb-beam");
  const [wx, wy] = S.P(0, L, 0);
  s += `<rect x="${wx - 9}" y="${wy - 22}" width="9" height="44" fill="url(#bb-hatch)"/><line class="bb-gnd" x1="${wx}" y1="${wy - 22}" x2="${wx}" y2="${wy + 22}"/>`;
  for (let i = 0; i <= 10; i++){ const y = 0.1 + i * (L - 0.2) / 10; s += S.linie([0, y, 0.6], [0, y, 0.04], "ld thin", "bb-pf"); }
  s += S.linie([0, 0.1, 0.6], [0, L - 0.1, 0.6], "ld thin");
  for (let i = 0; i <= 10; i++){ const x = -a1 + 0.1 + i * (a1 + a2 - 0.2) / 10; s += S.linie([x, l2, 0.6], [x, l2, 0.04], "ld thin", "bb-pf"); }
  s += S.linie([-a1 + 0.1, l2, 0.6], [a2 - 0.1, l2, 0.6], "ld thin");
  s += S.linie([-a1, l2, 1.5], [-a1, l2, 0.04], "ld big", "bb-pf") + S.text([-a1, l2, 1.5], bbIdx("Q", "d1"), "lt " + k("Qk1"), "middle", 0, -6);
  s += S.linie([0, 0, 1.5], [0, 0, 0.04], "ld big", "bb-pf") + S.text([0, 0, 1.5], bbIdx("Q", "d2"), "lt " + k("Qk2"), "middle", 0, -6);
  const lab = (p, t, cls, an, dx, dy) => S.text(p, t, "dl " + cls, an, dx, dy);
  s += lab([0, (l2 + L) / 2, 0], `l<tspan class="ix" dy="4">1</tspan><tspan dy="-4"> = ${fmt(l1, 2)}</tspan>`, k("l1"), "end", -10, 14);
  s += lab([0, l2 * 0.55, 0], `l<tspan class="ix" dy="4">2</tspan><tspan dy="-4"> = ${fmt(l2, 2)}</tspan>`, k("l2"), "end", -6, 24);
  s += lab([-a1, l2, 0], `a<tspan class="ix" dy="4">1</tspan><tspan dy="-4"> = ${fmt(a1, 2)}</tspan>`, k("a1"), "end", -10, 2);
  s += lab([a2 * 0.5, l2, 0.6], `a<tspan class="ix" dy="4">2</tspan><tspan dy="-4"> = ${fmt(a2, 2)}</tspan>`, k("a2"), "end", -4, -8);

  /* untere Reihe */
  s += `<g transform="translate(0 290)">`;
  s += `<text x="20" y="40" class="in2 ${k("beton") || k("xk")}">Beton: ${esc(c.beton)}; ${esc(c.xk)}</text>
    <text x="20" y="62" class="in2">Bewehrung: B500</text>
    <text x="20" y="98" class="in2">Bemessungslasten:</text>
    <text x="20" y="120" class="in2 gr ${k("b1") || k("h")}">g<tspan class="ix" dy="4">d1</tspan><tspan dy="-4"> = ${fmt(c.g1, 2)} kN/m</tspan></text>
    <text x="20" y="142" class="in2 gr ${k("b2") || k("h")}">g<tspan class="ix" dy="4">d2</tspan><tspan dy="-4"> = ${fmt(c.g2, 2)} kN/m</tspan></text>
    <text x="20" y="164" class="in2 gr ${k("Qk1")}">Q<tspan class="ix" dy="4">d1</tspan><tspan dy="-4"> = ${fmt(c.Q1, 0)} kN</tspan></text>
    <text x="20" y="186" class="in2 gr ${k("Qk2")}">Q<tspan class="ix" dy="4">d2</tspan><tspan dy="-4"> = ${fmt(c.Q2, 0)} kN</tspan></text>`;
  const sc = 180 / 0.66, y0 = 60, hh = h * sc;
  const q1 = 300, q2 = 300 + b1 * sc + 110;
  s += bbU(q1 - 10, 30, "Schnitt 1–1 (Stab 1)") + bbU(q2 - 10, 30, "Schnitt 2–2 (Stab 2)");
  for (const [x, bw, kb] of [[q1, b1 * sc, "b1"], [q2, b2 * sc, "b2"]]){
    s += `<rect class="conc" x="${x}" y="${y0}" width="${bw}" height="${hh}"/><rect class="hatchd" x="${x}" y="${y0}" width="${bw}" height="${hh}"/>`;
    s += bbKette([x, x + bw], y0 + hh + 18, [bbCm(kb === "b1" ? b1 : b2)], true, [k(kb)]);
    s += bbKette([y0, y0 + hh], x + bw + 16, [bbCm(h)], false, [k("h")]);
  }
  return s + `</g>`;
}

/* Flachdecke (Finckh, Kap. Flachdecken, sinngemäß): Grundriss mit Stützenraster, Streifen und Einzugsfläche; Ersatzsysteme beider Richtungen */
function svgFlachdecke(c, chg){
  const k = id => chg(id) ? "chg" : "";
  const lx = c.lx, ly = c.ly, ue = c.ds / 2;
  let s = BB_DEFS;
  /* Grundriss: 4 Felder in x (Achsen 1–5), 3 Felder in y (Achsen A–D) */
  const sk = Math.min(400 / (4 * lx + 2 * ue), 250 / (3 * ly + 2 * ue)), X = 56, Y = 62;
  const gx = i => X + (ue + i * lx) * sk, gy = j => Y + (ue + j * ly) * sk;
  s += bbU(24, 24, "Grundriss");
  s += `<rect class="conc" x="${X}" y="${Y}" width="${(4 * lx + 2 * ue) * sk}" height="${(3 * ly + 2 * ue) * sk}"/>`;
  /* Gurtstreifen an Achse 2 (je 0,2·l_x beidseits) und Feldstreifen dazwischen, Richtung l_y */
  s += `<rect class="sg neg" opacity="0.35" x="${gx(1) - 0.2 * lx * sk}" y="${Y}" width="${0.4 * lx * sk}" height="${(3 * ly + 2 * ue) * sk}"/>`;
  s += `<rect class="sg pos" opacity="0.25" x="${gx(1) + 0.2 * lx * sk}" y="${Y}" width="${0.6 * lx * sk}" height="${(3 * ly + 2 * ue) * sk}"/>`;
  /* Einzugsfläche der Innenstütze B-2 */
  s += `<rect x="${gx(1) - 0.607 * lx * sk}" y="${gy(1) - 0.6 * ly * sk}" width="${1.143 * lx * sk}" height="${1.1 * ly * sk}" fill="none" stroke="var(--link)" stroke-width="2" stroke-dasharray="6 3"/>`;
  for (let i = 0; i <= 4; i++) s += `<line class="dim" stroke-dasharray="8 4" x1="${gx(i)}" y1="${Y - 14}" x2="${gx(i)}" y2="${gy(3) + ue * sk + 6}"/><text x="${gx(i)}" y="${Y - 18}" text-anchor="middle" class="lbl2">${i + 1}</text>`;
  for (let j = 0; j <= 3; j++) s += `<line class="dim" stroke-dasharray="8 4" x1="${X - 14}" y1="${gy(j)}" x2="${gx(4) + ue * sk + 6}" y2="${gy(j)}"/><text x="${X - 18}" y="${gy(j) + 4}" text-anchor="end" class="lbl2">${"ABCD"[j]}</text>`;
  const ds = Math.max(5, c.ds * sk);
  for (let i = 0; i <= 4; i++) for (let j = 0; j <= 3; j++) s += `<rect x="${gx(i) - ds / 2}" y="${gy(j) - ds / 2}" width="${ds}" height="${ds}" fill="currentColor"/>`;
  s += `<text x="${gx(1) + 6}" y="${gy(1) - 6}" class="lbl2">B-2</text><text x="${gx(0) + 6}" y="${gy(1) + 16}" class="lbl2">B-1</text><text x="${gx(0) + 6}" y="${gy(0) - 6}" class="lbl2">A-1</text>`;
  s += `<text x="${gx(1) - 0.2 * lx * sk - 3}" y="${gy(3) + ue * sk + 20}" text-anchor="end" class="dl">Gurtstreifen</text><text x="${gx(1) + 0.2 * lx * sk + 3}" y="${gy(3) + ue * sk + 20}" class="dl">Feldstreifen</text>`;
  s += bbKette([gx(2), gx(3)], gy(3) + ue * sk + 40, [`l<tspan class="ix" dy="4">x</tspan><tspan dy="-4"> = ${fmt(lx, 2)}</tspan>`], true, [k("lx")]);
  s += bbKette([gy(2), gy(3)], gx(4) + ue * sk + 20, [`l<tspan class="ix" dy="4">y</tspan><tspan dy="-4"> = ${fmt(ly, 2)}</tspan>`], false, [k("ly")]);

  /* Vorgaben */
  const tx = 540;
  s += bbU(704, 24, "Vorgaben", "end");
  s += `<text x="${tx}" y="62" class="in2 ${k("beton") || k("xk")}">${esc(c.beton)}, ${esc(c.xk)}</text>
    <text x="${tx}" y="84" class="in2 ${k("h")}">h = ${fmt(c.h * 100, 0)} cm</text>
    <text x="${tx}" y="106" class="in2 ${k("ds") || k("hs")}">Stütze ${fmt(c.ds * 100, 0)}/${fmt(c.ds * 100, 0)}, h<tspan class="ix" dy="4">S</tspan><tspan dy="-4"> = ${fmt(c.hs, 2)} m</tspan></text>
    <text x="${tx}" y="136" class="in2 ${k("gk2")}">g<tspan class="ix" dy="4">k,2</tspan><tspan dy="-4"> = ${fmt(c.gk2, 2)} kN/m²</tspan></text>
    <text x="${tx}" y="158" class="in2 ${k("qk")}">q<tspan class="ix" dy="4">k</tspan><tspan dy="-4"> = ${fmt(c.qk, 2)} kN/m²</tspan></text>
    <text x="${tx}" y="188" class="in2 gr">g<tspan class="ix" dy="4">d</tspan><tspan dy="-4"> = ${fmt(c.gd, 1)} kN/m²</tspan></text>
    <text x="${tx}" y="210" class="in2 gr">q<tspan class="ix" dy="4">d</tspan><tspan dy="-4"> = ${fmt(c.qd, 2)} kN/m²</tspan></text>
    <text x="${tx}" y="244" class="lbl2" fill="var(--link)">- - Einzugsfläche B-2</text>`;

  /* Ersatzsysteme */
  const system = (y, n, l, titel, breite, sup) => {
    const x0 = 60, L = 600, f = L / n;
    let t = `<text x="24" y="${y - 44}" class="ttl-u">${titel}</text><text x="${x0 + L}" y="${y - 44}" text-anchor="end" class="dl">Streifenbreite ${breite}</text>`;
    t += `<line class="bb-beam" x1="${x0}" y1="${y}" x2="${x0 + L}" y2="${y}"/>`;
    for (let i = 0; i <= n; i++){ const x = x0 + i * f;
      t += `<path d="M${x} ${y + 2}l-7 12h14z" fill="none" stroke="currentColor" stroke-width="1.5"/><text x="${x}" y="${y + 30}" text-anchor="middle" class="dl">${sup[i]}</text>`; }
    for (let i = 0; i <= 24; i++){ const x = x0 + 4 + i * (L - 8) / 24; t += bbPfeil(x, y - 26, x, y - 3, "ld thin"); }
    t += `<line class="ld thin" x1="${x0 + 4}" y1="${y - 26}" x2="${x0 + L - 4}" y2="${y - 26}"/>`;
    for (let i = 0; i < n; i++) t += `<text x="${x0 + (i + 0.5) * f}" y="${y + 30}" text-anchor="middle" class="dl">${l}</text>`;
    return t;
  };
  const p = `(g<tspan class="ix" dy="4">d</tspan><tspan dy="-4"> + q</tspan><tspan class="ix" dy="4">d</tspan><tspan dy="-4">)</tspan>`;
  s += system(420, 3, `l<tspan class="ix" dy="4">y</tspan><tspan dy="-4"> = ${fmt(ly, 2)}</tspan>`, "Y-Richtung (m<tspan class=\"ix\" dy=\"4\">xx</tspan><tspan dy=\"-4\">): Dreifeldträger</tspan>", `l<tspan class="ix" dy="4">x</tspan><tspan dy="-4"> · ${p}</tspan>`, ["A", "B", "C", "D"]);
  s += system(548, 4, `l<tspan class="ix" dy="4">x</tspan><tspan dy="-4"> = ${fmt(lx, 2)}</tspan>`, "X-Richtung (m<tspan class=\"ix\" dy=\"4\">yy</tspan><tspan dy=\"-4\">): Vierfeldträger</tspan>", `l<tspan class="ix" dy="4">y</tspan><tspan dy="-4"> · ${p}</tspan>`, ["A", "B", "C", "D", "E"]);
  return s;
}

/* Übung Flachdecken Beispiel 2: Grundriss (A–E, 1–4) mit Rand-/Mittelstützen, Wand und Unterzügen, darunter die Ersatzträger */
function svgFD2(c, chg){
  const k = id => chg(id) ? "chg" : "";
  const Ly = [c.ly1, c.ly, c.ly], Lx = 4 * c.lx, LyS = Ly.reduce((a, b) => a + b, 0);
  let s = BB_DEFS;
  const sk = Math.min(440 / Lx, 270 / LyS), X = 50, Y = 52;
  const gx = i => X + i * c.lx * sk, gy = j => Y + (LyS - Ly.slice(0, j).reduce((a, b) => a + b, 0)) * sk;   /* Achse 1 unten */
  s += bbU(24, 24, "Grundriss");
  s += `<rect class="conc" x="${X}" y="${Y}" width="${Lx * sk}" height="${LyS * sk}"/>`;
  /* Gurtstreifen um Achse B (je 0,2·l) zur Orientierung */
  s += `<rect class="sg neg" opacity="0.3" x="${gx(1) - 0.2 * c.lx * sk}" y="${Y}" width="${0.4 * c.lx * sk}" height="${LyS * sk}"/>`;
  for (let i = 0; i <= 4; i++) s += `<line class="dim" stroke-dasharray="8 4" x1="${gx(i)}" y1="${Y - 12}" x2="${gx(i)}" y2="${gy(0) + 8}"/><text x="${gx(i)}" y="${Y - 16}" text-anchor="middle" class="lbl2">${"ABCDE"[i]}</text>`;
  for (let j = 0; j <= 3; j++) s += `<line class="dim" stroke-dasharray="8 4" x1="${X - 12}" y1="${gy(j)}" x2="${gx(4) + 8}" y2="${gy(j)}"/><text x="${X - 16}" y="${gy(j) + 4}" text-anchor="end" class="lbl2">${j + 1}</text>`;
  /* Unterzüge in 1 und 4, Wand in E */
  s += `<line x1="${X}" y1="${gy(0)}" x2="${gx(4)}" y2="${gy(0)}" stroke="currentColor" stroke-width="5"/><line x1="${X}" y1="${gy(3)}" x2="${gx(4)}" y2="${gy(3)}" stroke="currentColor" stroke-width="5"/>`;
  s += `<rect x="${gx(4) - c.tw * sk / 2}" y="${Y}" width="${Math.max(4, c.tw * sk)}" height="${LyS * sk}" fill="currentColor"/>`;
  for (let i = 0; i <= 3; i++) for (const j of [1, 2]){
    const w = (i === 0 ? c.dsA : c.a) * sk, h = (i === 0 ? c.dsA : c.b) * sk;
    s += `<rect x="${gx(i) - Math.max(4, w) / 2}" y="${gy(j) - Math.max(4, h) / 2}" width="${Math.max(4, w)}" height="${Math.max(4, h)}" fill="currentColor"/>`;
  }
  s += `<circle cx="${gx(1)}" cy="${gy(2)}" r="16" fill="none" stroke="var(--accent)" stroke-width="2.4"/><text x="${gx(1) + 20}" y="${gy(2) - 12}" class="lbl2" fill="var(--accent)">3/B</text>`;
  s += `<text x="${X + 6}" y="${gy(0) - 6}" class="dl">Unterzug</text><text x="${gx(4) - 8}" y="${Y + 14}" text-anchor="end" class="dl">Wand</text>`;
  s += bbKette([gx(1), gx(2)], gy(0) + 26, [`l<tspan class="ix" dy="4">x</tspan><tspan dy="-4"> = ${fmt(c.lx, 2)}</tspan>`], true, [k("lx")]);
  s += bbKette([gy(1), gy(0)], gx(4) + 22, [fmt(c.ly1, 2)], false, [k("ly1")]);
  s += bbKette([gy(2), gy(1)], gx(4) + 22, [fmt(c.ly, 2)], false, [k("ly")]);
  s += bbKette([gy(3), gy(2)], gx(4) + 22, [fmt(c.ly, 2)], false, [k("ly")]);

  const tx = 556;
  s += bbU(704, 24, "Vorgaben", "end");
  s += `<text x="${tx}" y="62" class="in2 ${k("beton")}">${esc(c.beton)}</text>
    <text x="${tx}" y="84" class="in2 ${k("h")}">h = ${fmt(c.h * 100, 0)} cm</text>
    <text x="${tx}" y="106" class="in2 ${k("a") || k("b")}">Mitte ${fmt(c.a * 100, 0)}/${fmt(c.b * 100, 0)} cm</text>
    <text x="${tx}" y="128" class="in2 ${k("dsA")}">Rand ${fmt(c.dsA * 100, 0)}/${fmt(c.dsA * 100, 0)} cm</text>
    <text x="${tx}" y="158" class="in2 ${k("gA")}">g<tspan class="ix" dy="4">k</tspan><tspan dy="-4"> = ${fmt(c.gk, 2)} kN/m²</tspan></text>
    <text x="${tx}" y="180" class="in2 ${k("qk")}">q<tspan class="ix" dy="4">k</tspan><tspan dy="-4"> = ${fmt(c.qk, 2)} kN/m²</tspan></text>
    <text x="${tx}" y="210" class="in2 gr">V<tspan class="ix" dy="4">Ed,3/B</tspan><tspan dy="-4"> = ${fmt(c.V3B, 0)} kN</tspan></text>`;

  /* Ersatzträger */
  const traeger = (y, L, titel, links, rechts) => {
    const x0 = 60, W = 600, ges = L.reduce((a, b) => a + b, 0), f = W / ges;
    let t = `<text x="24" y="${y - 40}" class="ttl-u">${titel}</text><line class="bb-beam" x1="${x0}" y1="${y}" x2="${x0 + W}" y2="${y}"/>`;
    let xa = x0;
    const pos = [x0]; L.forEach(l => { xa += l * f; pos.push(xa); });
    pos.forEach((x, i) => {
      const art = i === 0 ? links : i === pos.length - 1 ? rechts : "stuetze";
      if (art === "gelenk") t += `<path d="M${x} ${y + 2}l-7 12h14z" fill="none" stroke="currentColor" stroke-width="1.5"/>`;
      else t += `<line x1="${x}" y1="${y - 22}" x2="${x}" y2="${y + 22}" stroke="currentColor" stroke-width="${art === "wand" ? 6 : 3}"/>`;
    });
    for (let i = 0; i <= 24; i++){ const x = x0 + 4 + i * (W - 8) / 24; t += bbPfeil(x, y - 24, x, y - 3, "ld thin"); }
    L.forEach((l, i) => t += `<text x="${(pos[i] + pos[i + 1]) / 2}" y="${y + 30}" text-anchor="middle" class="dl">${fmt(l, 2)}</text>`);
    return t;
  };
  s += traeger(420, [c.lx, c.lx, c.lx, c.lx], "x-Richtung: Vierfeldträger, eingespannt in Stütze A und Wand E", "stuetze", "wand");
  s += traeger(540, Ly, "y-Richtung: Dreifeldträger auf den Unterzügen 1 und 4", "gelenk", "gelenk");
  return s;
}
/* Abb. 2: Bemessungsmomente y-Richtung in den drei Streifen */
function fd2Schnitt(c){
  const pos = ["I", "2", "II", "3", "III"], st = [["G", "innerer Gurt", "neg"], ["N", "äußerer Gurt", "pos"], ["F", "Feldstreifen", "pos"]];
  const max = Math.max(...pos.flatMap(p => st.map(([z]) => Math.abs(c["y" + z + p + "e"] || 0)))) || 1, y0 = 118, H = 70;
  let s = `<text x="14" y="18" class="ttl-u">m<tspan class="ix" dy="3">Ed,y</tspan><tspan dy="-3"> [kNm/m] – innerer Gurt / äußerer Gurt / Feldstreifen</tspan></text>`;
  pos.forEach((p, i) => {
    const x0 = 50 + i * 132;
    st.forEach(([z, , cls], j) => {
      const v = c["y" + z + p + "e"] || 0, hb = Math.abs(v) / max * H, x = x0 + j * 30, yb = v < 0 ? y0 - hb : y0;
      s += `<rect class="sg ${v < 0 ? "neg" : "pos"}" opacity="${1 - j * 0.28}" x="${x}" y="${yb}" width="26" height="${hb}"/>`;
      if (j === 0) s += `<text x="${x + 13}" y="${v < 0 ? yb - 4 : yb + hb + 12}" text-anchor="middle" class="sgv ${v < 0 ? "neg" : "pos"}">${fmt(v, 0)}</text>`;
    });
    s += `<text x="${x0 + 43}" y="${y0 + 86}" text-anchor="middle" class="dl">${/\d/.test(p) ? "Stütze" : "Feld"} ${p}</text>`;
  });
  s += `<line class="bb-gnd" x1="40" y1="${y0}" x2="700" y2="${y0}"/>`;
  return s;
}

/* Übung Flachdecke 2: Grundriss 2 × 2 Felder mit Kragrand und Linienlager in Achse 3, darunter die Ersatzträger */
function svgFD3(c, chg){
  const k = id => chg(id) ? "chg" : "";
  const Bx = 2 * c.lx + c.lu, By = 2 * c.ly + 2 * c.lu;
  const sk = Math.min(430 / Bx, 280 / By), X0 = 46, Y0 = 50;
  const gx = x => X0 + (x + c.lu) * sk, gy = y => Y0 + (By - (y + c.lu)) * sk;   /* x ab Achse 1, y ab Achse a */
  let s = BB_DEFS + bbU(24, 24, "Grundriss");
  s += `<rect class="conc" x="${gx(-c.lu)}" y="${gy(2 * c.ly + c.lu)}" width="${Bx * sk}" height="${By * sk}"/>`;
  s += `<rect class="sg neg" opacity="0.28" x="${gx(c.lx - 0.2 * c.lx)}" y="${gy(2 * c.ly + c.lu)}" width="${0.4 * c.lx * sk}" height="${By * sk}"/>`;
  for (let i = 0; i <= 2; i++) s += `<line class="dim" stroke-dasharray="8 4" x1="${gx(i * c.lx)}" y1="${gy(2 * c.ly + c.lu) - 10}" x2="${gx(i * c.lx)}" y2="${gy(-c.lu) + 8}"/><text x="${gx(i * c.lx)}" y="${gy(2 * c.ly + c.lu) - 14}" text-anchor="middle" class="lbl2">${i + 1}</text>`;
  for (let j = 0; j <= 2; j++) s += `<line class="dim" stroke-dasharray="8 4" x1="${gx(-c.lu) - 10}" y1="${gy(j * c.ly)}" x2="${gx(2 * c.lx) + 8}" y2="${gy(j * c.ly)}"/><text x="${gx(-c.lu) - 14}" y="${gy(j * c.ly) + 4}" text-anchor="end" class="lbl2">${"abc"[j]}</text>`;
  s += `<line x1="${gx(2 * c.lx)}" y1="${gy(2 * c.ly + c.lu)}" x2="${gx(2 * c.lx)}" y2="${gy(-c.lu)}" stroke="currentColor" stroke-width="6"/>`;
  const namen = {"0,2": "A", "1,2": "B", "0,1": "C", "1,1": "D", "0,0": "E", "1,0": "F"};
  for (let i = 0; i <= 1; i++) for (let j = 0; j <= 2; j++){
    const w = Math.max(5, c.c * sk);
    s += `<rect x="${gx(i * c.lx) - w / 2}" y="${gy(j * c.ly) - w / 2}" width="${w}" height="${w}" fill="currentColor"/><text x="${gx(i * c.lx) + 8}" y="${gy(j * c.ly) - 8}" class="dl">${namen[i + "," + j]}</text>`;
  }
  s += `<circle cx="${gx(c.lx)}" cy="${gy(c.ly)}" r="15" fill="none" stroke="var(--accent)" stroke-width="2.4"/>`;
  s += `<text x="${gx(2 * c.lx) - 8}" y="${gy(c.ly / 2)}" text-anchor="end" class="dl">Linienlager</text>`;
  s += bbKette([gx(-c.lu), gx(0), gx(c.lx), gx(2 * c.lx)], gy(-c.lu) + 24, [fmt(c.lu, 2), fmt(c.lx, 2), fmt(c.lx, 2)], true, [k("lu"), k("lx"), k("lx")]);
  s += bbKette([gy(2 * c.ly + c.lu), gy(2 * c.ly), gy(c.ly), gy(0), gy(-c.lu)], gx(2 * c.lx) + 24, [fmt(c.lu, 2), fmt(c.ly, 2), fmt(c.ly, 2), fmt(c.lu, 2)], false, [k("lu"), k("ly"), k("ly"), k("lu")]);
  const tx = 556;
  s += bbU(704, 24, "Vorgaben", "end");
  s += `<text x="${tx}" y="62" class="in2 ${k("beton")}">${esc(c.beton)} · ${esc(c.xk)}</text>
    <text x="${tx}" y="84" class="in2 ${k("h")}">h = ${fmt(c.h * 100, 0)} cm</text>
    <text x="${tx}" y="106" class="in2 ${k("c")}">Stützen ${fmt(c.c * 100, 0)}/${fmt(c.c * 100, 0)} cm</text>
    <text x="${tx}" y="136" class="in2 ${k("gk2")}">g<tspan class="ix" dy="4">k</tspan><tspan dy="-4"> = ${fmt(c.gk, 2)} kN/m²</tspan></text>
    <text x="${tx}" y="158" class="in2 ${k("qk1") || k("qk2")}">q<tspan class="ix" dy="4">k</tspan><tspan dy="-4"> = ${fmt(c.qk, 2)} kN/m²</tspan></text>
    <text x="${tx}" y="188" class="in2 gr">V<tspan class="ix" dy="4">Ed,D</tspan><tspan dy="-4"> = ${fmt(c.VD, 0)} kN</tspan></text>`;
  /* Ersatzträger */
  const traeger = (y, L, ka, ke, titel, rechts) => {
    const ges = L.reduce((a, b) => a + b, 0) + ka + ke, x0 = 60, W = 600, f = W / ges;
    let t = `<text x="24" y="${y - 40}" class="ttl-u">${titel}</text><line class="bb-beam" x1="${x0}" y1="${y}" x2="${x0 + W}" y2="${y}"/>`;
    const pos = []; let xa = x0 + ka * f; pos.push(xa); L.forEach(l => { xa += l * f; pos.push(xa); });
    pos.forEach((x, i) => { if (i === pos.length - 1 && rechts === "gelenk") t += `<path d="M${x} ${y + 2}l-7 12h14z" fill="none" stroke="currentColor" stroke-width="1.5"/>`;
      else t += `<line x1="${x}" y1="${y - 22}" x2="${x}" y2="${y + 22}" stroke="currentColor" stroke-width="3"/>`; });
    for (let i = 0; i <= 24; i++){ const x = x0 + 4 + i * (W - 8) / 24; t += bbPfeil(x, y - 24, x, y - 3, "ld thin"); }
    const lab = [...(ka ? [[x0, pos[0], ka]] : []), ...L.map((l, i) => [pos[i], pos[i + 1], l]), ...(ke ? [[pos[pos.length - 1], x0 + W, ke]] : [])];
    lab.forEach(([a, b, l]) => t += `<text x="${(a + b) / 2}" y="${y + 30}" text-anchor="middle" class="dl">${fmt(l, 2)}</text>`);
    return t;
  };
  s += traeger(430, [c.lx, c.lx], c.lu, 0, "x-Richtung: Kragarm + Zweifeldträger, Linienlager in Achse 3", "gelenk");
  s += traeger(545, [c.ly, c.ly], c.lu, c.lu, "y-Richtung: Zweifeldträger mit Kragarmen an a und c", "stuetze");
  return s;
}
/* Abb. 2: Bemessungsmomente im inneren Gurtstreifen, x und y */
function fd3Schnitt(c){
  const sp = [["x", "1", "Krag 1"], ["x", "I", "Feld 1–2"], ["x", "2", "Stütze 2"], ["x", "II", "Feld 2–3"], ["y", "a", "Krag a"], ["y", "I", "Feld a–b"], ["y", "b", "Stütze b"]];
  const vals = sp.map(([r, k]) => c["s" + r + "G" + k] || 0), max = Math.max(...vals.map(Math.abs)) || 1, y0 = 112, H = 72;
  let s = `<text x="14" y="18" class="ttl-u">m<tspan class="ix" dy="3">Ed</tspan><tspan dy="-3"> im inneren Gurtstreifen [kNm/m] – links x, rechts y</tspan></text>`;
  sp.forEach(([r, , lab], i) => {
    const v = vals[i], hb = Math.abs(v) / max * H, x = 40 + i * 94 + (r === "y" ? 16 : 0), yb = v < 0 ? y0 - hb : y0;
    s += `<rect class="sg ${v < 0 ? "neg" : "pos"}" x="${x}" y="${yb}" width="44" height="${hb}"/>`;
    s += `<text x="${x + 22}" y="${v < 0 ? yb - 4 : yb + hb + 13}" text-anchor="middle" class="sgv ${v < 0 ? "neg" : "pos"}">${fmt(v, 1)}</text>`;
    s += `<text x="${x + 22}" y="${y0 + 92}" text-anchor="middle" class="dl">${lab}</text>`;
  });
  s += `<line class="bb-gnd" x1="30" y1="${y0}" x2="700" y2="${y0}"/><line class="dim" x1="${40 + 4 * 94 - 4}" y1="30" x2="${40 + 4 * 94 - 4}" y2="${y0 + 96}" stroke-dasharray="4 4"/>`;
  return s;
}

/* Momente je Meter über eine Streifenbreite (Achse bis Achse): Stütze oben (rot), Feld unten (blau) */
function fdStreifen(c){
  const max = Math.max(...["mSG1", "mSG2", "mFG1", "mFG2"].map(id => Math.abs(c[id]))) || 1;
  const panel = (x0, titel, sg, sn, sf, fg, ff, quer) => {
    const W = 300, y0 = 112, H = 64, sc = v => Math.abs(v) / max * H, X = u => x0 + u * W;
    let t = `<text x="${x0}" y="20" class="ttl-u">${titel}</text><text x="${x0 + W}" y="20" text-anchor="end" class="dl">[kNm/m]</text>`;
    const stuetze = [[0, 0.1, sg], [0.1, 0.2, sn], [0.2, 0.8, sf], [0.8, 0.9, sn], [0.9, 1, sg]];
    const feld = [[0, 0.2, fg], [0.2, 0.8, ff], [0.8, 1, fg]];
    stuetze.forEach(([a, b, v]) => t += `<rect class="sg neg" x="${X(a)}" y="${y0 - sc(v)}" width="${X(b) - X(a)}" height="${sc(v)}"/>`);
    feld.forEach(([a, b, v]) => t += `<rect class="sg pos" x="${X(a)}" y="${y0}" width="${X(b) - X(a)}" height="${sc(v)}"/>`);
    t += `<line class="bb-gnd" x1="${x0 - 6}" y1="${y0}" x2="${x0 + W + 6}" y2="${y0}"/>`;
    [[0.1, sg], [0.5, sf]].forEach(([u, v]) => t += `<text x="${X(u)}" y="${y0 - sc(v) - 5}" text-anchor="middle" class="sgv neg">${fmt(v, 1)}</text>`);
    t += `<text x="${X(0.15)}" y="${y0 - sc(sn) - 5}" text-anchor="start" class="sgv neg" dx="4">${fmt(sn, 1)}</text>`;
    [[0.1, fg], [0.5, ff]].forEach(([u, v]) => t += `<text x="${X(u)}" y="${y0 + sc(v) + 14}" text-anchor="middle" class="sgv pos">${fmt(v, 1)}</text>`);
    t += `<text x="${X(0)}" y="200" class="dl">Stützenachse</text><text x="${X(1)}" y="200" text-anchor="end" class="dl">Stützenachse</text>`;
    t += `<text x="${X(0.5)}" y="200" text-anchor="middle" class="dl">Breite ${quer}</text>`;
    return t;
  };
  return panel(30, "Y-Richtung · Stütze B / Feld 1", c.mSG1, c.mSN1, c.mSF1, c.mFG1, c.mFF1, `l<tspan class="ix" dy="3">x</tspan>`)
       + panel(390, "X-Richtung · Stütze B / Feld 1", c.mSG2, c.mSN2, c.mSF2, c.mFG2, c.mFF2, `l<tspan class="ix" dy="3">y</tspan>`);
}

/* ---------- Flachdecke: interaktives 3D-Modell der Momentenflächen (Canvas, ohne Bibliothek) ----------
   Längs der Tragrichtung: Parabel je Feld durch die Stützmomente mit dem Feldmoment als Scheitel (Hüllkurve, schematisch).
   Quer dazu: Verteilung auf Gurt- und Feldstreifen nach Abb. 7.6 (Stütze 2,1 / 1,4 / 0,5, Feld 1,25 / 0,84). */
function fdLinie(stuetz, feld){
  /* liefert M(t), t in Feldern (0 … n): Parabel M = Ma + (Mb − Ma)ξ + cξ(1 − ξ), c so, dass max = Feldmoment */
  const cs = feld.map((MF, i) => {
    const Ma = stuetz[i], Mb = stuetz[i + 1], mx = c => { const xi = Math.min(1, Math.max(0, 0.5 + (Mb - Ma) / (2 * c))); return Ma + (Mb - Ma) * xi + c * xi * (1 - xi); };
    let lo = 0, hi = 8 * (Math.abs(MF) + Math.abs(Ma) + Math.abs(Mb)) + 1;
    for (let k = 0; k < 60; k++){ const m = (lo + hi) / 2; if (mx(m) < MF) lo = m; else hi = m; }
    return (lo + hi) / 2;
  });
  return t => { const i = Math.min(feld.length - 1, Math.max(0, Math.floor(t))), xi = t - i, Ma = stuetz[i], Mb = stuetz[i + 1];
    return Ma + (Mb - Ma) * xi + cs[i] * xi * (1 - xi); };
}
function fdQuer(u, neg){   /* u = Abstand zur nächsten Stützenachse / Streifenbreite (0 … 0,5) */
  return neg ? (u < 0.1 ? 2.1 : u < 0.2 ? 1.4 : 0.5) : (u < 0.2 ? 1.25 : 0.84);
}
/* Geometrie und Momentenlinien je Beispiel: Achsen, Kragarme, Stützen, Wände/Unterzüge, Linien je Meter (Bemessungswerte) und markierte Werte.
   linY = Ersatzträger in y (liefert m_xx, quer über x auf die Streifen verteilt), linX = Ersatzträger in x (m_yy). */
function fdGeo(c, sys){
  const e = (g, q) => 1.35 * c[g] + 1.5 * c[q];
  if (sys === "flachdecke2"){
    const ay = [0, c.ly1, c.ly1 + c.ly, c.ly1 + 2 * c.ly], ax = [0, 1, 2, 3, 4].map(i => i * c.lx);
    return {x0: 0, x1: 4 * c.lx, y0: 0, y1: ay[3], ax, ay, labX: ["A", "B", "C", "D", "E"], labY: ["1", "2", "3", "4"],
      linY: {P: ay, S: [0, e("y2g", "y2q"), e("y3g", "y3q"), 0], F: [e("yIg", "yIq"), e("yIIg", "yIIq"), e("yIIIg", "yIIIq")]},
      linX: {P: ax, S: [e("mgA", "mqA"), e("xBg", "xBq"), e("xCg", "xCq"), e("xBg", "xBq"), e("mgE", "mqE")], F: [e("xIg", "xIq"), e("xIIg", "xIIq"), e("xIIg", "xIIq"), e("xIg", "xIq")]},
      cols: [0, 1, 2, 3].flatMap(i => [1, 2].map(j => [ax[i], ay[j]])), waende: [[ax[4], 0, ax[4], ay[3], 1]], unterzuege: [[0, 0, ax[4], 0], [0, ay[3], ax[4], ay[3]]], hs: c.hs,
      marks: {xx: [[c.lx, ay[2], c.yG3e], [c.lx, (ay[1] + ay[2]) / 2, c.yGIIe], [1.5 * c.lx, (ay[1] + ay[2]) / 2, c.yFIIe]],
              yy: [[c.lx, ay[2], c.xGBe], [0.4 * c.lx, ay[2], c.xGIe], [0.4 * c.lx, (ay[1] + ay[2]) / 2, c.xFIe]]}};
  }
  if (sys === "flachdecke3"){
    const ax = [0, c.lx, 2 * c.lx], ay = [0, c.ly, 2 * c.ly];
    return {x0: -c.lu, x1: 2 * c.lx, y0: -c.lu, y1: 2 * c.ly + c.lu, ax, ay, labX: ["1", "2", "3"], labY: ["a", "b", "c"],
      linY: {P: ay, S: [c.mya, c.myb, c.mya], F: [c.myI, c.myI], ka: c.lu, ke: c.lu},
      linX: {P: ax, S: [c.mx1, c.mx2, 0], F: [c.mxI, c.mxII], ka: c.lu, ke: 0},
      cols: [0, 1].flatMap(i => [0, 1, 2].map(j => [ax[i], ay[j]])), waende: [[ax[2], -c.lu, ax[2], 2 * c.ly + c.lu, 1]], unterzuege: [], hs: 3,
      marks: {xx: [[c.lx, c.ly, c.syGb], [c.lx, 0.5 * c.ly, c.syGI], [0.5 * c.lx, 0.5 * c.ly, c.syFI]],
              yy: [[c.lx, c.ly, c.sxG2], [1.5 * c.lx, c.ly, c.sxGII], [1.5 * c.lx, 0.5 * c.ly, c.sxFII]]}};
  }
  /* Finckh: 4 × 3 Felder, Momente der Ersatzträger auf die Streifenbreite bezogen */
  const ax = [0, 1, 2, 3, 4].map(i => i * c.lx), ay = [0, 1, 2, 3].map(j => j * c.ly);
  return {x0: 0, x1: 4 * c.lx, y0: 0, y1: 3 * c.ly, ax, ay, labX: ["1", "2", "3", "4", "5"], labY: ["A", "B", "C", "D"],
    linY: {P: ay, S: [c.MR1, c.MBa, c.MBa, c.MR1].map(v => v / c.lx), F: [c.M1a, c.M2a, c.M1a].map(v => v / c.lx)},
    linX: {P: ax, S: [c.MR2, c.MBb, c.MCb, c.MBb, c.MR2].map(v => v / c.ly), F: [c.M1b, c.M2b, c.M2b, c.M1b].map(v => v / c.ly)},
    cols: ax.flatMap(x => ay.map(y => [x, y])), waende: [], unterzuege: [], hs: c.hs,
    marks: {xx: [[c.lx, c.ly, c.mSG1], [c.lx, 0.42 * c.ly, c.mFG1], [1.5 * c.lx, 0.42 * c.ly, c.mFF1]],
            yy: [[c.lx, c.ly, c.mSG2], [0.4 * c.lx, c.ly, c.mFG2], [0.4 * c.lx, 1.5 * c.ly, c.mFF2]]}};
}
function fdLinieAbs(L){   /* m(t) längs der Achsen P mit Kragarmen ka/ke (Kragmoment quadratisch zum freien Ende) */
  const P = L.P, n = P.length - 1, inner = fdLinie(L.S, L.F), ka = L.ka || 0, ke = L.ke || 0;
  return t => {
    if (t <= P[0]) return ka > 0 ? L.S[0] * Math.pow(Math.max(0, t - (P[0] - ka)) / ka, 2) : L.S[0];
    if (t >= P[n]) return ke > 0 ? L.S[n] * Math.pow(Math.max(0, P[n] + ke - t) / ke, 2) : L.S[n];
    let i = 0; while (i < n - 1 && t > P[i + 1]) i++;
    return inner(i + (t - P[i]) / (P[i + 1] - P[i]));
  };
}
function fdU(t, A){   /* Abstand zur nächsten Achse, bezogen auf die angrenzende Feldbreite */
  let i = 0; while (i < A.length - 2 && t > A[i + 1]) i++;
  const w = A[i + 1] - A[i], d = Math.min(...A.map(a => Math.abs(t - a)));
  return Math.min(0.5, d / w);
}
function fdFeld(c, art, G = fdGeo(c)){
  /* art "xx": Ersatzträger in y, quer über x verteilt; "yy": Ersatzträger in x, quer über y. Rückgabe m(x, y) in kNm/m */
  const ly = fdLinieAbs(G.linY), lx = fdLinieAbs(G.linX);
  return (x, y) => {
    x = Math.min(G.x1, Math.max(G.x0, x)); y = Math.min(G.y1, Math.max(G.y0, y));
    if (art === "xx"){ const M = ly(y); return fdQuer(fdU(x, G.ax), M < 0) * M; }
    const M = lx(x); return fdQuer(fdU(y, G.ay), M < 0) * M;
  };
}
function fd3d(el, sys){
  const cv = el.querySelector("canvas"), tip = el.querySelector(".fd3-tip"), g = cv.getContext("2d");
  const st = {yaw: -0.65, pitch: 0.62, zoom: 1, art: "xx", ctx: null, polys: [], werte: true};
  const farbe = () => { const cs = getComputedStyle(el); return {neg: cs.getPropertyValue("--bad").trim() || "#b4372e", pos: cs.getPropertyValue("--link").trim() || "#1d5ea8",
    ink: cs.getPropertyValue("--ink").trim() || "#172025", line: cs.getPropertyValue("--line").trim() || "#c9cecc", muted: cs.getPropertyValue("--muted").trim() || "#56625f",
    xx: cs.getPropertyValue("--link").trim() || "#1d5ea8", yy: cs.getPropertyValue("--accent").trim() || "#e2a90a", bg: cs.getPropertyValue("--surface").trim() || "#fff"}; };
  const rgb = h => { h = h.replace("#", ""); if (h.length === 3) h = [...h].map(x => x + x).join(""); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); };
  function zeichnen(){
    const c = st.ctx; if (!c) return;
    const dpr = window.devicePixelRatio || 1, W = cv.clientWidth, H = Math.round(W * (W < 520 ? 0.95 : 0.62));
    cv.style.height = H + "px"; cv.width = W * dpr; cv.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0);
    const F = farbe(); g.clearRect(0, 0, W, H);
    const G = fdGeo(c, sys), Bx = G.x1 - G.x0, By = G.y1 - G.y0, beide = st.art === "beide", arten = beide ? ["xx", "yy"] : [st.art];
    const NX = 80, NY = 60, netz = {};
    for (const art of arten){ const m = fdFeld(c, art, G), w = [];
      for (let j = 0; j <= NY; j++){ const r = []; for (let i = 0; i <= NX; i++) r.push(m(G.x0 + i / NX * Bx, G.y0 + j / NY * By)); w.push(r); }
      netz[art] = w; }
    const mmax = Math.max(1e-9, ...Object.values(netz).flat(2).map(Math.abs));
    const hz = 0.32 * Math.max(Bx, By) / mmax;            /* Überhöhung: größtes |m| = 32 % der Deckenlänge */
    const cy = Math.cos(st.yaw), sy = Math.sin(st.yaw), cp = Math.cos(st.pitch), sp = Math.sin(st.pitch);
    const sk = st.zoom * Math.min(W, H * 1.5) / (1.4 * Math.hypot(Bx, By));
    const Q = (x, y, z) => { x -= (G.x0 + G.x1) / 2; y -= (G.y0 + G.y1) / 2;
      const xr = x * cy - y * sy, yr = x * sy + y * cy;       /* Drehung um die Hochachse */
      return [W / 2 + xr * sk, H * 0.55 - (z * cp + yr * sp) * sk, yr * cp - z * sp]; };   /* Neigung; 3. Wert = Tiefe */
    const polys = [];
    /* Momentenfläche: negativ (Zug oben) nach oben, positiv nach unten wie im Momentenverlauf */
    for (const art of arten) for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++){
      const werte = netz[art], xs = [G.x0 + i / NX * Bx, G.x0 + (i + 1) / NX * Bx], ys = [G.y0 + j / NY * By, G.y0 + (j + 1) / NY * By];
      const v = [werte[j][i], werte[j][i + 1], werte[j + 1][i + 1], werte[j + 1][i]], vm = (v[0] + v[1] + v[2] + v[3]) / 4;
      const pts = [Q(xs[0], ys[0], -v[0] * hz), Q(xs[1], ys[0], -v[1] * hz), Q(xs[1], ys[1], -v[2] * hz), Q(xs[0], ys[1], -v[3] * hz)];
      polys.push({pts, d: pts.reduce((s, p) => s + p[2], 0) / 4, v: vm, art, x: (xs[0] + xs[1]) / 2, y: (ys[0] + ys[1]) / 2});
    }
    polys.sort((a, b) => b.d - a.d);   /* hinten zuerst */
    /* Deckenplatte, Achsen, Stützen, Wände und Unterzüge */
    const pl = [Q(G.x0, G.y0, 0), Q(G.x1, G.y0, 0), Q(G.x1, G.y1, 0), Q(G.x0, G.y1, 0)];
    g.beginPath(); pl.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath();
    g.fillStyle = `rgba(${rgb(F.muted).join(",")},0.10)`; g.fill(); g.strokeStyle = F.line; g.lineWidth = 1; g.stroke();
    g.setLineDash([5, 4]); g.strokeStyle = F.line;
    for (const x of G.ax){ const a = Q(x, G.y0, 0), b = Q(x, G.y1, 0); g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.stroke(); }
    for (const y of G.ay){ const a = Q(G.x0, y, 0), b = Q(G.x1, y, 0); g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.stroke(); }
    g.setLineDash([]);
    const hS = Math.min(G.hs || 3, 0.18 * Math.max(Bx, By));
    const flaeche = ([xa, ya, xb, yb], tief) => { const q = [Q(xa, ya, 0), Q(xb, yb, 0), Q(xb, yb, -tief), Q(xa, ya, -tief)];
      g.beginPath(); q.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath();
      g.fillStyle = `rgba(${rgb(F.muted).join(",")},0.22)`; g.fill(); g.strokeStyle = F.muted; g.lineWidth = 1.2; g.stroke(); };
    G.waende.forEach(w => flaeche(w, hS)); G.unterzuege.forEach(u => flaeche(u, 0.22 * hS));
    for (const [x, y] of G.cols){ const a = Q(x, y, 0), b = Q(x, y, -hS);
      g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.strokeStyle = F.muted; g.lineWidth = 3; g.stroke(); }
    g.lineWidth = 1;
    const neg = rgb(F.neg), pos = rgb(F.pos), RX = rgb(F.xx), RY = rgb(F.yy);
    for (const p of polys){
      const a = Math.min(1, Math.abs(p.v) / mmax), col = beide ? (p.art === "xx" ? RX : RY) : p.v < 0 ? neg : pos;
      g.beginPath(); p.pts.forEach((q, i) => i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1])); g.closePath();
      g.fillStyle = `rgba(${col.join(",")},${(beide ? 0.18 + 0.5 * a : 0.25 + 0.6 * a).toFixed(3)})`; g.fill();
      g.strokeStyle = `rgba(${col.join(",")},${beide ? 0.3 : 0.35})`; g.stroke();
    }
    if (beide){   /* Legende */
      g.font = "12px " + (getComputedStyle(el).getPropertyValue("--ui") || "sans-serif"); g.textAlign = "left";
      [["m_xx · Y-Richtung", RX], ["m_yy · X-Richtung", RY]].forEach(([t, col], k) => {
        g.fillStyle = `rgba(${col.join(",")},0.8)`; g.fillRect(12, 12 + k * 20, 14, 14); g.fillStyle = F.ink; g.fillText(t, 32, 24 + k * 20); });
      g.fillStyle = F.muted; g.fillText("oben: Stützmoment · unten: Feldmoment", 12, 66);
    }
    /* Achsbeschriftung */
    g.fillStyle = F.ink; g.font = "12px " + (getComputedStyle(el).getPropertyValue("--mono") || "monospace"); g.textAlign = "center";
    G.ax.forEach((x, i) => { const p = Q(x, G.y0 - 0.06 * By, 0); g.fillText(G.labX[i], p[0], p[1]); });
    G.ay.forEach((y, j) => { const p = Q(G.x0 - 0.05 * Bx, y, 0); g.fillText(G.labY[j], p[0], p[1]); });
    /* Werte an markanten Punkten */
    if (st.werte){
      const MX = G.marks.xx.map(m => [...m, "xx"]), MY = G.marks.yy.map(m => [...m, "yy"]);
      const mark = beide ? [...MX, ...MY] : st.art === "xx" ? MX : MY;
      g.textAlign = "center";
      g.font = "bold 12px " + (getComputedStyle(el).getPropertyValue("--mono") || "monospace");
      for (const [x, y, v, art] of mark){ if (!Number.isFinite(v)) continue; const p = Q(x, y, -fdFeld(c, art, G)(x, y) * hz); const t = fmt(v, 1);
        const w = g.measureText(t).width + 8; g.fillStyle = F.bg; g.globalAlpha = 0.85; g.fillRect(p[0] - w / 2, p[1] - 19, w, 16); g.globalAlpha = 1;
        g.fillStyle = beide ? (art === "xx" ? F.xx : F.yy) : v < 0 ? F.neg : F.pos; g.fillText(t, p[0], p[1] - 7); }
    }
    st.polys = polys;
  }
  /* Bedienung: ziehen = drehen, Rad / zwei Finger = zoomen, Zeiger = Wert anzeigen */
  let zieh = null; const ptr = new Map();
  cv.addEventListener("pointerdown", e => { cv.setPointerCapture(e.pointerId); ptr.set(e.pointerId, [e.clientX, e.clientY]); zieh = {x: e.clientX, y: e.clientY, yaw: st.yaw, pitch: st.pitch, d: null, zoom: st.zoom}; tip.hidden = true; });
  cv.addEventListener("pointermove", e => {
    if (ptr.has(e.pointerId)) ptr.set(e.pointerId, [e.clientX, e.clientY]);
    if (zieh && ptr.size === 2){ const [a, b] = [...ptr.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]);
      if (zieh.d === null) zieh.d = d; st.zoom = Math.min(3, Math.max(0.5, zieh.zoom * d / zieh.d)); zeichnen(); return; }
    if (zieh && ptr.size === 1){ st.yaw = zieh.yaw + (e.clientX - zieh.x) * 0.008; st.pitch = Math.min(1.45, Math.max(0.05, zieh.pitch + (e.clientY - zieh.y) * 0.006)); zeichnen(); return; }
    zeige(e);
  });
  const ende = e => { ptr.delete(e.pointerId); if (!ptr.size) zieh = null; };
  cv.addEventListener("pointerup", ende); cv.addEventListener("pointercancel", ende);
  cv.addEventListener("pointerleave", () => { tip.hidden = true; });
  cv.addEventListener("wheel", e => { e.preventDefault(); st.zoom = Math.min(3, Math.max(0.5, st.zoom * Math.exp(-e.deltaY * 0.0012))); zeichnen(); }, {passive: false});
  function zeige(e){
    const r = cv.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
    for (let i = st.polys.length - 1; i >= 0; i--){ const p = st.polys[i].pts; let innen = false;
      for (let a = 0, b = 3; a < 4; b = a++) if ((p[a][1] > py) !== (p[b][1] > py) && px < (p[b][0] - p[a][0]) * (py - p[a][1]) / (p[b][1] - p[a][1]) + p[a][0]) innen = !innen;
      if (innen){ const q = st.polys[i];
        const zeile = art => `m<sub>${art}</sub> = <b>${fmt(fdFeld(st.ctx, art, fdGeo(st.ctx, sys))(q.x, q.y), 1)}</b> kNm/m`;
        tip.innerHTML = (st.art === "beide" ? `${zeile("xx")}<br>${zeile("yy")}` : zeile(st.art)) + `<br><span>x = ${fmt(q.x, 2)} m · y = ${fmt(q.y, 2)} m</span>`;
        tip.style.left = Math.min(px + 14, r.width - 170) + "px"; tip.style.top = (py + 14) + "px"; tip.hidden = false; return; } }
    tip.hidden = true;
  }
  el.querySelectorAll("[data-art]").forEach(b => b.onclick = () => { st.art = b.dataset.art; el.querySelectorAll("[data-art]").forEach(x => x.classList.toggle("on", x === b)); zeichnen(); });
  el.querySelector(".fd3-reset").onclick = () => { st.yaw = -0.65; st.pitch = 0.62; st.zoom = 1; zeichnen(); };
  el.querySelector(".fd3-werte").onchange = e => { st.werte = e.target.checked; zeichnen(); };
  if (window.ResizeObserver) new ResizeObserver(() => zeichnen()).observe(cv);
  return {update(ctx){ st.ctx = ctx; zeichnen(); }};
}
function fd3dHtml(){
  return `<figure class="bb-sys fd3" id="bb-3d"><h4 class="bb-ab">3D-Modell der Momentenflächen</h4>
    <div class="fd3-bar"><div class="seg" role="group" aria-label="Momentenrichtung"><button type="button" data-art="xx" class="on">m<sub>xx</sub> · Y-Richtung</button><button type="button" data-art="yy">m<sub>yy</sub> · X-Richtung</button><button type="button" data-art="beide">Überlagert</button></div>
      <label class="bb-chk"><input type="checkbox" class="fd3-werte" checked> Werte</label><button type="button" class="btn ghost fd3-reset">Ansicht zurücksetzen</button></div>
    <div class="fd3-wrap"><canvas aria-label="3D-Momentenfläche der Flachdecke, mit der Maus drehbar"></canvas><div class="fd3-tip" hidden></div></div>
    <figcaption class="bb-fest">Ziehen zum Drehen, Mausrad oder zwei Finger zum Zoomen, Zeiger auf die Fläche für den Wert. Stützmomente (rot) nach oben, Feldmomente (blau) nach unten; beim Überlagern zeigt die Farbe die Richtung (blau: m_xx, gelb: m_yy); Verlauf je Feld schematisch als Parabel zwischen den Stützmomenten, quer verteilt auf Gurt- und Feldstreifen.</figcaption></figure>`;
}

/* Durchstanzen (Finckh 7.5, sinngemäß): Lasteinzugsfläche mit 16 Sektoren, Rundschnitt und Ausmitte; Schnitt durch Stütze und Platte */
function svgDurchstanzen(c, chg){
  const k = id => chg(id) ? "chg" : "";
  const A = BUCHFN.sektoren(c.xl, c.xr, c.yo, c.yu), Amax = Math.max(...A);
  let s = BB_DEFS;
  /* Grundriss */
  const sk = Math.min(360 / c.Lx, 250 / c.Ly), ox = 50 + c.xl * sk, oy = 58 + c.yo * sk;
  const P = (x, y) => [ox + x * sk, oy - y * sk];                   /* x nach rechts, y nach oben (Achse A oben) */
  s += bbU(24, 24, "Lasteinzugsfläche S-B-2");
  const ecken = [[c.xr, 0], [c.xr, c.yo], [0, c.yo], [-c.xl, c.yo], [-c.xl, 0], [-c.xl, -c.yu], [0, -c.yu], [c.xr, -c.yu]];
  /* Sektoren: Strahlen unter k·22,5° bis zum Rand der Fläche */
  const strahl = t => { const dx = Math.cos(t), dy = Math.sin(t), wx = dx > 0 ? c.xr : c.xl, wy = dy > 0 ? c.yo : c.yu;
    const f = Math.min(Math.abs(dx) > 1e-9 ? wx / Math.abs(dx) : 1e9, Math.abs(dy) > 1e-9 ? wy / Math.abs(dy) : 1e9); return [dx * f, dy * f]; };
  const ord = [0, 1, 2, 3, 7, 6, 5, 4, 8, 9, 10, 11, 15, 14, 13, 12];   /* Sektor i (gegen den Uhrzeigersinn ab +x) → Index in A */
  for (let i = 0; i < 16; i++){
    const t1 = i * Math.PI / 8, t2 = (i + 1) * Math.PI / 8, p1 = strahl(t1), p2 = strahl(t2);
    const pts = [[0, 0], p1];
    ecken.forEach(e => { const w = Math.atan2(e[1], e[0]); const ww = w < 0 ? w + 2 * Math.PI : w; if (ww > t1 + 1e-9 && ww < t2 - 1e-9) pts.push(e); });
    pts.push(p2);
    const Ai = A[ord[i]], an = Ai / Amax, max = Math.abs(Ai - Amax) < 1e-9;
    s += `<polygon points="${pts.map(q => P(...q).map(v => v.toFixed(1)).join(",")).join(" ")}" class="sg ${max ? "neg" : "pos"}" opacity="${(0.25 + 0.6 * an).toFixed(2)}"/>`;
    const tm = (t1 + t2) / 2, pm = strahl(tm), [lx, ly] = P(pm[0] * 0.62, pm[1] * 0.62);
    s += `<text x="${lx.toFixed(1)}" y="${(ly + 4).toFixed(1)}" text-anchor="middle" class="dl" style="font-size:10.5px${max ? ";font-weight:700" : ""}">${fmt(Ai, 2)}</text>`;
  }
  const [rx0, ry0] = P(-c.xl, c.yo);
  s += `<rect x="${rx0}" y="${ry0}" width="${c.Lx * sk}" height="${c.Ly * sk}" fill="none" stroke="var(--bad)" stroke-width="1.6" stroke-dasharray="7 4"/>`;
  s += `<text x="${rx0 + 4}" y="${ry0 - 6}" class="dl" fill="var(--bad)">Lastscheide V = 0</text>`;
  /* Rundschnitt u1 und Stütze */
  const r2 = 2 * c.d, [ux, uy] = P(-c.a / 2 - r2, c.b / 2 + r2);
  s += `<rect x="${ux}" y="${uy}" width="${(c.a + 2 * r2) * sk}" height="${(c.b + 2 * r2) * sk}" rx="${r2 * sk}" fill="none" stroke="var(--accent)" stroke-width="2.4"/>`;
  const [sx, sy] = P(-c.a / 2, c.b / 2);
  s += `<rect x="${sx}" y="${sy}" width="${c.a * sk}" height="${c.b * sk}" fill="currentColor" class="${k("a") || k("b")}"/>`;
  const [ulx, uly] = P(c.a / 2 + r2 * 0.7, c.b / 2 + r2 * 0.7);
  s += `<text x="${ulx + 4}" y="${uly - 4}" class="lbl2" fill="var(--accent)">u<tspan class="ix" dy="4">1</tspan></text>`;
  /* Ausmitte zum Schwerpunkt */
  const gx = (c.xr - c.xl) / 2, gy = (c.yo - c.yu) / 2, [cx0, cy0] = P(0, 0), [gx1, gy1] = P(gx, gy);
  s += `<line class="dim" x1="${cx0}" y1="${cy0}" x2="${gx1}" y2="${gy1}" stroke-width="1.6" marker-end="url(#bb-pf)"/>`;
  s += `<circle cx="${gx1}" cy="${gy1}" r="4" fill="var(--good)"/><text x="${gx1 - 7}" y="${gy1 + 4}" text-anchor="end" class="lbl2" fill="var(--good)" style="font-weight:700">S</text>`;
  /* Maßketten */
  const [bx0, by0] = P(-c.xl, -c.yu), [bx1] = P(0, 0), [bx2] = P(c.xr, 0);
  s += bbKette([bx0, bx1, bx2], by0 + 20, [fmt(c.xl, 3), fmt(c.xr, 3)], true, [k("lx"), k("lx")]);
  const [, yy0] = P(0, c.yo), [, yy1] = P(0, 0), [, yy2] = P(0, -c.yu), [rx1] = P(c.xr, 0);
  s += bbKette([yy0, yy1, yy2], rx1 + 20, [fmt(c.yo, 2), fmt(c.yu, 2)], false, [k("ly"), k("ly")]);

  /* Schnitt durch Stütze und Platte */
  const x0 = 500, w = 200, sc = Math.min(110 / (c.a / 2 + 2.6 * c.d), 300), yP = 110, hh = c.h * sc, cxs = x0 + w / 2;
  s += bbU(704, 24, "Schnitt", "end");
  s += `<rect class="conc" x="${x0}" y="${yP}" width="${w}" height="${hh}"/><rect class="hatchd" x="${x0}" y="${yP}" width="${w}" height="${hh}"/>`;
  const aw = c.a * sc;
  s += `<rect class="conc" x="${cxs - aw / 2}" y="${yP + hh - 1}" width="${aw}" height="70"/><rect class="hatchd" x="${cxs - aw / 2}" y="${yP + hh - 1}" width="${aw}" height="70"/>`;
  const dd = c.d * sc, yS = yP + hh - dd / 2;                         /* Rundschnitt auf halber Nutzhöhe, 2d vom Stützenrand */
  for (const sg of [-1, 1]){
    const xe = cxs + sg * aw / 2, xr = xe + sg * 2 * dd;
    s += `<line x1="${xe}" y1="${yP + hh}" x2="${xe + sg * 2 * dd * 1.0}" y2="${yP + hh - dd}" stroke="var(--bad)" stroke-width="1.6" stroke-dasharray="6 3"/>`;
    s += `<circle cx="${xr}" cy="${yS}" r="4" fill="var(--accent)"/>`;
  }
  s += `<line x1="${x0 + 6}" y1="${yP + hh - dd}" x2="${x0 + w - 6}" y2="${yP + hh - dd}" stroke="var(--link)" stroke-width="2"/>`;
  s += bbKette([cxs + aw / 2, cxs + aw / 2 + 2 * dd], yP - 14, ["2d"], true);
  s += bbKette([yP + hh - dd, yP + hh], x0 + w + 14, [bbCm(c.d)], false);
  s += bbKette([cxs - aw / 2, cxs + aw / 2], yP + hh + 86, [bbCm(c.a)], true, [k("a")]);
  s += `<text x="${x0}" y="${yP + hh + 120}" class="dl">Rundschnitt u<tspan class="ix" dy="3">1</tspan><tspan dy="-3"> in 2d (gelb)</tspan></text>`;

  /* Vorgaben */
  s += `<g transform="translate(0 360)">`;
  const t = (y, txt, cls = "") => `<text x="24" y="${y}" class="in2 ${cls}">${txt}</text>`;
  s += t(20, `${esc(c.beton)}, ${esc(c.xk)} · h = ${fmt(c.h * 100, 0)} cm`, k("beton") || k("xk") || k("h"));
  s += t(44, `Stütze a/b = ${fmt(c.a * 100, 0)}/${fmt(c.b * 100, 0)} cm`, k("a") || k("b"));
  s += t(68, `Raster l<tspan class="ix" dy="4">x</tspan><tspan dy="-4"> = ${fmt(c.lx, 2)} m, l</tspan><tspan class="ix" dy="4">y</tspan><tspan dy="-4"> = ${fmt(c.ly, 2)} m</tspan>`, k("lx") || k("ly"));
  s += t(92, `g<tspan class="ix" dy="4">k2</tspan><tspan dy="-4"> = ${fmt(c.gk2, 2)}, q</tspan><tspan class="ix" dy="4">k</tspan><tspan dy="-4"> = ${fmt(c.qk, 2)} kN/m²</tspan>`, k("gk2") || k("qk"));
  s += t(116, `a<tspan class="ix" dy="4">s</tspan><tspan dy="-4"> = ${fmt(c.asl, 1)} cm²/m (oben, kreuzweise)</tspan>`, k("asl"));
  s += `<text x="400" y="20" class="in2 gr">e<tspan class="ix" dy="4">d</tspan><tspan dy="-4"> = ${fmt(c.ed, 2)} kN/m²</tspan></text>
    <text x="400" y="44" class="in2 gr">V<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.VEd, 0)} kN</tspan></text>
    <text x="400" y="68" class="in2 gr">u<tspan class="ix" dy="4">1</tspan><tspan dy="-4"> = ${fmt(c.u1, 2)} m, d = ${fmt(c.dcm, 1)} cm</tspan></text>
    <text x="400" y="92" class="in2 gr">β = ${fmt(c.beta, 3)} · v<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.vEd, 3)} MN/m²</tspan></text>
    <text x="400" y="116" class="in2 ${c.vEd <= c.vRc ? "gr" : ""}" ${c.vEd <= c.vRc ? "" : 'fill="var(--bad)"'}>v<tspan class="ix" dy="4">Rd,c</tspan><tspan dy="-4"> = ${fmt(c.vRc, 3)} MN/m² ${c.vEd <= c.vRc ? "✓" : "✗"}</tspan></text>`;
  s += `<text x="24" y="160" class="dl">Sektorflächen A<tspan class="ix" dy="3">i</tspan><tspan dy="-3"> in m², größte rot · gelb: Rundschnitt u</tspan><tspan class="ix" dy="3">1</tspan></text><text x="24" y="180" class="dl">S: Schwerpunkt der Lasteinzugsfläche, Pfeil = Ausmitte e</text>`;
  return s + `</g>`;
}
/* Abb. 2: bezogene Sektorbeanspruchung und Vergleich der β-Verfahren */
function dsSchnitt(c){
  const A = BUCHFN.sektoren(c.xl, c.xr, c.yo, c.yu), ALE = c.Lx * c.Ly, r = A.map(x => 16 * x / ALE), mx = Math.max(...r, c.beta, 1.2);
  let s = `<text x="14" y="20" class="ttl-u">Sektoren: v<tspan class="ix" dy="3">Ed,i</tspan><tspan dy="-3"> / v</tspan><tspan class="ix" dy="3">Ed,m</tspan></text>`;
  const x0 = 30, y0 = 180, H = 140, bw = 22, hz = v => v / mx * H;
  r.forEach((v, i) => { const max = Math.abs(v - Math.max(...r)) < 1e-9;
    s += `<rect class="sg ${max ? "neg" : "pos"}" x="${x0 + i * (bw + 3)}" y="${y0 - hz(v)}" width="${bw}" height="${hz(v)}"/>`;
    if (max) s += `<text x="${x0 + i * (bw + 3) + bw / 2}" y="${y0 - hz(v) - 4}" text-anchor="middle" class="sgv neg">${fmt(v, 2)}</text>`;
    if (i % 4 === 0) s += `<text x="${x0 + i * (bw + 3) + 2 * bw}" y="${y0 + 16}" text-anchor="middle" class="dl">Q${i / 4 + 1}</text>`; });
  s += `<line class="bb-gnd" x1="${x0 - 4}" y1="${y0}" x2="${x0 + 16 * (bw + 3)}" y2="${y0}"/>`;
  s += `<line class="dim" x1="${x0 - 4}" y1="${y0 - hz(1)}" x2="${x0 + 16 * (bw + 3)}" y2="${y0 - hz(1)}" stroke-dasharray="4 3"/><text x="${x0 + 16 * (bw + 3) + 4}" y="${y0 - hz(1) + 4}" class="dl">1,0</text>`;
  /* β-Vergleich */
  const x2 = 490;
  s += `<text x="${x2}" y="20" class="ttl-u">Lasterhöhungsfaktor β</text>`;
  const kOk = c.v >= 0.8 - 1e-9 && c.v <= 1.25 + 1e-9;
  [["konstant", 1.1, kOk], ["Sektoren", c.bS, true], ["genauer", c.beta, true]].forEach(([n, v, ok], i) => {
    const x = x2 + 10 + i * 70;
    s += `<rect class="sg ${i === 2 ? "neg" : "pos"}" x="${x}" y="${y0 - hz(v)}" width="44" height="${hz(v)}" ${ok ? "" : 'opacity="0.3"'}/>`
      + `<text x="${x + 22}" y="${y0 - hz(v) - 5}" text-anchor="middle" class="sgv ${i === 2 ? "neg" : "pos"}">${fmt(v, 2)}${ok ? "" : " ✗"}</text>`
      + `<text x="${x + 22}" y="${y0 + 16}" text-anchor="middle" class="dl">${n}</text>`;
  });
  s += `<line class="bb-gnd" x1="${x2}" y1="${y0}" x2="${x2 + 214}" y2="${y0}"/>`;
  return s;
}
/* Bewehrungsskizze: Schnitt über der Stütze mit oberer Bewehrung und Kollapsbewehrung */
function bewDurchstanz(c){
  const breite = c.a + 6 * c.d, L = breite + 1.0, sk = 560 / L, x0 = 360 - L * sk / 2, y0 = 70, hh = c.h * sk, cx = 360;
  let s = BB_DEFS;
  s += `<rect class="conc" x="${x0}" y="${y0}" width="${L * sk}" height="${hh}"/><rect class="hatchd" x="${x0}" y="${y0}" width="${L * sk}" height="${hh}"/>`;
  s += `<rect class="conc" x="${cx - c.a * sk / 2}" y="${y0 + hh - 1}" width="${c.a * sk}" height="120"/><rect class="hatchd" x="${cx - c.a * sk / 2}" y="${y0 + hh - 1}" width="${c.a * sk}" height="120"/>`;
  const cs = c.cnom / 1000 * sk, r = Math.max(2.6, 0.008 * sk), sp = (c.sG || 10) / 100 * sk;
  /* obere Lage: Stäbe im Schnitt (Punkte) und durchlaufender Stab */
  const yo = y0 + cs + r, yo2 = yo + 2 * r + 1;
  s += `<line x1="${x0 + 6}" y1="${yo}" x2="${x0 + L * sk - 6}" y2="${yo}" stroke="var(--bad)" stroke-width="${2 * r * 0.8}"/>`;
  for (let x = cx - breite * sk / 2; x <= cx + breite * sk / 2 + 1e-6; x += sp) s += `<circle cx="${x}" cy="${yo2}" r="${r}" fill="var(--bad)"/>`;
  s += `<text x="${cx}" y="${y0 - 34}" text-anchor="middle" class="lbl2" fill="var(--bad)">oben Ø16/${fmt(c.sG || 10, 1)} kreuzweise (${fmt(c.asG, 1)} cm²/m)</text>`;
  s += bbKette([cx - breite * sk / 2, cx + breite * sk / 2], y0 - 14, [`b = a + 6d = ${fmt(breite * 100, 0)} cm`], true);
  /* Kollapsbewehrung unten durch die Stütze */
  const yu = y0 + hh - cs - r;
  s += `<line x1="${cx - (c.a / 2 + 2.2 * c.d) * sk}" y1="${yu}" x2="${cx + (c.a / 2 + 2.2 * c.d) * sk}" y2="${yu}" stroke="var(--link)" stroke-width="${2 * r * 0.8}"/>`;
  s += `<text x="${cx + c.a * sk / 2 + 14}" y="${y0 + hh + 30}" class="lbl2" fill="var(--link)">unten: Kollapsbewehrung ${c.nK} Ø16 je Richtung durch die Stütze</text>`;
  /* Bruchkegel */
  for (const sg of [-1, 1]){ const xe = cx + sg * c.a * sk / 2;
    s += `<line x1="${xe}" y1="${y0 + hh}" x2="${xe + sg * 2 * c.d * sk}" y2="${y0 + hh - c.d * sk}" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="5 3"/>`; }
  s += bbKette([y0, y0 + hh], x0 - 12, [bbCm(c.h)], false);
  return {svg: s, cap: `Schnitt über der Innenstütze S-B-2 – obere Lage und Kollapsbewehrung`};
}

/* Bewehrungsskizze Durchstanzen mit Bügeln bzw. Dübelleisten: Schnitt durch Platte und Stütze, Reihen maßstäblich (Dicke überhöht) */
function bewStanz(c, art){
  const ecke = art === "ecke", duebel = art === "duebel", d = c.d, n = Math.max(1, Math.min(8, c.n || 0));
  const cw = c.c ?? c.a ?? c.D ?? 0.3, rand = ecke ? (c.A ?? 0.2) : 0;
  const s0 = duebel ? (c.s0cm ?? 50 * d) / 100 : (c.s0 ?? 0.5 * d), sr = duebel ? (c.srcm ?? 75 * d) / 100 : (c.sr ?? 0.75 * d);
  const reihen = [...Array(n)].map((_, i) => c["r" + (i + 1)] ?? s0 + i * sr);
  const reach = Math.max(c.rout || 0, reihen[n - 1] + 1.5 * d) + 0.25;
  const L = ecke ? rand + cw + reach : cw + 2 * reach, sk = 640 / L, x0 = 40, y0 = 78;
  const ev = Math.max(1, 96 / (c.h * sk)), hh = c.h * sk * ev, X = x => x0 + x * sk;
  const xs = ecke ? rand : (L - cw) / 2, xe = xs + cw;                   /* Stützenränder in m ab linkem Rand */
  let s = BB_DEFS;
  s += `<rect class="conc" x="${X(0)}" y="${y0}" width="${L * sk}" height="${hh}"/><rect class="hatchd" x="${X(0)}" y="${y0}" width="${L * sk}" height="${hh}"/>`;
  s += `<rect class="conc" x="${X(xs)}" y="${y0 + hh - 1}" width="${cw * sk}" height="70"/><rect class="hatchd" x="${X(xs)}" y="${y0 + hh - 1}" width="${cw * sk}" height="70"/>`;
  if (ecke) s += `<line x1="${X(0)}" y1="${y0 - 6}" x2="${X(0)}" y2="${y0 + hh + 6}" stroke="currentColor" stroke-width="2.5"/><text x="${X(0) + 4}" y="${y0 - 10}" class="dl">Plattenrand</text>`;
  const cv = 0.035 * sk * ev, yo = y0 + cv + 3, yu = y0 + hh - cv - 3;
  /* obere und untere Lage */
  s += `<line x1="${X(0) + 5}" y1="${yo}" x2="${X(L) - 5}" y2="${yo}" stroke="var(--bad)" stroke-width="3"/>`;
  for (let x = X(0) + 10; x < X(L) - 6; x += 12) s += `<circle cx="${x}" cy="${yo + 5}" r="2.4" fill="var(--bad)"/>`;
  s += `<line x1="${X(0) + 5}" y1="${yu}" x2="${X(L) - 5}" y2="${yu}" stroke="var(--link)" stroke-width="2"/>`;
  const oben = c.asx ? `a<tspan class="ix" dy="3">s,x</tspan><tspan dy="-3"> = ${fmt(c.asx, 1)} / a</tspan><tspan class="ix" dy="3">s,y</tspan><tspan dy="-3"> = ${fmt(c.asy, 1)} cm²/m</tspan>`
    : c.rho ? `ρ<tspan class="ix" dy="3">l</tspan><tspan dy="-3"> = ${fmt(c.rho * 100, 2)} %</tspan>` : "";
  s += `<text x="${X(L)}" y="${y0 - 40}" text-anchor="end" class="lbl2" fill="var(--bad)">oben: Biegebewehrung kreuzweise${oben ? " · " : ""}${oben}</text>`;
  /* Reihen */
  const seiten = ecke ? [1] : [-1, 1], ref = sg => sg < 0 ? xs : xe;
  const ink = duebel ? "var(--accent)" : "var(--good)";
  for (const sg of seiten){
    const pos = reihen.map(r => ref(sg) + sg * r);
    pos.forEach((x, i) => {
      if (duebel){ s += `<line x1="${X(x)}" y1="${yo + 3}" x2="${X(x)}" y2="${yu}" stroke="${ink}" stroke-width="3"/><rect x="${X(x) - 5}" y="${yo}" width="10" height="4" fill="${ink}"/>`; }
      else s += `<rect x="${X(x) - 3}" y="${yo - 3}" width="6" height="${yu - yo + 6}" fill="none" stroke="${ink}" stroke-width="2.2"/>`;
      if (sg > 0) s += `<text x="${X(x)}" y="${y0 - 8}" text-anchor="middle" class="dl" fill="${ink}">${i + 1}</text>`;
    });
    if (duebel){ const a = Math.min(...pos), b = Math.max(...pos); s += `<line x1="${X(a) - 8}" y1="${yu + 3}" x2="${X(b) + 8}" y2="${yu + 3}" stroke="${ink}" stroke-width="5"/>`; }
    /* u1 und u_out */
    const xu1 = ref(sg) + sg * 2 * d, xo = ref(sg) + sg * (c.rout || 0);
    s += `<line x1="${X(xu1)}" y1="${y0 - 2}" x2="${X(xu1)}" y2="${y0 + hh + 2}" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="4 3"/>`;
    if (c.rout) s += `<line x1="${X(xo)}" y1="${y0 - 18}" x2="${X(xo)}" y2="${y0 + hh + 30}" stroke="var(--good)" stroke-width="1.8" stroke-dasharray="7 4"/>`;
    if (sg > 0){
      s += `<text x="${X(xu1) + 4}" y="${y0 + hh + 34}" class="dl" fill="var(--accent)">u₁ (2d)</text>`;
      if (c.rout) s += `<text x="${X(xo) + 4}" y="${y0 - 22}" class="dl" fill="var(--good)">u<tspan class="ix" dy="3">out</tspan></text>`;
      const kette = [X(xe), ...pos.map(X)], labs = pos.map((x, i) => fmt((i ? sr : s0) * 100, 1));
      s += bbKette(kette, y0 + hh + 52, labs, true);
    }
    /* Bruchkegel */
    s += `<line x1="${X(ref(sg))}" y1="${y0 + hh}" x2="${X(ref(sg) + sg * 2 * d)}" y2="${y0}" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="5 3"/>`;
  }
  /* Kollapsbewehrung unten durch die Stütze */
  if (c.nK){ const phi = Math.round(Math.sqrt(c.AsKg / c.nK * 400 / Math.PI));
    s += `<line x1="${Math.max(X(0) + 5, X(xs) - 0.6 * sk)}" y1="${yu - 5}" x2="${Math.min(X(L) - 5, X(xe) + 0.6 * sk)}" y2="${yu - 5}" stroke="var(--link)" stroke-width="3.5"/>`;
    s += `<text x="${X(0)}" y="${y0 + hh + 86}" class="lbl2" fill="var(--link)">unten: Kollapsbewehrung ${c.nK} Ø${phi} je Richtung durch die Stütze</text>`; }
  s += bbKette([y0, y0 + hh], X(0) - 12, [bbCm(c.h)], false);
  /* Liste der Reihen */
  const zeile = i => duebel ? "" : `R${i + 1}: ${fmt(c["A" + (i + 1)] ?? 0, 2)} cm²${c["nS" + (i + 1)] ? ` (${c["nS" + (i + 1)]} Schenkel)` : ""}`;
  const txt = duebel ? `${c.nB ?? 8 * (c.nc || 1)} Doppelkopfbolzen Ø${c.dA ?? ""} im Bereich C · ${n} Bolzen je Leiste, 8 Leisten radial`
    : reihen.map((_, i) => zeile(i)).join(" · ");
  s += `<text x="${X(0)}" y="${y0 + hh + 112}" class="lbl2" fill="${ink}">${duebel ? "Dübelleisten: " : "Bügel: "}${txt}</text>`;
  const cap = (duebel ? "Schnitt durch die Innenstütze – Dübelleisten mit Doppelkopfbolzen, Reihen bis vor u_out"
    : ecke ? "Schnitt durch die Eckstütze – Bügelreihen ab 0,5d, Abstand s_r, letzte Reihe höchstens 1,5d vor u_out"
    : "Schnitt durch die Innenstütze – Bügelreihen ab 0,5d, Abstand s_r = 0,75d, letzte Reihe höchstens 1,5d vor u_out") + ". Längen maßstäblich, Plattendicke überhöht; Abstände in cm ab Stützenrand.";
  return {svg: s, cap};
}

/* Durchstanzbewehrung (Finckh 7.7/7.8, Tiefgarage): Grundriss mit Stütze, u1, u_out und Bewehrungsreihen; Schnitt mit Reihen */
function svgStanz(c, chg, art){
  const k = id => chg(id) ? "chg" : "";
  const ecke = art === "ecke", duebel = art === "duebel", d = c.d || 0.25, n = Math.max(2, c.n || 2);
  const s0 = c.s0 || 0.5 * d, sr = c.sr || 0.75 * d, rout = Math.max(c.rout || 1, s0 + (n - 1) * sr + 0.05);
  const rund = ecke, a = ecke ? c.D : (c.a ?? c.c), b = ecke ? c.D : (c.b ?? c.c), A = c.A || 0;
  let s = BB_DEFS;
  /* Grundriss: Maßstab so, dass u_out hineinpasst */
  const R = rout + Math.max(a, b) / 2 + 0.15, W = 440, H = 330;
  const sk = ecke ? Math.min((W - 60) / (R + A + Math.max(a, b) / 2 + 0.1), (H - 50) / (R + A + Math.max(a, b) / 2 + 0.1)) : Math.min(W, H - 20) / (2 * R);
  const cx = ecke ? 40 + (A + a / 2) * sk : 20 + W / 2, cy = ecke ? H - 10 - (A + b / 2) * sk : 30 + (H - 20) / 2;
  s += bbU(24, 24, ecke ? "Grundriss Eckstütze" : "Grundriss Innenstütze");
  /* Kontur im Abstand r um die Stütze (Rechteck mit Viertelkreisen bzw. Kreis); bei der Eckstütze nur der Quadrant zum Deckeninneren */
  const kontur = r => {
    if (rund){ const rr = (a / 2 + r) * sk;
      if (!ecke) return `<circle cx="${cx}" cy="${cy}" r="${rr}"/>`;
      const xr = cx - (a / 2 + A) * sk, yb = cy + (a / 2 + A) * sk;    /* Deckenränder links und unten */
      return `<path d="M${xr} ${cy - rr}H${cx}A${rr} ${rr} 0 0 1 ${cx + rr} ${cy}V${yb}"/>`; }
    const x0 = cx - (a / 2) * sk, x1 = cx + (a / 2) * sk, y0 = cy - (b / 2) * sk, y1 = cy + (b / 2) * sk, q = r * sk;
    return `<path d="M${x0} ${y0 - q}H${x1}A${q} ${q} 0 0 1 ${x1 + q} ${y0}V${y1}A${q} ${q} 0 0 1 ${x1} ${y1 + q}H${x0}A${q} ${q} 0 0 1 ${x0 - q} ${y1}V${y0}A${q} ${q} 0 0 1 ${x0} ${y0 - q}z"/>`;
  };
  if (ecke){ const xr = cx - (a / 2 + A) * sk, yb = cy + (a / 2 + A) * sk;
    s += `<rect x="${xr}" y="36" width="${W + 20 - xr}" height="${yb - 36}" class="conc"/><line class="bb-gnd" x1="${xr}" y1="36" x2="${xr}" y2="${yb}"/><line class="bb-gnd" x1="${xr}" y1="${yb}" x2="${W + 20}" y2="${yb}"/>`;
    s += `<text x="${xr + 4}" y="${yb - 6}" class="dl">Deckenrand</text>`; }
  else s += `<rect x="20" y="30" width="${W}" height="${H - 20}" class="conc"/>`;
  s += `<g fill="none" stroke="var(--good)" stroke-width="2" stroke-dasharray="8 4">${kontur(rout)}</g>`;
  s += `<g fill="none" stroke="var(--accent)" stroke-width="2.4">${kontur(2 * d)}</g>`;
  /* Bewehrungsreihen: Punkte entlang der Konturen (Bügel) bzw. radiale Leisten (Dübel) */
  const pkt = (r, schritt) => {
    let out = "";
    if (rund){ const rr = (a / 2 + r) * sk, t0 = ecke ? -Math.PI / 2 : 0, t1 = ecke ? 0 : 2 * Math.PI, m = Math.max(3, Math.round((t1 - t0) * rr / (schritt * sk)));
      for (let i = 0; i <= m - (ecke ? 0 : 1); i++){ const t = t0 + (t1 - t0) * i / m; out += `<circle cx="${cx + rr * Math.cos(t)}" cy="${cy + rr * Math.sin(t)}" r="2.6"/>`; }
      if (ecke){ const xr = cx - (a / 2 + A) * sk, yb = cy + (a / 2 + A) * sk;
        for (let x = cx - schritt * sk; x > xr + 4; x -= schritt * sk) out += `<circle cx="${x}" cy="${cy - rr}" r="2.6"/>`;
        for (let y = cy + schritt * sk; y < yb - 4; y += schritt * sk) out += `<circle cx="${cx + rr}" cy="${y}" r="2.6"/>`; }
      return out; }
    const x0 = cx - a / 2 * sk, x1 = cx + a / 2 * sk, y0 = cy - b / 2 * sk, y1 = cy + b / 2 * sk, q = r * sk, st = schritt * sk;
    for (let x = x0; x <= x1 + 1; x += Math.max(st, 1)) out += `<circle cx="${x}" cy="${y0 - q}" r="2.6"/><circle cx="${x}" cy="${y1 + q}" r="2.6"/>`;
    for (let y = y0; y <= y1 + 1; y += Math.max(st, 1)) out += `<circle cx="${x0 - q}" cy="${y}" r="2.6"/><circle cx="${x1 + q}" cy="${y}" r="2.6"/>`;
    for (const [ex, ey, w0] of [[x1, y0, -Math.PI / 2], [x1, y1, 0], [x0, y1, Math.PI / 2], [x0, y0, Math.PI]]){
      const m = Math.max(1, Math.round(Math.PI / 2 * q / st));
      for (let i = 1; i < m; i++){ const t = w0 + Math.PI / 2 * i / m; out += `<circle cx="${ex + q * Math.cos(t)}" cy="${ey + q * Math.sin(t)}" r="2.6"/>`; } }
    return out;
  };
  if (duebel){
    const x0 = cx - a / 2 * sk, x1 = cx + a / 2 * sk, y0 = cy - b / 2 * sk, y1 = cy + b / 2 * sk;
    const leisten = [[cx, y0, 0, -1], [cx, y1, 0, 1], [x0, cy, -1, 0], [x1, cy, 1, 0], [x1, y0, 0.7071, -0.7071], [x1, y1, 0.7071, 0.7071], [x0, y1, -0.7071, 0.7071], [x0, y0, -0.7071, -0.7071]];
    for (const [px, py, ux, uy] of leisten){
      const l0 = s0 * sk, l1 = (s0 + (n - 1) * sr) * sk;
      s += `<line x1="${px + ux * (l0 - 6)}" y1="${py + uy * (l0 - 6)}" x2="${px + ux * (l1 + 6)}" y2="${py + uy * (l1 + 6)}" stroke="var(--link)" stroke-width="3"/>`;
      for (let i = 0; i < n; i++){ const l = (s0 + i * sr) * sk; s += `<circle cx="${px + ux * l}" cy="${py + uy * l}" r="4.2" fill="var(--bad)"/>`; } }
  } else {
    s += `<g fill="var(--bad)">`;
    for (let i = 0; i < n; i++){ const r = s0 + i * sr; s += pkt(r, Math.min(r <= 2 * d ? 1.5 * d : 2 * d, 0.3)); }
    s += `</g>`;
  }
  if (rund) s += `<circle cx="${cx}" cy="${cy}" r="${a / 2 * sk}" fill="currentColor"/>`;
  else s += `<rect x="${cx - a / 2 * sk}" y="${cy - b / 2 * sk}" width="${a * sk}" height="${b * sk}" fill="currentColor"/>`;
  s += `<text x="${W + 14}" y="44" text-anchor="end" class="lbl2" fill="var(--accent)">u<tspan class="ix" dy="4">1</tspan><tspan dy="-4"> (2d)</tspan></text>`;
  s += `<text x="${W + 14}" y="62" text-anchor="end" class="lbl2" fill="var(--good)">- - u<tspan class="ix" dy="4">out</tspan></text>`;
  s += `<text x="${W + 14}" y="80" text-anchor="end" class="lbl2" fill="var(--bad)">● ${duebel ? "Doppelkopfbolzen" : "Bügelschenkel"}</text>`;

  /* Schnitt: Platte, Stütze, Reihen, u_out */
  const X0 = 480, Wx = 230, hh = Math.max(40, c.h * 140), ys = 120, scx = Wx / (rout + 0.25);
  s += bbU(704, 24, "Schnitt", "end");
  s += `<rect x="${X0}" y="${ys}" width="${Wx}" height="${hh}" class="conc"/><rect x="${X0}" y="${ys}" width="${Wx}" height="${hh}" class="hatchd"/>`;
  s += `<rect x="${X0 - 4}" y="${ys + hh}" width="${a / 2 * scx + 4}" height="60" class="conc"/>`;
  const xs = r => X0 + (a / 2 + r) * scx * 0.92;
  s += `<line x1="${X0}" y1="${ys + 8}" x2="${X0 + Wx}" y2="${ys + 8}" stroke="var(--bad)" stroke-width="2"/>`;
  for (let i = 0; i < n; i++){ const x = xs(s0 + i * sr);
    s += duebel ? `<line x1="${x}" y1="${ys + 8}" x2="${x}" y2="${ys + hh - 8}" stroke="var(--link)" stroke-width="3"/><rect x="${x - 4}" y="${ys + 6}" width="8" height="4" fill="var(--link)"/><rect x="${x - 4}" y="${ys + hh - 10}" width="8" height="4" fill="var(--link)"/>`
                : `<path d="M${x - 5} ${ys + 8}V${ys + hh - 7}H${x + 5}V${ys + 8}" fill="none" stroke="var(--link)" stroke-width="2"/>`; }
  const xo = xs(rout);
  s += `<line x1="${xo}" y1="${ys - 26}" x2="${xo}" y2="${ys + hh + 10}" stroke="var(--good)" stroke-width="1.6" stroke-dasharray="6 3"/><text x="${xo}" y="${ys - 30}" text-anchor="middle" class="lbl2" fill="var(--good)">u<tspan class="ix" dy="4">out</tspan></text>`;
  s += bbKette([X0 + a / 2 * scx * 0.92, xs(s0), xs(s0 + sr)], ys + hh + 18, [fmt(s0 * 100, 0), fmt(sr * 100, 0)], true);
  s += `<text x="${X0}" y="${ys + hh + 84}" class="dl">${n} ${duebel ? "Bolzenreihen" : "Bügelreihen"}</text>`;
  s += `<text x="${X0}" y="${ys + hh + 104}" class="dl">s<tspan class="ix" dy="3">0</tspan><tspan dy="-3"> = ${fmt(s0 * 100, 1)} cm · s</tspan><tspan class="ix" dy="3">r</tspan><tspan dy="-3"> = ${fmt(sr * 100, 1)} cm</tspan></text>`;
  s += `<text x="${X0}" y="${ys + hh + 124}" class="dl">r<tspan class="ix" dy="3">out</tspan><tspan dy="-3"> = ${fmt(rout, 2)} m ab Stützenrand</tspan></text>`;

  /* Kennwerte */
  s += `<g transform="translate(0 380)">`;
  const z = (x, y, t, cls = "") => `<text x="${x}" y="${y}" class="in2 ${cls}">${t}</text>`;
  s += z(24, 20, `${esc(c.beton)} · h = ${fmt(c.h * 100, 0)} cm · d = ${fmt(c.dcm, 1)} cm`, k("beton") || k("h"));
  s += z(24, 44, ecke ? `Stütze D = ${fmt(c.D * 100, 0)} cm, Randabstand A = ${fmt(c.A * 100, 0)} cm` : `Stütze ${fmt(a * 100, 0)}/${fmt(b * 100, 0)} cm`, k("D") || k("A") || k("a") || k("b") || k("c"));
  s += z(24, 68, `V<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.VEd, 0)} kN, β = ${fmt(c.beta, 3)}</tspan>`);
  s += z(24, 92, `u<tspan class="ix" dy="4">1</tspan><tspan dy="-4"> = ${fmt(c.u1, 2)} m, u</tspan><tspan class="ix" dy="4">out</tspan><tspan dy="-4"> = ${fmt(c.uout, 2)} m</tspan>`);
  s += z(400, 20, `v<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.vEd, 3)} MN/m²</tspan>`, "gr");
  s += z(400, 44, `v<tspan class="ix" dy="4">Rd,c</tspan><tspan dy="-4"> = ${fmt(c.vRc, 3)} MN/m²</tspan>`, "gr");
  s += z(400, 68, `v<tspan class="ix" dy="4">Rd,max</tspan><tspan dy="-4"> = ${fmt(c.vmax, 3)} MN/m² ${c.vEd <= c.vmax ? "✓" : "✗"}</tspan>`, c.vEd <= c.vmax ? "gr" : "");
  s += z(400, 92, duebel ? `Bereich C: ${fmt(c.nB, 0)} Bolzen Ø${fmt(c.dA, 0)}` : `A<tspan class="ix" dy="4">sw</tspan><tspan dy="-4"> = ${fmt(c.Asw, 2)} cm² je Reihe (Reihe 1: ${fmt(2.5 * c.Asw, 1)})</tspan>`, "gr");
  return s + `</g>`;
}
/* Abb. 2: Bügelfläche je Reihe bzw. Kräfte und Widerstände bei Dübelleisten */
function stanzSchnitt(c, art){
  let s = "";
  if (art === "duebel"){
    const werte = [["βV_Ed", c.bV, "neg"], ["V_Rd,c", c.VRc, "pos"], ["V_Rd,sy (C)", c.VRsy, "pos"], ["V_Rd,c,out", c.vout * c.uout * c.d, "pos"], ["V_Rd,max", c.VRmax, "pos"]];
    const mx = Math.max(...werte.map(w => w[1] || 0)) * 1.1, H = 140, y0 = 178;
    s += `<text x="14" y="20" class="ttl-u">Querkraft und Widerstände [MN]</text>`;
    werte.forEach(([l, v, cls], i) => { const x = 40 + i * 132, hb = (v || 0) / mx * H;
      s += `<rect class="sg ${cls}" x="${x}" y="${y0 - hb}" width="70" height="${hb}"/><text x="${x + 35}" y="${y0 - hb - 5}" text-anchor="middle" class="sgv ${cls}">${fmt(v, 3)}</text><text x="${x + 35}" y="${y0 + 16}" text-anchor="middle" class="dl">${l}</text>`; });
    const yb = y0 - c.bV / mx * H;
    s += `<line class="bb-gnd" x1="30" y1="${y0}" x2="700" y2="${y0}"/><line class="dim" x1="30" y1="${yb}" x2="700" y2="${yb}" stroke-dasharray="5 3"/>`;
    return s;
  }
  const n = Math.max(2, c.n || 2), A = [...Array(n)].map((_, i) => (i === 0 ? 2.5 : i === 1 ? 1.4 : 1) * c.Asw), mx = Math.max(...A) * 1.15 || 1, H = 126, y0 = 164, bw = Math.min(70, 600 / n - 14);
  s += `<text x="14" y="20" class="ttl-u">Bügelfläche je Reihe A<tspan class="ix" dy="3">sw,i</tspan><tspan dy="-3"> [cm²]</tspan></text>`;
  A.forEach((v, i) => { const x = 50 + i * (bw + 14), hb = v / mx * H, cls = i < 2 ? "neg" : "pos";
    s += `<rect class="sg ${cls}" x="${x}" y="${y0 - hb}" width="${bw}" height="${hb}"/><text x="${x + bw / 2}" y="${y0 - hb - 5}" text-anchor="middle" class="sgv ${cls}">${fmt(v, 1)}</text><text x="${x + bw / 2}" y="${y0 + 16}" text-anchor="middle" class="dl">Reihe ${i + 1}</text>`; });
  s += `<line class="bb-gnd" x1="40" y1="${y0}" x2="${60 + n * (bw + 14)}" y2="${y0}"/>`;
  A.forEach((_, i) => { s += `<text x="${50 + i * (bw + 14) + bw / 2}" y="${y0 + 32}" text-anchor="middle" class="dl" fill="var(--muted)">${i === 0 ? "2,5" : i === 1 ? "1,4" : "1,0"}·A<tspan class="ix" dy="3">sw</tspan></text>`; });
  return s;
}

/* Plattenbalkenbrücke (DBV Beispiel 13, sinngemäß): Regelquerschnitt, Ersatzhohlkasten des Stegs, Vorgaben, Längssystem */
function svgBruecke(c, chg){
  const k = id => chg(id) ? "chg" : "";
  const bo = c.bo, bu = c.bu, h = c.h, tef = c.tef;
  let s = BB_DEFS;
  /* Regelquerschnitt (Maße wie im Buch, betrachteter Steg mit den Reglerwerten) */
  const sq = 390 / 14.05, X = 34, Y = 70, Q = (x, y) => `${(X + x * sq).toFixed(1)},${(Y + y * sq).toFixed(1)}`;
  const cL = 3.625, cR = 10.575;
  const qs = [[0, 0], [14.05, 0], [14.05, 0.25], [cR + bo / 2, 0.45], [cR + bu / 2, h], [cR - bu / 2, h], [cR - bo / 2, 0.45], [7.025, 0.30],
              [cL + bo / 2, 0.45], [cL + bu / 2, h], [cL - bu / 2, h], [cL - bo / 2, 0.45], [0, 0.25]];
  s += bbU(24, 24, "Regelquerschnitt");
  s += `<polygon class="conc" points="${qs.map(q => Q(...q)).join(" ")}"/><polygon class="hatchd" points="${qs.map(q => Q(...q)).join(" ")}"/>`;
  s += `<polygon class="sg neg" points="${[[cL - bo / 2, 0], [cL + bo / 2, 0], [cL + bu / 2, h], [cL - bu / 2, h]].map(q => Q(...q)).join(" ")}" opacity="0.55"/>`;
  s += `<text x="${X + cL * sq}" y="${Y + (h + 0.6) * sq}" text-anchor="middle" class="lbl2">Steg Nord (betrachtet)</text>`;
  s += bbKette([X, X + 14.05 * sq], Y - 18, ["14,05"], true);
  s += bbKette([Y, Y + h * sq], X - 10, [bbCm(h)], false, [k("h")]);
  for (let i = 0; i < 9; i++){ const x = X + (cL - 0.43 + i * 0.107) * sq, y = Y + (h - 0.35) * sq; s += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="1.8" class="ah"/>`; }

  /* Ersatzhohlkasten des Stegs */
  const sk = Math.min(230 / bo, 185 / h), ox = 560, oy = 58, P = (x, y) => [ox + x * sk, oy + y * sk];
  const pt = a => a.map(q => P(...q).map(v => v.toFixed(1)).join(",")).join(" ");
  const mo = (bo - tef) / 2, mu = (bu - tef) / 2, yt = tef / 2, yb = h - tef / 2;
  s += bbU(704, 24, "Ersatzhohlkasten", "end");
  s += `<polygon class="conc" points="${pt([[-bo / 2, 0], [bo / 2, 0], [bu / 2, h], [-bu / 2, h]])}"/>`;
  s += `<polygon class="sg pos" points="${pt([[-mo, yt], [mo, yt], [mu, yb], [-mu, yb]])}"/>`;
  s += `<polygon class="dim" fill="none" stroke-dasharray="5 3" points="${pt([[-bo / 2 + tef, tef], [bo / 2 - tef, tef], [bu / 2 - tef, h - tef], [-bu / 2 + tef, h - tef]])}"/>`;
  const [ax, ay] = P(0, h / 2);
  s += `<text x="${ax}" y="${ay + 5}" text-anchor="middle" class="sgv pos">A<tspan class="ix" dy="4">k</tspan><tspan dy="-4"> = ${fmt(c.Ak, 2)} m²</tspan></text>`;
  const [l1x, l1y] = P(-bo / 2, 0), [l2x] = P(bo / 2, 0), [u1x, u1y] = P(-bu / 2, h), [u2x] = P(bu / 2, h);
  s += bbKette([l1x, l2x], l1y - 14, [bbCm(bo)], true, [k("bo")]) + bbKette([u1x, u2x], u1y + 18, [bbCm(bu)], true, [k("bu")]);
  const [z1x, z1y] = P(mo, yt), [, z2y] = P(mu, yb);
  s += bbKette([z1y, z2y], l2x + 18, [bbCm(c.zi)], false);
  const [tx, ty] = P(bu / 2 - tef / 2, h * 0.8);
  s += `<text x="${tx - 6}" y="${ty}" text-anchor="end" class="dl">t<tspan class="ix" dy="4">ef</tspan><tspan dy="-4"> = ${fmt(tef * 100, 0)} cm</tspan></text>`;

  /* untere Reihe: Vorgaben und Längssystem */
  s += `<g transform="translate(0 290)">`;
  s += `<text x="20" y="34" class="in2 ${k("beton")}">Beton: ${esc(c.beton)}</text>
    <text x="20" y="56" class="in2">Bewehrung: B500, Spannglieder im Verbund</text>
    <text x="20" y="90" class="in2">Bemessungswerte an der Innenstütze:</text>
    <text x="20" y="112" class="in2 gr ${k("TEd")}">T<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.TEd, 0)} kNm</tspan></text>
    <text x="20" y="134" class="in2 gr ${k("VEd")}">V<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.VEd, 0)} kN (Auflagermitte)</tspan></text>
    <text x="20" y="156" class="in2 gr ${k("VEdr")}">V<tspan class="ix" dy="4">Ed,red</tspan><tspan dy="-4"> = ${fmt(c.VEdr, 0)} kN (im Abstand d)</tspan></text>
    <text x="20" y="178" class="in2 gr ${k("NEd")}">N<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.NEd, 0)} kN → σ</tspan><tspan class="ix" dy="4">cp</tspan><tspan dy="-4"> = ${fmt(c.scp, 2)} MN/m²</tspan></text>
    <text x="20" y="200" class="in2 gr ${k("z")}">z = ${fmt(c.z, 3)} m</text>`;
  const fx = 380, fy = 120, fs = 320 / 210, felder = [25, 32, 32, 32, 32, 32, 25];
  s += bbU(fx, 40, "Längssystem (Siebenfeldträger)");
  s += `<line class="bb-beam" x1="${fx}" y1="${fy}" x2="${fx + 210 * fs}" y2="${fy}"/>`;
  let xa = 0;
  [0, ...felder].forEach((f, i) => { xa += f; const x = fx + xa * fs; s += `<path class="bb-sup" d="M${x} ${fy}l-6 10h12z"/>`; });
  xa = 0;
  felder.forEach(f => { s += `<text x="${fx + (xa + f / 2) * fs}" y="${fy + 28}" text-anchor="middle" class="dl">${f}</text>`; xa += f; });
  const xs = fx + 89 * fs;
  s += bbPfeil(xs, fy - 40, xs, fy - 6, "ld") + `<text x="${xs}" y="${fy - 46}" text-anchor="middle" class="lbl2">Innenstütze Achse 4</text>`;
  s += `<text x="${fx + 105 * fs}" y="${fy + 48}" text-anchor="middle" class="dl">L = 210 m</text>`;
  return s + `</g>`;
}

/* ---------- Bewehrungsskizzen: Querschnitt mit gewählter Bewehrung (Maße in m, Stäbe in mm) ---------- */
const stabListe = txt => [...String(txt || "").matchAll(/(\d+)\s*\\varnothing\s*(\d+)/g)].map(m => [+m[1], +m[2]]);
const oTxt = (n, phi) => `${n}Ø${phi}`;
function bewehrung(B, c){
  const bue = (phi, s) => ({phi, txt: `Bü Ø${phi}/${fmt(s, s % 1 ? 1 : 0)}`});
  const cm = v => v / 1000;
  const spec = {
    traeger: () => ({cap: "Hauptträger, Feldmitte", b: c.b, h: c.h, c: cm(c.cmin + c.dc), bue: bue(c.bw.phi, c.sB),
      oben: [[c.nOb, 12]], unten: stabListe(c.txtUn), seite: [c.nSe, 12], links: "Konsole"}),
    kragarm: () => ({cap: "Kragbalken an der Einspannstelle (Schnitt 1–1)", b: c.bK, h: c.h, c: cm(c.cnom), bue: bue(c.bw.phi, c.bw.s),
      oben: [[c.nOb, 20]], unten: [[c.nUn, 12]], seite: [c.nSe, 10]}),
    kreuz: () => ({cap: "Kragbalken (Stab 2) an der Einspannstelle", b: c.b2, h: c.h, c: cm(c.cnom), bue: bue(12, c.bw.s),
      oben: [[c.nOb, 28]], unten: [[c.nUn, 10]], seite: [c.nSe, 10]}),
    balken: () => ({cap: "Torsionsbalken mit Kragplatte, Feldmitte", b: c.b, h: c.h, c: cm(c.cnom), bue: bue(c.bw.phi, c.bw.s),
      oben: [[2, 16]], unten: [[Math.max(2, c.nL - 2 - 2 * Math.max(0, Math.round((c.nL - 4) / 4))), 16]], seite: [Math.max(0, Math.round((c.nL - 4) / 4)), 16],
      platte: {hp: c.hp, matte: String(c.matte || "").replace(/\\text\{([^}]*)\}/, "$1")}}),
  }[B.system];
  if (B.system === "kern") return bewKern(c);
  if (B.system === "bruecke") return bewSteg(c);
  if (B.system === "durchstanzen") return bewDurchstanz(c);
  if (B.system?.startsWith("stanz_")) return bewStanz(c, B.system.slice(6));
  return spec ? bewRechteck(spec()) : {svg: "", cap: ""};
}
function bewBeschr(x, y, tx, ty, t){
  return `<line class="dim" x1="${x}" y1="${y}" x2="${tx - 4}" y2="${ty - 4}"/><text x="${tx}" y="${ty}" class="lbl2">${t}</text>`;
}
function bewRechteck(S){
  const sk = Math.min(250 / S.b, 300 / S.h), x0 = 420 - S.b * sk / 2, y0 = 40, W = S.b * sk, H = S.h * sk;
  const r = phi => Math.max(2.4, phi / 2000 * sk), cs = S.c * sk, pw = Math.max(1.4, S.bue.phi / 1000 * sk);
  let s = BB_DEFS;
  if (S.platte){ const hp = S.platte.hp * sk; s += `<rect class="conc" x="${x0 + W - 1}" y="${y0}" width="${Math.min(150, 1.0 * sk)}" height="${hp}"/><rect class="hatchd" x="${x0 + W}" y="${y0}" width="${Math.min(150, 1.0 * sk)}" height="${hp}"/>`; }
  s += `<rect class="conc" x="${x0}" y="${y0}" width="${W}" height="${H}"/><rect class="hatchd" x="${x0}" y="${y0}" width="${W}" height="${H}"/>`;
  if (S.platte){ const yM = y0 + cs * 0.8; s += `<line x1="${x0 + cs}" y1="${yM}" x2="${x0 + W + Math.min(150, 1.0 * sk) - 6}" y2="${yM}" stroke="var(--good)" stroke-width="2" stroke-dasharray="7 3"/>`
    + `<text x="${x0 + W + Math.min(150, 1.0 * sk)}" y="${y0 - 8}" text-anchor="end" class="lbl2" fill="var(--good)">Platte oben ${S.platte.matte}</text>`; }
  /* Bügel */
  const bx = x0 + cs + pw / 2, by = y0 + cs + pw / 2, bW = W - 2 * cs - pw, bH = H - 2 * cs - pw;
  s += `<rect x="${bx}" y="${by}" width="${bW}" height="${bH}" rx="${Math.max(4, 3 * pw)}" fill="none" stroke="var(--link)" stroke-width="${pw}"/>`;
  s += `<path d="M${bx + 3 * pw} ${by + pw} l${3 * pw + 6} ${3 * pw + 6}M${bx + pw} ${by + 3 * pw} l${3 * pw + 6} ${3 * pw + 6}" stroke="var(--link)" stroke-width="${pw}" fill="none"/>`;
  /* Längsstäbe: Reihen oben/unten (bei Platzmangel zweite Lage), seitlich gleichmäßig dazwischen */
  const innen = W - 2 * (cs + pw);
  const reihe = (gruppen, oben) => {
    const st = gruppen.flatMap(([n, phi]) => Array(n).fill(phi)), pmax = Math.max(...st, 10);
    const passt = n => n <= 1 || (innen - n * pmax / 1000 * sk) / (n - 1) >= Math.max(20, pmax) / 1000 * sk;
    let lagen = [st];
    if (!passt(st.length)){ let n1 = st.length; while (n1 > 2 && !passt(n1)) n1--; lagen = [st.slice(0, n1), st.slice(n1)]; }
    let t = "", yA = 0;
    lagen.forEach((lage, li) => {
      const rr = r(pmax), y = oben ? y0 + cs + pw + rr + li * (2 * rr + 25 / 1000 * sk) : y0 + H - cs - pw - rr - li * (2 * rr + 25 / 1000 * sk);
      if (li === 0) yA = y;
      const n = lage.length, xa = x0 + cs + pw + rr, xe = x0 + W - cs - pw - rr;
      const sorted = li === 0 && n > 2 ? [lage[0], ...lage.slice(2), lage[1]] : lage;   /* dicke Stäbe in die Ecken */
      sorted.forEach((phi, i) => { const x = n === 1 ? (xa + xe) / 2 : xa + (xe - xa) * i / (n - 1); t += `<circle cx="${x}" cy="${y}" r="${r(phi)}" class="bew-st"/>`; });
    });
    return {t, y: yA, lagen: lagen.length};
  };
  const O = reihe(S.oben, true), U = reihe(S.unten, false);
  s += O.t + U.t;
  const [ns, ps] = S.seite;
  for (let i = 1; i <= ns; i++){
    const y = O.y + (U.y - O.y) * i / (ns + 1), rr = r(ps);
    s += `<circle cx="${x0 + cs + pw + rr}" cy="${y}" r="${rr}" class="bew-st"/><circle cx="${x0 + W - cs - pw - rr}" cy="${y}" r="${rr}" class="bew-st"/>`;
  }
  /* Beschriftung links */
  const L = x0 - 30, oTx = S.oben.map(g => oTxt(...g)).join(" + "), uTx = S.unten.map(g => oTxt(...g)).join(" + ");
  s += `<text x="${L}" y="${O.y + 4}" text-anchor="end" class="lbl2">oben ${oTx}${O.lagen > 1 ? " (2 Lagen)" : ""}</text><line class="dim" x1="${L + 3}" y1="${O.y}" x2="${x0 + cs}" y2="${O.y}"/>`;
  s += `<text x="${L}" y="${U.y + 4}" text-anchor="end" class="lbl2">unten ${uTx}</text><line class="dim" x1="${L + 3}" y1="${U.y}" x2="${x0 + cs}" y2="${U.y}"/>`;
  if (ns) s += `<text x="${L}" y="${(O.y + U.y) / 2 + 4}" text-anchor="end" class="lbl2">seitlich je ${oTxt(ns, ps)}</text><line class="dim" x1="${L + 3}" y1="${(O.y + U.y) / 2}" x2="${x0 + cs}" y2="${(O.y + U.y) / 2}"/>`;
  const yB = O.y + (U.y - O.y) * 0.75;
  s += `<text x="${L}" y="${yB + 4}" text-anchor="end" class="lbl2 bew-bue">${S.bue.txt}</text><line class="dim" x1="${L + 3}" y1="${yB}" x2="${bx}" y2="${yB}"/>`;
  s += bbKette([x0, x0 + W], y0 + H + 22, [bbCm(S.b)], true) + bbKette([y0, y0 + H], x0 + W + 18 + (S.platte ? Math.min(150, 1.0 * sk) : 0), [bbCm(S.h)], false);
  s += `<text x="${x0 + W / 2}" y="${y0 + H + 52}" text-anchor="middle" class="dl">c_nom = ${fmt(S.c * 1000, 0)} mm</text>`;
  return {svg: s, cap: S.cap};
}
function bewKern(c){
  const a = c.a, t = c.t, sk = 300 / a, x0 = 290, y0 = 30, A = a * sk, T = t * sk, cs = c.cnom / 1000 * sk;
  const n20 = c.n20, nW = 4 + n20, r = phi => Math.max(2.2, phi / 2000 * sk);
  let s = BB_DEFS + `<path class="conc" d="M${x0} ${y0}h${A}v${A}h${-A}zM${x0 + T} ${y0 + T}v${A - 2 * T}h${A - 2 * T}v${-(A - 2 * T)}z" fill-rule="evenodd"/>`
    + `<path class="hatchd" d="M${x0} ${y0}h${A}v${A}h${-A}zM${x0 + T} ${y0 + T}v${A - 2 * T}h${A - 2 * T}v${-(A - 2 * T)}z" fill-rule="evenodd"/>`;
  const e = cs + 2;
  s += `<rect x="${x0 + e}" y="${y0 + e}" width="${A - 2 * e}" height="${A - 2 * e}" fill="none" stroke="var(--link)" stroke-width="1.6"/>`
     + `<rect x="${x0 + T - e}" y="${y0 + T - e}" width="${A - 2 * T + 2 * e}" height="${A - 2 * T + 2 * e}" fill="none" stroke="var(--link)" stroke-width="1.6"/>`;
  const f = e + 5, nA = Math.ceil(nW / 2), nI = nW - nA;
  const linie = (x1, y1, x2, y2, n) => { let q = ""; for (let i = 0; i < n; i++){ const u = n === 1 ? 0.5 : i / (n - 1), phi = (i === 0 || i === n - 1) ? 25 : 20;
    q += `<circle cx="${x1 + (x2 - x1) * u}" cy="${y1 + (y2 - y1) * u}" r="${r(phi)}" class="bew-st"/>`; } return q; };
  /* je Wand außen und innen; Eckstäbe Ø25 */
  s += linie(x0 + f, y0 + f, x0 + A - f, y0 + f, nA) + linie(x0 + T - f, y0 + T - f, x0 + A - T + f, y0 + T - f, nI);
  s += linie(x0 + f, y0 + A - f, x0 + A - f, y0 + A - f, nA) + linie(x0 + T - f, y0 + A - T + f, x0 + A - T + f, y0 + A - T + f, nI);
  s += linie(x0 + f, y0 + f, x0 + f, y0 + A - f, nA) + linie(x0 + A - f, y0 + f, x0 + A - f, y0 + A - f, nA);
  s += linie(x0 + T - f, y0 + T - f, x0 + T - f, y0 + A - T + f, nI) + linie(x0 + A - T + f, y0 + T - f, x0 + A - T + f, y0 + A - T + f, nI);
  s += `<text x="${x0 - 20}" y="${y0 + 20}" text-anchor="end" class="lbl2">je Wand ${String(c.txtL).replace(/\\varnothing\s*/g, "Ø").replace(/\s/g, "")}</text>`
     + `<text x="${x0 - 20}" y="${y0 + 40}" text-anchor="end" class="lbl2">(außen und innen verteilt)</text>`
     + `<text x="${x0 - 20}" y="${y0 + 70}" text-anchor="end" class="lbl2 bew-bue">Bü ${String(c.txtBu).replace(/\\varnothing\s*/g, "Ø")} je Steg</text>`;
  s += bbKette([x0, x0 + A], y0 + A + 22, [bbCm(a)], true) + bbKette([y0, y0 + T], x0 + A + 18, [bbCm(t)], false);
  return {svg: s, cap: "Aussteifungskern, Wandquerschnitt am Fuß (Längsbewehrung je Wand, gleichmäßig verteilt)"};
}
function bewSteg(c){
  const bo = c.bo, bu = c.bu, h = c.h, sk = Math.min(230 / bo, 290 / h), cx = 450, y0 = 40, P = (x, y) => [cx + x * sk, y0 + y * sk];
  const pt = a => a.map(q => P(...q).map(v => v.toFixed(1)).join(",")).join(" ");
  let s = BB_DEFS + `<polygon class="conc" points="${pt([[-bo / 2 - 0.6, 0], [bo / 2 + 0.6, 0], [bo / 2 + 0.6, 0.3], [bo / 2, 0.45], [bu / 2, h], [-bu / 2, h], [-bo / 2, 0.45], [-bo / 2 - 0.6, 0.3]])}"/>`;
  const cc = 0.06;
  /* zwei geschlossene, zweischnittige Bügel Ø16 → vierschnittig */
  const bue = (xl, xr) => `<polygon fill="none" stroke="var(--link)" stroke-width="2" points="${pt([[xl * bo / 2, cc], [xr * bo / 2, cc], [xr * bu / 2, h - cc], [xl * bu / 2, h - cc]])}"/>`;
  s += bue(-0.94, 0.06) + bue(-0.06, 0.94);
  /* Hüllrohre über der Stütze oben: 5 + 4 */
  const rd = 0.0485 * sk;
  [[5, 0.17], [4, 0.30]].forEach(([n, y]) => { for (let i = 0; i < n; i++){ const x = (i - (n - 1) / 2) * 0.26; const [px, py] = P(x, y); s += `<circle cx="${px}" cy="${py}" r="${rd}" fill="none" stroke="var(--bad)" stroke-width="2"/><circle cx="${px}" cy="${py}" r="${rd * 0.45}" class="bew-st"/>`; } });
  /* seitliche Torsionslängsbewehrung Ø14 im Abstand sL */
  const nS = Math.max(2, Math.floor((h - 0.55) / (c.sL / 1000)) + 1);
  for (let i = 0; i < nS; i++){ const y = 0.5 + i * (c.sL / 1000); if (y > h - 0.08) break; const f = (y - 0.45) / (h - 0.45), xr = (bo / 2 + (bu / 2 - bo / 2) * f) - cc - 0.03;
    for (const sg of [-1, 1]){ const [px, py] = P(sg * xr, y); s += `<circle cx="${px}" cy="${py}" r="2.6" class="bew-st"/>`; } }
  const [lx, ly] = P(-bo / 2 - 0.6, 0.15), [rx] = P(bu / 2, h * 0.7);
  s += `<text x="${lx - 8}" y="${y0 + 0.2 * sk}" text-anchor="end" class="lbl2">9 Spannglieder (Hüllrohr Ø97)</text>`;
  s += `<text x="${lx - 8}" y="${y0 + 0.6 * sk}" text-anchor="end" class="lbl2 bew-bue">Bü 2 × Ø16 (vierschnittig)</text>`;
  s += `<text x="${lx - 8}" y="${y0 + 0.78 * sk}" text-anchor="end" class="lbl2 bew-bue">${String(c.txtBu).replace(/\\varnothing\s*/g, "Ø").replace(/\\,\\mathrm\{mm\}/, " mm")}</text>`;
  s += `<text x="${rx + 30}" y="${y0 + h * 0.6 * sk}" class="lbl2">seitlich Ø14/${fmt(c.sL, 0)} mm</text><text x="${rx + 30}" y="${y0 + h * 0.6 * sk + 18}" class="lbl2">(Torsion, je Stegseite)</text>`;
  const [ux1, uy] = P(-bu / 2, h), [ux2] = P(bu / 2, h);
  s += bbKette([ux1, ux2], uy + 22, [bbCm(bu)], true);
  return {svg: s, cap: "Steg über der Innenstütze (schematisch)"};
}

/* Abb. 2.20 sinngemäß: Isometrie, statisches System, Baustoffe und Lasten, QS Hauptträger und QS Konsole */
function svgTraeger(c, chg){
  const k = id => chg(id) ? "chg" : "";
  const l = c.l, b = c.b, h = c.h, xm = l / 2, Ln = 4.6, zK = 0.35, hN = h - zK, wN = 0.3;
  let s = BB_DEFS;

  /* Isometrie */
  const I = oblRaum([[-0.2, -0.45, -0.9], [l + 0.2, b + 0.3, h + 0.9], [xm, b + Ln + 0.1, zK + hN + 0.9], [xm, b + Ln, -0.6], [-0.2, -0.3, -0.7]], [12, 36, 432, 236]);
  s += bbU(40, 24, "Isometrie");
  const auflager = (x0, x1) => I.quader(x0, x1, -0.25, b + 0.25, -0.7, 0, "sup") + I.quader(x0, x1, -0.25, -0.02, 0, h * 0.6, "sup");
  const wange = (x0, x1) => I.quader(x0, x1, b + 0.02, b + 0.25, 0, h * 0.6, "sup");
  s += auflager(l - 0.3, l + 0.15) + wange(l - 0.3, l + 0.15);
  s += auflager(-0.15, 0.3);                                                                        /* Sockel und hintere Wange links */
  s += I.quader(0, l, 0, b, 0, h, "haupt");
  for (let i = 0; i <= 12; i++){ const x = 0.15 + i * (l - 0.3) / 12; s += I.linie([x, b / 2, h + 0.75], [x, b / 2, h + 0.04], "ld thin", "bb-pf"); }
  s += I.linie([0.15, b / 2, h + 0.75], [l - 0.15, b / 2, h + 0.75], "ld thin");
  s += I.quader(xm - 0.25, xm + 0.25, b + Ln - 0.35, b + Ln + 0.05, -0.6, zK, "sup");
  s += I.quader(xm - 0.22, xm + 0.22, b + 0.02, b + 0.36, 0, zK, "haupt");                         /* Konsole */
  s += I.quader(xm - wN / 2, xm + wN / 2, b + 0.06, b + Ln, zK, zK + hN, "neben");                   /* Nebenträger */
  for (let i = 0; i <= 12; i++){ const y = b + 0.15 + i * (Ln - 0.3) / 12; s += I.linie([xm, y, zK + hN + 0.75], [xm, y, zK + hN + 0.04], "ld thin", "bb-pf"); }
  s += I.linie([xm, b + 0.15, zK + hN + 0.75], [xm, b + Ln - 0.15, zK + hN + 0.75], "ld thin");
  s += wange(-0.15, 0.3);                                                                           /* vordere Wange zuletzt */
  s += I.text([l * 0.42, b, h * 0.62], "Haupt-", "lbl2", "middle", 0, 0, OBL_ROT) + I.text([l * 0.42, b, h * 0.62], "träger", "lbl2", "middle", 6, 14, OBL_ROT);
  s += I.text([xm - wN / 2, b + Ln * 0.5, zK + hN * 0.62], "Nebenträger", "lbl2", "middle");
  const [kx, ky] = I.P(xm - 0.22, b + 0.2, 0);
  s += `<line class="dim" x1="${kx + 4}" y1="${ky - 6}" x2="${kx + 16}" y2="${ky + 10}"/><text x="${kx + 18}" y="${ky + 22}" class="lbl2">Konsole</text>`;
  const [ax, ay] = I.P(0.3, b + 0.4, -0.45);
  s += `<line class="dim" x1="${ax}" y1="${ay}" x2="${ax + 34}" y2="${ay + 16}"/><text x="${ax + 38}" y="${ay + 14}" class="lbl2">Auflagertiefe</text><text x="${ax + 38}" y="${ay + 30}" class="lbl2">t = 30 cm</text>`;

  /* statisches System */
  const S = oblRaum([[0, 0, -1.2], [l, 0, -1.2], [l, c.e + 0.35, 1.4], [0, 0, 1.2], [xm, c.e, -0.8]], [458, 34, 250, 236]);
  s += bbU(704, 24, "statisches System", "end");
  for (let i = 0; i <= 14; i++){ const x = i * l / 14; s += S.linie([x, 0, 0.9], [x, 0, 0.04], "ld thin", "bb-pf"); }
  s += S.linie([0, 0, 0.9], [l, 0, 0.9], "ld thin");
  s += S.text([l * 0.18, 0, 0.9], `${bbIdx("p", "Ed")}= ${fmt(c.p, 1)} kN/m`, "lt " + k("p"), "start", 0, -6, OBL_ROT);
  s += S.linie([0, 0, 0], [l, 0, 0], "bb-beam");
  for (const x of [0, l]){ const [px, py] = S.P(x, 0, 0); s += `<path class="bb-sup" d="M${px} ${py}l-8 13h16z"/><line class="bb-gnd" x1="${px - 11}" y1="${py + 13}" x2="${px + 11}" y2="${py + 13}"/>`; }
  s += S.linie([xm, 0, 0], [xm, c.e, 0], "arm2");
  s += S.linie([xm, c.e, 1.35], [xm, c.e, 0.04], "ld big", "bb-pf") + S.text([xm, c.e, 0.5], bbIdx("F", "Ed"), "lt " + k("F"), "start", 7, 0);
  s += S.kette([[0, 0, -0.8], [xm, 0, -0.8], [l, 0, -0.8]], [fmt(l / 2, 2), fmt(l / 2, 2)], [k("l"), k("l")], true, OBL_ROT);
  s += S.kette([[xm, 0, -0.3], [xm, c.e, -0.3]], [fmt(c.e, 3)], [k("e")], true);

  /* untere Reihe: Baustoffe, Lasten, Querschnitte (Maße in cm) */
  s += `<g transform="translate(0 290)">`;
  s += `<text x="20" y="40" class="in2 ${k("beton") || k("xk")}">Beton: ${esc(c.beton)}; ${esc(c.xk)}</text>
    <text x="20" y="62" class="in2">d<tspan class="ix" dy="4">upper</tspan><tspan dy="-4"> = 16 mm</tspan></text>
    <text x="20" y="98" class="in2">Bewehrung: B500 A</text>
    <text x="20" y="134" class="in2">Bemessungswert</text><text x="20" y="154" class="in2">der Lasten:</text>
    <text x="20" y="176" class="in2 gr ${k("F")}">F<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.F, 0)} kN</tspan></text>
    <text x="20" y="198" class="in2 gr ${k("p")}">p<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.p, 1)} kN/m</tspan></text>
    <text x="20" y="220" class="in2 gr ${k("e")}">e = ${fmt(c.e, 3)} m</text>`;
  const sc = 150 / 0.88, y0 = 60, hh = c.h * sc, w = c.b * sc;
  const hx2 = 262, kx2 = 452, kw = 0.30 * sc, kh = 0.35 * sc, yk = y0 + hh - kh;
  s += bbU(hx2 - 20, 30, "QS Hauptträger") + bbU(kx2 - 24, 30, "QS Konsole");
  s += `<rect class="conc" x="${hx2}" y="${y0}" width="${w}" height="${hh}"/><rect class="hatchd" x="${hx2}" y="${y0}" width="${w}" height="${hh}"/>`;
  s += bbKette([y0, y0 + hh], hx2 + w + 16, [bbCm(c.h)], false, [k("h")]);
  s += bbKette([hx2, hx2 + w], y0 + hh + 18, [bbCm(c.b)], true, [k("b")]);
  const kp = `M${kx2} ${y0}h${w}v${hh - kh}h${kw}v${kh}h${-w - kw}z`;
  s += `<path class="conc" d="${kp}"/><path class="hatchd" d="${kp}"/>`;
  s += bbKette([y0, y0 + hh], kx2 - 16, [bbCm(c.h)], false, [k("h")]);
  s += bbKette([kx2, kx2 + w, kx2 + w + kw], y0 + hh + 18, [bbCm(c.b), "30"], true, [k("b"), ""]);
  s += bbKette([yk, y0 + hh], kx2 + w + kw + 16, ["35"], false);
  const xf = kx2 + w + (c.e - c.b / 2) * sc;
  s += `<rect class="plate" x="${xf - 8}" y="${yk - 3}" width="16" height="3"/>`;
  s += bbPfeil(xf, yk - 58, xf, yk - 4, "ld big") + `<text x="${xf + 8}" y="${yk - 44}" class="in2 gr ${k("F")}">F<tspan class="ix" dy="4">Ed</tspan><tspan dy="-4"> = ${fmt(c.F, 0)} kN</tspan></text>`;
  s += bbKette([kx2 + w, xf], yk - 22, [bbCm(c.e - c.b / 2)], true, [k("e") || k("b")]);
  return s + `</g>`;
}

/* Abb. 2.21 bzw. 2.24 sinngemäß: Schnittgrößenverläufe, positiv blau, negativ rot */
function svgSchnitt(B, c){
  let s = BB_DEFS;
  if (B.system === "flachdecke") return s + fdStreifen(c);
  if (B.system === "flachdecke2") return s + fd2Schnitt(c);
  if (B.system === "flachdecke3") return s + fd3Schnitt(c);
  if (B.system === "durchstanzen") return s + dsSchnitt(c);
  if (B.system?.startsWith("stanz_")) return s + stanzSchnitt(c, B.system.slice(6));
  if (B.system === "bruecke"){
    /* 1 Schubfluss im Ersatzhohlkasten, 2 Wandschubkräfte, 3 Interaktionsdiagramm */
    const tef = c.tef, bo = c.bo, bu = c.bu, h = c.h;
    const sk = Math.min(170 / bo, 140 / h), cx = 124, y0 = 52;
    const P = (x, y) => [cx + x * sk, y0 + y * sk];                 /* x ab Stegmitte, y ab Oberkante */
    const mo = (bo - tef) / 2, mu = (bu - tef) / 2, yt = tef / 2, yb = h - tef / 2;
    const pt = a => a.map(q => P(...q).map(v => v.toFixed(1)).join(",")).join(" ");
    s += `<text x="14" y="20" class="ttl-u">Schubfluss aus Torsion</text><text x="14" y="36" class="dl">q = T/(2·A_k)</text>`;
    s += `<polygon class="conc" points="${pt([[-bo / 2, 0], [bo / 2, 0], [bu / 2, h], [-bu / 2, h]])}"/>`;
    s += `<polygon class="sg neg" points="${pt([[-mo, yt], [mo, yt], [mu, yb], [-mu, yb]])}"/>`;
    const pf = (a, b) => { const [x1, y1] = P(...a), [x2, y2] = P(...b); return bbPfeil(x1, y1, x2, y2, "ld"); };
    s += pf([-mo * 0.5, yt], [mo * 0.5, yt]) + pf([(mo + mu) / 2, yt + (yb - yt) * 0.25], [(mo + mu) / 2, yt + (yb - yt) * 0.75])
       + pf([mu * 0.5, yb], [-mu * 0.5, yb]) + pf([-(mo + mu) / 2, yt + (yb - yt) * 0.75], [-(mo + mu) / 2, yt + (yb - yt) * 0.25]);
    const [qx, qy] = P(0, h / 2);
    s += `<text x="${qx}" y="${qy + 4}" text-anchor="middle" class="sgv neg">q = ${fmt(c.TEd / (2 * c.Ak), 0)} kN/m</text>`;
    /* Wandschubkräfte */
    const x2 = 260, wB = 30, H0 = 186, top = 56, vmax = Math.max(c.VTV, c.VRdcc * 1000) * 1.1, hb = v => v / vmax * (H0 - top);
    const VV = c.VEd * c.tef / c.bwn;
    s += `<text x="${x2}" y="20" class="ttl-u">Schubkraft je Wand</text><text x="${x2}" y="36" class="dl">[kN]</text>`;
    [["T", c.VT, "neg"], ["V", VV, "pos"], ["T+V", c.VTV, "neg"]].forEach(([l, v, cls], i) => {
      const x = x2 + 16 + i * (wB + 16);
      s += `<rect class="sg ${cls}" x="${x}" y="${H0 - hb(v)}" width="${wB}" height="${hb(v)}"/>`
        + `<text x="${x + wB / 2}" y="${H0 - hb(v) - 5}" text-anchor="middle" class="sgv ${cls}">${fmt(v, 0)}</text>`
        + `<text x="${x + wB / 2}" y="${H0 + 15}" text-anchor="middle" class="dl">V<tspan class="ix" dy="3">Ed,${l}</tspan></text>`;
    });
    const yR = H0 - hb(c.VRdcc * 1000);
    s += `<line class="bb-gnd" x1="${x2 + 10}" y1="${H0}" x2="${x2 + 160}" y2="${H0}"/><line class="dim" x1="${x2 + 10}" y1="${yR}" x2="${x2 + 160}" y2="${yR}" stroke-dasharray="4 3"/>`
      + `<text x="${x2 + 164}" y="${yR + 4}" class="dl">V<tspan class="ix" dy="3">Rd,cc</tspan><tspan dy="-3"> = ${fmt(c.VRdcc * 1000, 0)}</tspan></text>`;
    /* Interaktion */
    const x3 = 500, ox = x3 + 30, oy = 190, R = 140;
    s += `<text x="${x3}" y="20" class="ttl-u">Interaktion</text><text x="${x3}" y="36" class="dl">(T/T<tspan class="ix" dy="3">Rd</tspan><tspan dy="-3">)² + (V/V</tspan><tspan class="ix" dy="3">Rd</tspan><tspan dy="-3">)² ≤ 1</tspan></text>`;
    s += `<path class="sg pos" d="M${ox} ${oy}h${R}A${R} ${R} 0 0 0 ${ox} ${oy - R}z"/>`;
    s += `<line class="bb-gnd" x1="${ox}" y1="${oy}" x2="${ox + R + 14}" y2="${oy}"/><line class="bb-gnd" x1="${ox}" y1="${oy}" x2="${ox}" y2="${oy - R - 10}"/>`;
    s += `<text x="${ox + R + 14}" y="${oy + 14}" text-anchor="end" class="dl">V/V<tspan class="ix" dy="3">Rd,max</tspan></text><text x="${ox + 4}" y="${oy - R - 2}" class="dl">T/T<tspan class="ix" dy="3">Rd,max</tspan></text>`;
    const px = ox + Math.min(1.2, c.VEd / c.VRd) * R, py = oy - Math.min(1.2, c.TEd / c.TRd) * R;
    s += `<circle cx="${px}" cy="${py}" r="5" class="${c.eta <= 1 ? "pt-ok" : "pt-bad"}" fill="currentColor"/><text x="${px + 8}" y="${py - 6}" class="sgv ${c.eta <= 1 ? "pos" : "neg"}">${fmt(c.eta, 2)}</text>`;
    return s;
  }
  if (B.system === "kreuz"){
    /* Stab 2 entlang y (Spitze y = 0, Wand y = L), Stab 1 entlang x bei y = l_2: kurzer Arm −x, langer Arm +x */
    const L = c.L, l2 = c.l2, a1 = c.a1, a2 = c.a2, g1 = c.g1, g2 = c.g2;
    const V2 = y => c.Q2 + g2 * y + (y > l2 + 1e-9 ? c.F1 : 0), M2 = y => -c.Q2 * y - g2 * y * y / 2 - c.F1 * Math.max(0, y - l2);
    const N = 50, ys = [], s1 = [], s2 = [];
    for (let i = 0; i <= N; i++){ ys.push(i / N * L); s1.push(i / N * a1); s2.push(i / N * a2); }
    const tafel = (x0, titel, einheit, fn, max) => {
      const o = 0.5 * Math.max(L, a1 + a2);
      const S = isoRaum([[0, 0, o], [0, 0, -o], [0, L + 0.3, o], [0, L + 0.3, -o], [-a1, l2, o], [-a1, l2, -o], [a2, l2, o], [a2, l2, -o]], [x0 + 6, 44, 210, 156]);
      let t = `<text x="${x0}" y="20" class="ttl-u">${titel}</text><text x="${x0}" y="36" class="dl">[${einheit}]</text>`;
      t += fn(S, o / max) + S.linie([0, L, 0], [0, 0, 0], "bb-beam") + S.linie([-a1, l2, 0], [a2, l2, 0], "bb-beam");
      const [wx, wy] = S.P(0, L, 0);
      return t + `<rect x="${wx - 4}" y="${wy - 16}" width="7" height="26" fill="url(#bb-hatch)"/><line class="bb-gnd" x1="${wx - 4}" y1="${wy - 16}" x2="${wx - 4}" y2="${wy + 10}"/>`;
    };
    const f2 = (S, f, k, cls) => S.poly([[0, 0, 0], ...ys.map(y => [0, y, f(y) * k]), [0, L, 0]], "sg " + cls);
    const fa = (S, f, k, cls, kurz) => { const arr = kurz ? s1 : s2, aa = kurz ? a1 : a2, sg = kurz ? -1 : 1;
      return S.poly([[sg * aa, l2, 0], ...arr.map(q => [sg * (aa - q), l2, f(q) * k]), [0, l2, 0]], "sg " + cls); };
    const w = (S, p, t, cls, an = "start", dx = 4, dy = 0) => S.text(p, t, "sgv " + cls, an, dx, dy);
    const mV = Math.max(c.V, 1), mM = Math.max(c.M, 1), mT = Math.max(c.T, 1);
    s += tafel(14, "Querkraft", "kN", (S, k) => f2(S, y => -V2(y), k, "pos") + fa(S, q => -(c.Q1 + g1 * q), k, "pos", true) + fa(S, q => -g1 * q, k, "pos", false)
      + w(S, [0, L, -c.V * k], fmt(c.V, 0), "pos", "end", -6, 4), mV);
    s += tafel(254, "Biegemoment", "kNm", (S, k) => f2(S, y => -M2(y), k, "neg") + fa(S, q => c.Q1 * q + g1 * q * q / 2, k, "neg", true) + fa(S, q => g1 * q * q / 2, k, "neg", false)
      + w(S, [0, L, c.M * k], fmt(-c.M, 0), "neg", "end", -6, 0), mM);
    s += tafel(494, "Torsionsmoment", "kNm", (S, k) => S.poly([[0, l2, 0], [0, l2, c.T * k], [0, L, c.T * k], [0, L, 0]], "sg neg")
      + w(S, [0, (l2 + L) / 2, c.T * k], fmt(-c.T, 1), "neg", "end", -6, -4), mT);
    return s;
  }
  if (B.system === "kragarm"){
    /* Isometrie wie im Aufgabenblatt: Kragbalken entlang y (Wand bei y = l_K), Endausleger entlang x */
    const lK = c.lK, lE = c.lE, a = c.a, gE = c.gE, gK = c.gK, Q = c.QEd;
    const VEnd = q => gE * q + (q > a + 1e-9 ? Q : 0), MEnd = q => -gE * q * q / 2 - Q * Math.max(0, q - a);
    const VKr = y => c.VE + gK * y, MKr = y => -gK * y * y / 2 - c.VE * y;
    const N = 40, qE = [], yK = [];
    for (let i = 0; i <= N; i++){ qE.push(i / N * lE); yK.push(i / N * lK); }
    const tafel = (x0, titel, einheit, fn, max) => {
      const o = 0.5 * Math.max(lK, lE);
      const S = isoRaum([[0, 0, o], [0, 0, -o], [0, lK + 0.3, o], [0, lK + 0.3, -o], [lE, 0, o], [lE, 0, -o]], [x0 + 6, 44, 210, 156]);
      let t = `<text x="${x0}" y="20" class="ttl-u">${titel}</text><text x="${x0}" y="36" class="dl">[${einheit}]</text>`;
      t += fn(S, o / max) + S.linie([0, lK, 0], [0, 0, 0], "bb-beam") + S.linie([0, 0, 0], [lE, 0, 0], "bb-beam");
      const [wx, wy] = S.P(0, lK, 0);
      return t + `<rect x="${wx - 4}" y="${wy - 16}" width="7" height="26" fill="url(#bb-hatch)"/><line class="bb-gnd" x1="${wx - 4}" y1="${wy - 16}" x2="${wx - 4}" y2="${wy + 10}"/>`;
    };
    const fE = (S, f, k, cls) => S.poly([[lE, 0, 0], ...qE.map(q => [lE - q, 0, f(q) * k]), [0, 0, 0]], "sg " + cls);
    const fK = (S, f, k, cls) => S.poly([[0, 0, 0], ...yK.map(y => [0, y, f(y) * k]), [0, lK, 0]], "sg " + cls);
    const w = (S, p, t, cls, an = "start", dx = 4, dy = 0) => S.text(p, t, "sgv " + cls, an, dx, dy);
    const mV = Math.max(c.VK, 1), mM = Math.max(c.MK, Math.abs(c.ME), 1), mT = Math.max(c.T, 1);
    /* Querkraft positiv unten (blau); Momente negativ oben (rot) */
    s += tafel(14, "Querkraft", "kN", (S, k) => fE(S, q => -VEnd(q), k, "pos") + fK(S, y => -VKr(y), k, "pos")
      + w(S, [0, 0, -c.VE * k], fmt(c.VE, 1), "pos", "start", 6, 12) + w(S, [0, lK, -c.VK * k], fmt(c.VK, 1), "pos", "end", -6, 4), mV);
    s += tafel(254, "Biegemoment", "kNm", (S, k) => fE(S, q => -MEnd(q), k, "neg") + fK(S, y => -MKr(y), k, "neg")
      + w(S, [lE * 0.15, 0, -MEnd(lE * 0.85) * k], fmt(c.ME, 1), "neg", "start", 4, -8) + w(S, [0, lK, c.MK * k], fmt(-c.MK, 1), "neg", "end", -6, 0), mM);
    s += tafel(494, "Torsionsmoment", "kNm", (S, k) => S.poly([[0, 0, 0], [0, 0, c.T * k], [0, lK, c.T * k], [0, lK, 0]], "sg neg")
      + w(S, [0, lK * 0.5, c.T * k], fmt(-c.T, 1), "neg", "end", -6, -4), mT);
    return s;
  }
  if (B.system === "balken"){
    const l = c.leff, q = c.gd + c.qd, xs = []; for (let i = 0; i <= 40; i++) xs.push(i / 40 * l);
    const tafel = (x0, titel, einheit, fn, max) => {
      const o = 0.32 * l, S = oblRaum([[0, 0, o * 1.15], [0, 0, -o * 1.15], [l, 0, o * 1.15], [l, 0, -o * 1.15]], [x0 + 18, 48, 190, 148]);
      return `<text x="${x0}" y="20" class="ttl-u">${titel}</text><text x="${x0}" y="36" class="dl">[${einheit}]</text>` + fn(S, o / max) + S.linie([0, 0, 0], [l, 0, 0], "bb-beam");
    };
    const fl = (S, pk, cls) => S.poly([[pk[0][0], 0, 0], ...pk.map(([x, v]) => [x, 0, v]), [pk[pk.length - 1][0], 0, 0]], "sg " + cls);
    const w = (S, x, z, t, cls, a = "start", dx = 4, dy = 0) => S.text([x, 0, z], t, "sgv " + cls, a, dx, dy);
    s += tafel(14, "Querkraft", "kN", (S, k) => fl(S, [[0, -c.V * k], [l / 2, 0]], "pos") + fl(S, [[l / 2, 0], [l, c.V * k]], "neg")
      + w(S, 0, -c.V * k, fmt(c.V, 1), "pos", "end", -4, 4) + w(S, l, c.V * k, fmt(-c.V, 1), "neg", "start", 5, 4), c.V);
    s += tafel(254, "Biegemoment", "kNm", (S, k) => fl(S, xs.map(x => [x, -q * x * (l - x) / 2 * k]), "pos")
      + w(S, l / 2, -c.M * k, fmt(c.M, 1), "pos", "middle", 0, 16), c.M);
    s += tafel(494, "Torsionsmoment", "kNm", (S, k) => fl(S, [[0, c.T * k], [l / 2, 0]], "neg") + fl(S, [[l / 2, 0], [l, -c.T * k]], "pos")
      + w(S, 0, c.T * k, fmt(-c.T, 2), "neg", "start", 4, -4) + w(S, l, -c.T * k, fmt(c.T, 2), "pos", "start", 5, 4), c.T);
    return s;
  }
  if (B.system !== "kern"){
    const l = c.l, xm = l / 2, A = c.A, Vm = A - c.p * xm, MK = c.F * c.e;
    const Mx = x => A * x - c.p * x * x / 2 - c.F * Math.max(0, x - xm);
    const xs = []; for (let i = 0; i <= 40; i++) xs.push(i / 40 * l);
    const tafel = (x0, titel, einheit, fn, max, extra = "") => {
      const o = 0.32 * l;
      const S = oblRaum([[0, 0, o * 1.15], [0, 0, -o * 1.15], [l, 0, o * 1.15], [l, 0, -o * 1.15], [xm, c.e * 2.4, 0]], [x0 + 18, 44, 190, 156]);
      const sk = o / max;
      let t = `<text x="${x0}" y="20" class="ttl-u">${titel}</text><text x="${x0}" y="36" class="dl">[${einheit}]</text>`;
      t += fn(S, sk) + S.linie([0, 0, 0], [l, 0, 0], "bb-beam") + S.linie([xm, 0, 0], [xm, c.e * 2.4, 0], "bb-beam") + extra;   /* Konsole quer zur Achse */
      return t;
    };
    const flaeche = (S, pkte, cls) => S.poly([[pkte[0][0], 0, 0], ...pkte.map(([x, v]) => [x, 0, v]), [pkte[pkte.length - 1][0], 0, 0]], "sg " + cls);
    const wert = (S, x, z, t, cls, anchor = "start", dx = 4, dy = 0) => S.text([x, 0, z], t, "sgv " + cls, anchor, dx, dy);
    const mV = Math.max(Math.abs(A), Math.abs(Vm)), mM = Math.max(Mx(xm), MK), mT = Math.abs(c.T);
    /* Querkraft: positiv nach unten (blau), negativ nach oben (rot), Sprung um F in Feldmitte */
    s += tafel(14, "Querkraft", "kN", (S, k) => flaeche(S, [[0, -A * k], [xm, -Vm * k]], "pos") + flaeche(S, [[xm, (c.F - Vm) * k], [l, A * k]], "neg")
      + wert(S, 0, -A * k, fmt(A, 0), "pos", "end", -4, 4) + wert(S, xm, -Vm * k, fmt(Vm, 0), "pos", "end", -4, 12)
      + wert(S, xm, (c.F - Vm) * k, fmt(-(c.F - Vm), 0), "neg", "start", 9, 4) + wert(S, l, A * k, fmt(-A, 0), "neg", "start", 5, 4), mV);
    /* Biegemoment: positiv unten (blau); Konsole: Kragmoment F·e (rot, quer zum Träger) */
    s += tafel(254, "Biegemoment", "kNm", (S, k) => flaeche(S, xs.map(x => [x, -Mx(x) * k]), "pos")
      + S.poly([[xm, 0, 0], [xm, c.e * 2.4, 0], [xm, 0, MK * k]], "sg neg") + wert(S, xm, -Mx(xm) * k, fmt(Mx(xm), 0), "pos", "middle", 0, 16)
      + S.text([xm, 0, MK * k], fmt(-MK, 0), "sgv neg", "end", -4, 2), mM);
    /* Torsion: links negativ (rot), rechts positiv (blau) */
    s += tafel(494, "Torsionsmoment", "kNm", (S, k) => flaeche(S, [[0, c.T * k], [xm, c.T * k]], "neg") + flaeche(S, [[xm, -c.T * k], [l, -c.T * k]], "pos")
      + wert(S, 0, c.T * k, fmt(-c.T, 1), "neg", "start", 4, -4) + wert(S, l, -c.T * k, fmt(c.T, 1), "pos", "start", 5, 4), mT);
    return s;
  }
  /* Aussteifungskern: Treppenverläufe über die Höhe */
  const n = 5, H = 168, y0 = 196, hp = H / n;
  const spalte = (x0, titel, einheit, werte, cls, links, kurve = false) => {
    const max = Math.max(...werte.map(Math.abs)), sk = 58 / max, xa = links ? x0 + 104 : x0 + 22, sg = links ? -1 : 1;
    let t = `<text x="${x0}" y="18" class="ttl-u">${titel}</text><text x="${x0}" y="32" class="dl">[${einheit}]</text>`;
    const pts = [[xa, y0 - H]];
    if (kurve){ for (let i = 50; i >= 0; i--){ const z = i / 50 * n; let m = 0; for (let j = 1; j <= n; j++) m += Math.max(0, j - z) * c.H * c.hs; pts.push([xa + sg * m * sk, y0 - z * hp]); } }
    else { for (let i = n; i >= 1; i--){ const w = sg * Math.abs(werte[i - 1]) * sk; pts.push([xa + w, y0 - i * hp], [xa + w, y0 - (i - 1) * hp]); } }
    pts.push([xa, y0]);
    t += `<polygon class="sg ${cls}" points="${pts.map(p => p.join(",")).join(" ")}"/>`;
    t += `<line class="bb-beam" x1="${xa}" y1="${y0}" x2="${xa}" y2="${y0 - H}"/><rect x="${xa - 20}" y="${y0}" width="40" height="7" fill="url(#bb-hatch)"/><line class="bb-gnd" x1="${xa - 20}" y1="${y0}" x2="${xa + 20}" y2="${y0}"/>`;
    for (let i = 1; i <= n; i++){
      const v = kurve ? werte[i - 1] : werte[i - 1], xv = xa + (links ? -1 : 1) * Math.abs(v) * sk, yv = kurve ? y0 - (i - 1) * hp : y0 - (i - 0.5) * hp;
      t += `<text x="${links ? xv - 4 : xv + 4}" y="${yv + 4}" text-anchor="${links ? "end" : "start"}" class="sgv ${cls}">${fmt(v, 0)}</text>`;
    }
    return t;
  };
  const N = [], V = [], M = [], T = [];
  for (let i = 1; i <= n; i++){ const ob = n - i + 1; N.push(-c.F * ob); V.push(c.H * ob); T.push(c.Tg * ob); let m = 0; for (let j = i; j <= n; j++) m += (j - (i - 1)) * c.H * c.hs; M.push(-m); }
  s += spalte(8, "Normalkraft", "kN", N, "neg", true) + spalte(180, "Querkraft", "kN", V, "pos", false)
     + spalte(352, "Biegemoment", "kNm", M, "neg", true, true) + spalte(560, "Torsionsmoment", "kNm", T, "pos", false);
  return s;
}

function svgKern(c, chg){
  const k = id => chg(id) ? "chg" : "";
  let s = BB_DEFS;
  /* Gesamtgebäude: fünf Decken, Stützenraster, Kern an der Stirnseite (ausmittig) */
  const hs = c.hs, a = c.a, t = c.t, Lx = 20, Ly = 12, yk0 = (Ly - a) / 2, n = 5, d = 0.25;
  const I = isoRaum([[0, 0, 0], [Lx, 0, 0], [0, Ly, 0], [Lx, Ly, n * hs + 1], [0, 0, n * hs + 1.2]], [14, 36, 404, 254]);
  s += `<text x="20" y="24" class="ttl">Gesamtgebäude</text>`;
  s += I.poly([[0, 0, 0], [Lx, 0, 0], [Lx, Ly, 0], [0, Ly, 0]], "iso-boden");
  const stuetzen = []; for (const x of [5, 10, 15, 20]) for (const y of [0, 6, 12]) stuetzen.push([x, y]);
  const decke = z => { /* Deckenplatte als Quader, Kernbereich wird vom Kern selbst überdeckt */
    return I.quader(0, Lx, 0, Ly, z - d, z, "decke"); };
  for (let i = 1; i <= n; i++){
    const z0 = (i - 1) * hs, z1 = i * hs - d;
    stuetzen.forEach(([x, y]) => s += I.linie([x, y, z0], [x, y, z1], "iso-st"));
    s += I.quader(0, a, yk0, yk0 + a, z0, z1 + d, "kern");
    s += decke(i * hs);
    s += I.quader(0, a, yk0, yk0 + a, i * hs - d, i * hs + 0.02, "kern");
  }
  s += I.quader(0, a, yk0, yk0 + a, n * hs, n * hs + 0.6, "kern");
  const [kx1, ky1] = I.P(0, yk0 + a / 2, n * hs + 0.6);
  s += `<line class="dim" x1="${kx1}" y1="${ky1}" x2="${kx1 - 26}" y2="${ky1 - 20}"/><text x="${kx1 - 30}" y="${ky1 - 23}" text-anchor="end" class="lbl">Aussteifungskern</text>`;
  for (let i = 1; i <= n; i++){ const [px, py] = I.P(Lx, 0, i * hs - hs / 2); s += `<text x="${px + 8}" y="${py + 4}" class="dl ${k("hs")}">${fmt(hs, 2)} m</text>`; }
  for (let i = 0; i <= n; i++){ const [px, py] = I.P(Lx, 0, i * hs); s += `<line class="dim" x1="${px + 2}" y1="${py}" x2="${px + 8}" y2="${py}"/>`; }

  /* statisches System: Kragarm mit Lasten je Geschoss */
  const S = isoRaum([[0, 0, 0], [-2.2, 0, n * hs], [1.4, 1.4, n * hs + 1.2], [1, -1, 0]], [440, 40, 200, 250]);
  s += `<text x="446" y="24" class="ttl">statisches System</text>`;
  s += S.poly([[-0.9, -0.9, 0], [0.9, -0.9, 0], [0.9, 0.9, 0], [-0.9, 0.9, 0]], "iso-boden");
  s += S.linie([0, 0, 0], [0, 0, n * hs], "bb-beam");
  for (let i = 1; i <= n; i++){
    const z = i * hs;
    s += S.linie([-2, 0, z], [-0.08, 0, z], "ld", "bb-pf");
    s += S.linie([0.25, -0.25, z + 1.1], [0.25, -0.25, z + 0.08], "ld", "bb-pf");
    const ring = []; for (let j = 0; j <= 24; j++){ const f = 0.5 + j / 24 * 4.6; ring.push([0.55 * Math.cos(f), 0.55 * Math.sin(f), z - 0.15]); }
    s += S.pfad(ring, "bb-tor", "bb-pk");
    if (i === n){
      s += S.text([-2, 0, z], bbIdx("H", "Ed"), "lt " + k("H"), "end", -4, 4) + S.text([0.25, -0.25, z + 1.1], bbIdx("F", "Ed"), "lt " + k("F"), "start", 5, 6)
        + S.text([0.55, 0, z - 0.15], bbIdx("T", "Ed"), "lt " + k("Tg"), "start", 8, 10);
    }
  }
  const [sx, sy0] = S.P(0, 0, 0);
  for (let i = 0; i < n; i++){ const ya = S.P(0, 0, i * hs)[1], yb = S.P(0, 0, (i + 1) * hs)[1]; s += bbKette([yb, ya], sx + 92, [""], false) + `<text x="${sx + 100}" y="${(ya + yb) / 2 + 4}" class="dl ${k("hs")}">${fmt(hs, 2)} m</text>`; }

  /* untere Reihe: Bemessungswerte und Querschnitt, maßstäblich in cm */
  s += `<line class="dim" x1="10" y1="302" x2="710" y2="302" style="opacity:.35"/><g transform="translate(0 300)">`;
  s += `<text x="20" y="40" class="ttl2">Bemessungswerte je Stockwerk</text>
    ${bbTxt(20, 64, "F", "Ed", `= ${fmt(c.F, 0)} kN`, k("F"))}
    ${bbTxt(20, 86, "H", "Ed", `= ${fmt(c.H, 0)} kN`, k("H"))}
    ${bbTxt(20, 108, "T", "Ed", `= ${fmt(c.Tg, 0)} kNm`, k("Tg"))}
    <text x="20" y="146" class="ttl2">an der Einspannung</text>
    ${bbTxt(20, 170, "M", "Ed", `= ${fmt(c.M, 0)} kNm`, "res-t")}
    ${bbTxt(20, 192, "T", "Ed", `= ${fmt(c.T, 0)} kNm`, "res-t")}
    ${bbTxt(20, 214, "V", "Ed", `= ${fmt(c.V, 0)} kN`, "res-t")}
    ${bbTxt(20, 236, "N", "Ed", `= ${fmt(c.N, 0)} kN`, "res-t")}`;
  const sc = 196 / 2.2, x0 = 420, y0 = 52, A = c.a * sc, tw = c.t * sc;
  s += `<text x="${x0}" y="30" class="ttl">Querschnitt Aussteifungskern</text>`;
  const ringQ = `M${x0} ${y0}h${A}v${A}h${-A}z M${x0 + tw} ${y0 + tw}v${A - 2 * tw}h${A - 2 * tw}v${-(A - 2 * tw)}z`;
  s += `<path class="conc" fill-rule="evenodd" d="${ringQ}"/><path class="hatchf" fill-rule="evenodd" d="${ringQ}"/>`;
  const ix = x0 + tw + 10, iy = y0 + tw + 22;
  s += `<text x="${ix}" y="${iy}" class="in">Beton:</text><text x="${ix}" y="${iy + 17}" class="in ${k("beton") || k("xk")}">${esc(c.beton)}; ${esc(c.xk)}</text>
    <text x="${ix}" y="${iy + 42}" class="in">Bewehrung:</text><text x="${ix}" y="${iy + 59}" class="in">B500 A</text>`;
  const kt = k("t"), ka = k("a");
  s += bbKette([x0, x0 + tw, x0 + A - tw, x0 + A], y0 + A + 16, [bbCm(c.t), bbCm(c.a - 2 * c.t), bbCm(c.t)], true, [kt, ka || kt, kt]);
  s += bbKette([x0, x0 + A], y0 + A + 38, [bbCm(c.a)], true, [ka]);
  s += bbKette([y0, y0 + tw, y0 + A - tw, y0 + A], x0 + A + 16, [bbCm(c.t), bbCm(c.a - 2 * c.t), bbCm(c.t)], false, [kt, ka || kt, kt]);
  s += bbKette([y0, y0 + A], x0 + A + 38, [bbCm(c.a)], false, [ka]);
  s += `<text x="${x0}" y="${y0 + A + 62}" class="dl">Maße in cm</text>`;
  return s + `</g>`;
}

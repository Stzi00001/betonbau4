/* ---------- Lernspiele: Ablauf sortieren, Formel-Puzzle, Was wäre wenn?, Begriffe (Kreuzworträtsel/Bingo), Duell ---------- */

/* zufällig, aber reproduzierbar (für das Duell auf zwei Geräten) */
function rng(seed){ let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const shuffleR = (a, r) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const pick = a => a[Math.floor(Math.random() * a.length)];
const md = s => String(s);                      /* Text mit $…$ – wird von MathJax gesetzt, sonst unverändert */
function spielKopf(titel, info){ return `<p class="note sp-info">${info}</p>`; }

/* ======================= 2 · Ablauf sortieren ======================= */
/* Nur Folgen, deren Reihenfolge sich aus der Rechnung ergibt: jeder Schritt verwendet einen Wert des vorigen */
function stepIds(st){ return (st.werte || []).map(w => w.id); }
function stepRefs(st){
  const txt = [...(st.werte || []).map(w => w.expr || ""), ...[st.einsetzen, st.formel].flat().map(x => typeof x === "string" ? x : x?.t || "")].join(" ");
  return new Set([...txt.matchAll(/#?([A-Za-z_][A-Za-z0-9_]*)/g)].map(m => m[1]));
}
function ketten(schritte, minL = 3){
  const out = []; let lauf = [schritte[0]];
  for (let i = 1; i <= schritte.length; i++){
    const st = schritte[i], prev = schritte[i - 1];
    const dep = st && stepIds(prev).some(id => stepRefs(st).has(id));
    if (dep) lauf.push(st); else { if (lauf.length >= minL) out.push(lauf); lauf = [st]; }
  }
  return out;
}
function ablaufListe(t){
  if (t._ablauf) return t._ablauf;
  const L = [], add = (titel, quelle, steps) => { const s = steps.map(x => x.titel); if (new Set(s).size === s.length) L.push({titel, quelle, schritte: s}); };
  (t.ablaeufe || []).forEach(a => L.push({titel: a.titel, quelle: a.quelle || "", schritte: a.schritte}));
  (t.aufgaben || []).forEach(a => ketten(a.schritte).forEach(k => add("Übungsaufgabe: " + a.titel, "Übungsaufgaben", k)));
  (t.buchbeispiele?.beispiele || []).forEach(B => {
    const q = B.quelle || t.buchbeispiele.quelle;
    ketten(B.schritte, 3).forEach(k => add(`${B.titel}: ${k[0].abschnitt}`, `${q}, ab S. ${k[0].seite}`, k));
  });
  return (t._ablauf = L);
}
function Ablauf(t, el){
  const L = ablaufListe(t);
  let punkte = store.get("ablauf-" + t.id, {r: 0, n: 0}), A, karten, gewaehlt, fertig;
  function neu(){
    A = pick(L);
    let s = A.schritte;
    if (s.length > 7){ const i = Math.floor(Math.random() * (s.length - 6)); s = s.slice(i, i + 7); }
    karten = shuffle(s.map((x, k) => ({x, k})));
    if (karten.every((c, i) => c.k === i)) karten.reverse();
    gewaehlt = []; fertig = false; draw();
  }
  function draw(){
    const n = karten.length;
    el.innerHTML = `${spielKopf("", "Tippe die Schritte in der richtigen Reihenfolge an. Ein gewählter Schritt lässt sich durch erneutes Antippen wieder entfernen.")}
      <div class="sp-head"><div><span class="label">${esc(A.quelle)}</span><h3>${md(esc(A.titel))}</h3></div><span class="label">Richtig sortiert: ${punkte.r} von ${punkte.n}</span></div>
      <div class="ab-grid">
        <div><span class="label">Schritte</span><div class="ab-pool">${karten.map((c, i) => gewaehlt.includes(i) ? "" : `<button type="button" class="ab-card" data-i="${i}">${md(esc(c.x))}</button>`).join("") || '<p class="note">Alle Schritte gewählt.</p>'}</div></div>
        <div><span class="label">Deine Reihenfolge</span><ol class="ab-list">${gewaehlt.map((i, pos) => {
          const ok = fertig ? karten[i].k === pos : null;
          return `<li><button type="button" class="ab-card ab-sel ${ok === true ? "ok" : ok === false ? "no" : ""}" data-j="${pos}">${md(esc(karten[i].x))}</button>${ok === false ? `<span class="ab-soll">richtig: ${md(esc(karten.find(c => c.k === pos).x))}</span>` : ""}</li>`; }).join("")}</ol></div>
      </div>
      <div class="row">${fertig ? `<button class="btn" id="ab-neu">Nächster Ablauf</button>` : `<button class="btn" id="ab-chk" ${gewaehlt.length < n ? "disabled" : ""}>Prüfen</button><button class="btn ghost" id="ab-reset">Zurücksetzen</button><button class="btn ghost" id="ab-skip">Anderer Ablauf</button>`}
        <span class="label" id="ab-msg"></span></div>`;
    tex(el);
    if (!fertig){
      el.querySelectorAll(".ab-pool .ab-card").forEach(b => b.onclick = () => { gewaehlt.push(+b.dataset.i); draw(); });
      el.querySelectorAll(".ab-list .ab-card").forEach(b => b.onclick = () => { gewaehlt.splice(+b.dataset.j, 1); draw(); });
      $("#ab-reset").onclick = () => { gewaehlt = []; draw(); };
      $("#ab-skip").onclick = neu;
      $("#ab-chk").onclick = () => {
        fertig = true; const r = gewaehlt.filter((i, pos) => karten[i].k === pos).length, alle = r === n;
        punkte.n++; if (alle) punkte.r++; store.set("ablauf-" + t.id, punkte); draw();
        $("#ab-msg").textContent = alle ? "Alles in der richtigen Reihenfolge!" : `${r} von ${n} Positionen richtig.`;
        $("#ab-msg").className = "label " + (alle ? "sp-ok" : "sp-no");
      };
    } else $("#ab-neu").onclick = neu;
  }
  neu();
}

/* ======================= 6 · Formel-Puzzle ======================= */
const GRIECH = new Set("alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi rho sigma tau phi varphi chi psi omega Gamma Delta Theta Lambda Sigma Phi Psi Omega varnothing".split(" "));
function gruppe(s, i){ /* s[i] === "{" → Index nach der passenden Klammer */
  let d = 0;
  for (let j = i; j < s.length; j++){ if (s[j] === "\\"){ j++; continue; } if (s[j] === "{") d++; else if (s[j] === "}" && --d === 0) return j + 1; }
  return s.length;
}
function formelTeile(f){
  const out = [], fix = x => { if (out.length && out[out.length - 1].fix) out[out.length - 1].s += x; else out.push({fix: true, s: x}); };
  const anhang = i => { /* Index-/Exponentgruppen an ein Atom anhängen */
    while (i < f.length && (f[i] === "_" || f[i] === "^" || f[i] === "'")){
      if (f[i] === "'"){ i++; continue; }
      i++;
      if (f[i] === "{") i = gruppe(f, i);
      else if (f[i] === "\\"){ i++; while (/[A-Za-z]/.test(f[i] || "")) i++; }
      else i++;
    }
    return i;
  };
  let i = 0;
  while (i < f.length){
    const c = f[i];
    if (c === "\\"){
      let j = i + 1; while (/[A-Za-z]/.test(f[j] || "")) j++;
      const name = f.slice(i + 1, j);
      if (!name){ fix(f.slice(i, i + 2)); i += 2; continue; }
      if (GRIECH.has(name)){ const e = anhang(j); out.push({s: f.slice(i, e)}); i = e; continue; }
      if (["text", "mathrm", "operatorname", "textrm", "mathbf"].includes(name) && f[j] === "{"){ const e = gruppe(f, j); fix(f.slice(i, e)); i = e; continue; }
      if (name === "begin" || name === "end"){ const e = f[j] === "{" ? gruppe(f, j) : j; fix(f.slice(i, e)); i = e; continue; }
      let e = j; while (f[e] === "_" || f[e] === "^"){ e++; e = f[e] === "{" ? gruppe(f, e) : e + 1; }
      fix(f.slice(i, e)); i = e; continue;
    }
    if (/[A-Za-z]/.test(c)){ const e = anhang(i + 1); out.push({s: f.slice(i, e)}); i = e; continue; }
    if (/[0-9]/.test(c)){
      let e = i; while (e < f.length && (/[0-9]/.test(f[e]) || f.startsWith("{,}", e) && /[0-9]/.test(f[e + 3] || ""))) e += f.startsWith("{,}", e) ? 3 : 1;
      out.push({s: f.slice(i, e)}); i = e; continue;
    }
    if (c === "_" || c === "^"){ let e = i + 1; e = f[e] === "{" ? gruppe(f, e) : e + 1; fix(f.slice(i, e)); i = e; continue; }
    fix(c); i++;
  }
  return out;
}
function puzzleFormeln(t){
  return (t.formeln || []).map(f => ({f, teile: formelTeile(f.f)})).filter(x => { const n = x.teile.filter(p => !p.fix).length; return n >= 3 && n <= 11; });
}
function Puzzle(t, el){
  const P = puzzleFormeln(t), alleAtome = [...new Set(P.flatMap(x => x.teile.filter(p => !p.fix).map(p => p.s)))];
  let F, slots, kacheln, pos, fehler, stand = store.get("puzzle-" + t.id, {r: 0, n: 0});
  function neu(){
    F = pick(P); slots = F.teile.filter(p => !p.fix).map(p => p.s); pos = 0; fehler = 0;
    const falsch = shuffle(alleAtome.filter(a => !slots.includes(a))).slice(0, Math.min(3, Math.max(2, Math.round(slots.length / 3))));
    kacheln = shuffle([...slots.map(s => ({s, frei: true})), ...falsch.map(s => ({s, frei: true, falsch: true}))]);
    draw();
  }
  function formel(){
    let k = 0;
    return F.teile.map(p => { if (p.fix) return p.s; const i = k++; return i < pos ? `{${p.s}}` : i === pos ? `\\boxed{\\;?\\;}` : `\\square`; }).join("");
  }
  function draw(){
    const fertig = pos >= slots.length;
    el.innerHTML = `${spielKopf("", "Setze die Formel zusammen: Tippe die Bausteine in der Reihenfolge an, in der sie in der Formel stehen (von links nach rechts, bei Brüchen erst Zähler, dann Nenner).")}
      <div class="sp-head"><div><span class="label">${esc(F.f.teil ? ((t.teile || []).find(x => x.id === F.f.teil)?.titel || "") : "")}</span><h3>${esc(F.f.name)}</h3></div><span class="label">Fehlerfrei gelöst: ${stand.r} von ${stand.n}</span></div>
      <div class="pz-formel">$\\displaystyle ${fertig ? F.f.f : formel()}$</div>
      ${fertig ? `<p class="note">${md(esc(F.f.e || ""))}</p>` : `<div class="pz-tiles">${kacheln.map((k, i) => k.frei ? `<button type="button" class="pz-tile" data-i="${i}">$${k.s}$</button>` : "").join("")}</div>`}
      <div class="row">${fertig ? `<button class="btn" id="pz-neu">Nächste Formel</button><span class="label ${fehler ? "sp-no" : "sp-ok"}">${fehler ? `${fehler} Fehlgriff${fehler > 1 ? "e" : ""}` : "Fehlerfrei!"}</span>`
        : `<button class="btn ghost" id="pz-tipp">Tipp: nächster Baustein</button><button class="btn ghost" id="pz-skip">Andere Formel</button><span class="label">Fehlgriffe: ${fehler}</span>`}</div>`;
    tex(el);
    if (fertig){ $("#pz-neu").onclick = neu; return; }
    el.querySelectorAll(".pz-tile").forEach(b => b.onclick = () => {
      const k = kacheln[+b.dataset.i];
      if (k.s === slots[pos]){ k.frei = false; pos++; if (pos >= slots.length){ stand.n++; if (!fehler) stand.r++; store.set("puzzle-" + t.id, stand); } draw(); }
      else { fehler++; b.classList.remove("shake"); void b.offsetWidth; b.classList.add("shake", "no"); el.querySelector(".row .label:last-child").textContent = `Fehlgriffe: ${fehler}`; }
    });
    $("#pz-tipp").onclick = () => { fehler++; const i = kacheln.findIndex(k => k.frei && k.s === slots[pos]); el.querySelector(`.pz-tile[data-i="${i}"]`)?.classList.add("hint"); };
    $("#pz-skip").onclick = neu;
  }
  neu();
}

/* ======================= 8 · Was wäre wenn? ======================= */
function buchRechnen(B, p){
  const ctx = {...MATHCTX, ...BUCHFN, ...B.konstanten, ...p}, dg = {};
  B.eingaben.forEach(e => dg[e.id] = e.d ?? 0);
  compute(B.schritte, ctx, dg);
  return ctx;
}
function Wasware(t, el){
  const BB = t.buchbeispiele.beispiele;
  let F, stand = store.get("wasware-" + t.id, {r: 0, n: 0});
  function frage(){
    for (let v = 0; v < 60; v++){
      const B = pick(BB), base = Object.fromEntries(B.eingaben.map(e => [e.id, e.wert]));
      const num = B.eingaben.filter(e => e.typ !== "auswahl"), erg = (B.ergebnisse || []).filter(x => !/^\s*$/.test(x.wert));
      if (!num.length || !erg.length) continue;
      const e = pick(num), x = pick(erg), dir = Math.random() < 0.5 ? -1 : 1;
      const neuW = grenze(e, dir), p2 = {...base, [e.id]: neuW};
      let a, b;
      try { a = evalExpr(x.wert, buchRechnen(B, base)); b = evalExpr(x.wert, buchRechnen(B, p2)); } catch(err){ continue; }
      if (!Number.isFinite(a) || !Number.isFinite(b) || Math.abs(a) < 1e-12) continue;
      const rel = (b - a) / Math.abs(a), art = Math.abs(rel) < 0.005 ? "gleich" : rel > 0 ? "steigt" : "sinkt";
      if (art === "gleich" && Math.random() < 0.6) continue;            /* nicht zu viele „bleibt gleich“ */
      return {B, e, x, dir, alt: e.wert, neu: neuW, a, b, rel, art};
    }
    return null;
  }
  function neu(){ F = frage(); draw(null); }
  function draw(antwort){
    if (!F){ el.innerHTML = `<p class="note">Für dieses Thema lassen sich keine Fragen bilden.</p>`; return; }
    const pct = (F.neu / F.alt - 1) * 100, einheit = esc(F.x.einheit || "");
    const opts = [["steigt", "↑ steigt"], ["sinkt", "↓ sinkt"], ["gleich", "≈ bleibt gleich"]];
    const faktor = Math.abs(F.rel * 100 / pct);
    el.innerHTML = `${spielKopf("", "Erst tippen, dann rechnen lassen: Wie reagiert das Ergebnis, wenn sich ein Eingangswert ändert? „Bleibt gleich“ heißt: weniger als 0,5 % Änderung.")}
      <div class="sp-head"><div><span class="label">${esc(F.B.quelle || t.buchbeispiele.quelle)} · ${esc(F.B.titel)}</span>
        <h3>${F.e.label} ${F.dir > 0 ? "steigt" : "sinkt"} um ${fmt(Math.abs(pct), 0)} % (${fmt(F.alt, F.e.d)} → ${fmt(F.neu, F.e.d)} ${esc(F.e.einheit || "")}).</h3>
        <p class="ww-q">Was passiert mit <b>${esc(F.x.titel)}</b>?</p></div><span class="label">Richtig: ${stand.r} von ${stand.n}</span></div>
      <div class="ww-opts">${opts.map(([k, l]) => `<button type="button" class="btn ${antwort ? (k === F.art ? "good" : k === antwort ? "bad" : "ghost") : "ghost"}" data-k="${k}" ${antwort ? "disabled" : ""}>${l}</button>`).join("")}</div>
      ${antwort ? `<div class="panel ww-res"><p><b>${antwort === F.art ? "Richtig." : "Nicht ganz."}</b> ${esc(F.x.titel)}: ${fmt(F.a, F.x.d ?? 2)} → ${fmt(F.b, F.x.d ?? 2)} ${einheit} (${F.rel >= 0 ? "+" : "−"}${fmt(Math.abs(F.rel * 100), 1)} %).</p>
        <p class="note">${F.art === "gleich" ? "Der Eingangswert geht in dieses Ergebnis nicht oder kaum ein." : faktor > 1.15 ? `Das Ergebnis reagiert <b>überproportional</b> (etwa ${fmt(faktor, 1)}-fach) – der Wert geht z. B. quadratisch oder über mehrere Stellen ein.` : faktor < 0.85 ? `Das Ergebnis reagiert <b>unterproportional</b> (etwa ${fmt(faktor, 2)}-fach) – nur ein Teil hängt von diesem Wert ab oder er steht unter einer Wurzel.` : "Das Ergebnis ändert sich etwa im gleichen Verhältnis."}</p></div>
        <div class="row"><button class="btn" id="ww-neu">Nächste Frage</button></div>` : `<div class="row"><button class="btn ghost" id="ww-skip">Andere Frage</button></div>`}`;
    tex(el);
    if (antwort){ $("#ww-neu").onclick = neu; return; }
    $("#ww-skip").onclick = neu;
    el.querySelectorAll(".ww-opts button").forEach(b => b.onclick = () => { stand.n++; if (b.dataset.k === F.art) stand.r++; store.set("wasware-" + t.id, stand); draw(b.dataset.k); });
  }
  neu();
}

/* ======================= 11 · Begriffe: Kreuzworträtsel und Bingo ======================= */
const kwWort = w => w.toUpperCase().replace(/Ä/g, "AE").replace(/Ö/g, "OE").replace(/Ü/g, "UE").replace(/ß/g, "SS").replace(/[^A-Z]/g, "");
function kreuzwort(liste, n = 10){
  /* gierige Anordnung: längstes Wort zuerst, dann jedes Wort an einer passenden Kreuzung */
  let best = null;
  for (let versuch = 0; versuch < 60; versuch++){
    const woerter = shuffle(liste).slice(0, n + 4).map(b => ({...b, a: kwWort(b.w)})).filter(b => b.a.length >= 4 && b.a.length <= 16).sort((x, y) => y.a.length - x.a.length);
    const grid = new Map(), plaziert = [], key = (x, y) => x + "," + y;
    const setz = (b, x, y, dx, dy) => { for (let i = 0; i < b.a.length; i++) grid.set(key(x + dx * i, y + dy * i), b.a[i]); plaziert.push({...b, x, y, dx, dy}); };
    const passt = (b, x, y, dx, dy) => {
      let kreuz = 0;
      if (grid.has(key(x - dx, y - dy)) || grid.has(key(x + dx * b.a.length, y + dy * b.a.length))) return false;
      for (let i = 0; i < b.a.length; i++){
        const cx = x + dx * i, cy = y + dy * i, g = grid.get(key(cx, cy));
        if (g){ if (g !== b.a[i]) return false; kreuz++; }
        else if (grid.has(key(cx + dy, cy + dx)) || grid.has(key(cx - dy, cy - dx))) return false;
      }
      return kreuz > 0;
    };
    setz(woerter[0], 0, 0, 1, 0);
    for (const b of woerter.slice(1)){
      if (plaziert.length >= n) break;
      const opt = [];
      for (const p of plaziert) for (let i = 0; i < p.a.length; i++) for (let j = 0; j < b.a.length; j++){
        if (p.a[i] !== b.a[j]) continue;
        const dx = p.dy, dy = p.dx, x = p.x + p.dx * i - dx * j, y = p.y + p.dy * i - dy * j;
        if (passt(b, x, y, dx, dy)) opt.push([x, y, dx, dy]);
      }
      if (opt.length){ const [x, y, dx, dy] = pick(opt); setz(b, x, y, dx, dy); }
    }
    const xs = [...grid.keys()].map(k => +k.split(",")[0]), ys = [...grid.keys()].map(k => +k.split(",")[1]);
    const w = Math.max(...xs) - Math.min(...xs) + 1, h = Math.max(...ys) - Math.min(...ys) + 1;
    const schmal = window.innerWidth < 560, wert = plaziert.length * 100 - (schmal ? w * 25 + h : Math.max(w, h) * 3 + Math.abs(w - h));
    if (!best || wert > best.wert) best = {wert, plaziert: plaziert.map(p => ({...p, x: p.x - Math.min(...xs), y: p.y - Math.min(...ys)})), w, h};
  }
  /* Nummern nach Lesereihenfolge */
  const starts = [...new Set(best.plaziert.map(p => p.y * 1000 + p.x))].sort((a, b) => a - b);
  best.plaziert.forEach(p => p.nr = starts.indexOf(p.y * 1000 + p.x) + 1);
  return best;
}
function Begriffe(t, el){
  let modus = store.get("begriffe-modus", "kreuz");
  function kopf(){
    return `<div class="seg" id="bg-mod" role="group"><button type="button" data-m="kreuz" class="${modus === "kreuz" ? "on" : ""}">Kreuzworträtsel</button><button type="button" data-m="bingo" class="${modus === "bingo" ? "on" : ""}">Begriffe-Bingo</button></div>`;
  }
  function bindKopf(){ el.querySelectorAll("#bg-mod button").forEach(b => b.onclick = () => { modus = b.dataset.m; store.set("begriffe-modus", modus); start(); }); }
  function start(){ (modus === "kreuz" ? kreuz : bingo)(); }

  function kreuz(){
    const K = kreuzwort(t.begriffe, window.innerWidth < 560 ? 8 : 11);
    const zelle = new Map(); K.plaziert.forEach(p => { for (let i = 0; i < p.a.length; i++){ const k = (p.x + p.dx * i) + "," + (p.y + p.dy * i); zelle.set(k, {b: p.a[i], nr: zelle.get(k)?.nr}); } zelle.get(p.x + "," + p.y).nr = p.nr; });
    const waag = K.plaziert.filter(p => p.dx).sort((a, b) => a.nr - b.nr), senk = K.plaziert.filter(p => p.dy).sort((a, b) => a.nr - b.nr);
    let html = `<div class="kw-grid" style="grid-template-columns:repeat(${K.w}, var(--kw))">`;
    for (let y = 0; y < K.h; y++) for (let x = 0; x < K.w; x++){
      const z = zelle.get(x + "," + y);
      html += z ? `<label class="kw-z">${z.nr ? `<span>${z.nr}</span>` : ""}<input maxlength="1" data-b="${z.b}" data-x="${x}" data-y="${y}" autocomplete="off" autocapitalize="characters" spellcheck="false"></label>` : `<i></i>`;
    }
    html += `</div>`;
    const hin = (L, tt) => `<div><h4>${tt}</h4><ol class="kw-hin">${L.map(p => `<li value="${p.nr}">${md(esc(p.h))} <span class="label">(${p.a.length})</span></li>`).join("")}</ol></div>`;
    el.innerHTML = `${kopf()}${spielKopf("", "Umlaute als AE, OE, UE, ß als SS. Mit der Tastatur springt der Cursor weiter; Pfeiltasten wechseln das Feld.")}
      <div class="kw-wrap" style="--kw:${Math.max(16, Math.min(34, Math.floor(((el.clientWidth || 360) - 4 - 2 * K.w) / K.w)))}px">${html}<div class="kw-hints">${hin(waag, "Waagerecht")}${hin(senk, "Senkrecht")}</div></div>
      <div class="row"><button class="btn" id="kw-chk">Prüfen</button><button class="btn ghost" id="kw-show">Lösung zeigen</button><button class="btn ghost" id="kw-neu">Neues Rätsel</button><span class="label" id="kw-msg"></span></div>`;
    tex(el); bindKopf();
    let richtung = "x";
    const inp = (x, y) => el.querySelector(`.kw-z input[data-x="${x}"][data-y="${y}"]`);
    el.querySelectorAll(".kw-z input").forEach(i => {
      i.addEventListener("focus", () => { const x = +i.dataset.x, y = +i.dataset.y; if (!inp(x + 1, y) && !inp(x - 1, y)) richtung = "y"; else if (!inp(x, y + 1) && !inp(x, y - 1)) richtung = "x"; });
      i.addEventListener("input", () => {
        i.value = kwWort(i.value).slice(-1); i.classList.remove("ok", "no");
        if (i.value){ const x = +i.dataset.x, y = +i.dataset.y, n = richtung === "x" ? inp(x + 1, y) : inp(x, y + 1); n?.focus(); }
      });
      i.addEventListener("keydown", ev => {
        const x = +i.dataset.x, y = +i.dataset.y, m = {ArrowRight: [1, 0], ArrowLeft: [-1, 0], ArrowDown: [0, 1], ArrowUp: [0, -1]}[ev.key];
        if (m){ ev.preventDefault(); richtung = m[0] ? "x" : "y"; inp(x + m[0], y + m[1])?.focus(); }
        if (ev.key === "Backspace" && !i.value){ (richtung === "x" ? inp(x - 1, y) : inp(x, y - 1))?.focus(); }
      });
    });
    $("#kw-chk").onclick = () => { let r = 0, n = 0, leer = 0;
      el.querySelectorAll(".kw-z input").forEach(i => { n++; if (!i.value){ leer++; i.classList.remove("ok", "no"); return; } const ok = i.value === i.dataset.b; i.classList.toggle("ok", ok); i.classList.toggle("no", !ok); if (ok) r++; });
      $("#kw-msg").textContent = r === n ? "Alles richtig – Rätsel gelöst!" : `${r} von ${n} Feldern richtig${leer ? `, ${leer} leer` : ""}.`; $("#kw-msg").className = "label " + (r === n ? "sp-ok" : ""); };
    $("#kw-show").onclick = () => el.querySelectorAll(".kw-z input").forEach(i => { if (i.value !== i.dataset.b){ i.value = i.dataset.b; i.classList.add("zeig"); } });
    $("#kw-neu").onclick = kreuz;
  }

  function bingo(){
    const n = t.begriffe.length >= 16 ? 4 : 3, feld = shuffle(t.begriffe).slice(0, n * n);
    const ruf = shuffle([...feld, ...shuffle(t.begriffe.filter(b => !feld.includes(b))).slice(0, Math.round(n * 1.5))]);
    let k = 0, fehler = 0, markiert = new Set(), bingoDa = false, aussetzen = 0;
    const linien = []; for (let i = 0; i < n; i++){ linien.push([...Array(n)].map((_, j) => i * n + j)); linien.push([...Array(n)].map((_, j) => j * n + i)); }
    linien.push([...Array(n)].map((_, j) => j * n + j)); linien.push([...Array(n)].map((_, j) => j * n + n - 1 - j));
    function draw(msg = ""){
      const b = ruf[k];
      el.innerHTML = `${kopf()}${spielKopf("", "Zu jeder Beschreibung den passenden Begriff im Feld antippen. Steht er nicht im Feld, auf „Nicht im Feld“ tippen. Eine volle Reihe, Spalte oder Diagonale ist ein Bingo.")}
        <div class="bi-ruf panel">${b ? `<span class="label">Beschreibung ${k + 1} von ${ruf.length}</span><p>${md(esc(b.h))}</p>` : `<p><b>Alle Beschreibungen durch.</b></p>`}</div>
        <div class="bi-grid" style="grid-template-columns:repeat(${n}, 1fr)">${feld.map((f, i) => `<button type="button" class="bi-z ${markiert.has(i) ? "on" : ""}" data-i="${i}" ${markiert.has(i) || !b ? "disabled" : ""}>${esc(f.w)}</button>`).join("")}</div>
        <div class="row">${b ? `<button class="btn ghost" id="bi-nicht">Nicht im Feld</button>` : ""}<button class="btn ghost" id="bi-neu">Neues Spiel</button><span class="label">Fehler: ${fehler}</span><span class="label ${msg.startsWith("B") ? "sp-ok" : msg ? "sp-no" : ""}">${msg}</span></div>`;
      tex(el); bindKopf();
      el.querySelectorAll(".bi-z").forEach(z => z.onclick = () => {
        const i = +z.dataset.i;
        if (feld[i] === ruf[k]){ markiert.add(i); k++; const neuB = !bingoDa && linien.some(l => l.every(x => markiert.has(x))); if (neuB) bingoDa = true; draw(neuB ? "BINGO! 🎉" : ""); }
        else { fehler++; draw(`Falsch – „${feld[i].w}“ passt nicht.`); }
      });
      if ($("#bi-nicht")) $("#bi-nicht").onclick = () => { if (feld.includes(ruf[k])){ fehler++; draw(`Doch – „${ruf[k].w}“ steht im Feld.`); } else { k++; draw(""); } };
      $("#bi-neu").onclick = bingo;
    }
    draw();
  }
  start();
}

/* ======================= 12 · Duell ======================= */
const DUELL_N = 10, DUELL_T = 20;
const B32 = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ";
const code32 = (n, len) => { let s = ""; for (let i = 0; i < len; i++){ s = B32[n % 32] + s; n = Math.floor(n / 32); } return s; };
const zahl32 = s => [...s.toUpperCase()].reduce((a, c) => a * 32 + Math.max(0, B32.indexOf(c)), 0);
function duellFragen(t, seed){
  const r = rng(seed), Q = shuffleR(t.quiz.map(normQuiz), r).slice(0, DUELL_N);
  return Q.map(q => { const f = shuffleR([...(q.falsch.mittel || []), ...(q.falsch.schwer || []), ...(q.falsch.leicht || [])], r).slice(0, 3);
    const a = shuffleR([q.r, ...f], r); return {f: q.f, a, r: a.indexOf(q.r), erkl: q.erkl}; });
}
function Duell(t, el){
  let name = store.get("duell-name", "");
  function start(){
    el.innerHTML = `${spielKopf("", `Gleiche ${DUELL_N} Quizfragen für beide. Richtige Antwort 100 Punkte plus bis zu 50 Punkte für Schnelligkeit (${DUELL_T} s je Frage).`)}
      <div class="du-wahl">
        <div class="panel"><h3>Auf einem Gerät</h3><p>Zwei Spieler antworten abwechselnd auf dieselbe Frage – die Antwort des anderen bleibt verdeckt.</p>
          <div class="du-namen"><input id="du-p1" placeholder="Spieler 1" value="${esc(name)}"><input id="du-p2" placeholder="Spieler 2"></div>
          <button class="btn" id="du-lokal">Duell starten</button></div>
        <div class="panel"><h3>Auf zwei Geräten</h3><p>Einer startet und schickt den Duell-Code, der andere gibt ihn ein. Am Ende tauscht ihr eure Ergebnis-Codes aus.</p>
          <div class="row"><button class="btn" id="du-neu">Neues Duell</button></div>
          <div class="du-namen"><input id="du-code" placeholder="Duell-Code, z. B. 7KQ2M" autocapitalize="characters" maxlength="6"><button class="btn ghost" id="du-join">Beitreten</button></div></div>
      </div>`;
    $("#du-lokal").onclick = () => { const n1 = $("#du-p1").value.trim() || "Spieler 1", n2 = $("#du-p2").value.trim() || "Spieler 2"; store.set("duell-name", n1); lokal([n1, n2]); };
    $("#du-neu").onclick = () => fern(Math.floor(Math.random() * 32 ** 5));
    $("#du-join").onclick = () => { const c = $("#du-code").value.trim().toUpperCase().replace(/[^0-9A-Z]/g, ""); if (c.length >= 5) fern(zahl32(c.slice(0, 5))); };
  }
  function frageHtml(q, i, extra = ""){
    return `<div class="sp-head"><span class="label">Frage ${i + 1} von ${DUELL_N}</span>${extra}</div>
      <div class="panel du-frage"><p>${md(esc(q.f))}</p></div>
      <div class="du-opts">${q.a.map((a, k) => `<button type="button" class="du-opt" data-k="${k}"><b>${"ABCD"[k]}</b> ${md(esc(a))}</button>`).join("")}</div>`;
  }
  function timer(cb){
    const t0 = performance.now(), bar = $("#du-zeit i");
    const id = setInterval(() => { const s = (performance.now() - t0) / 1000; if (bar) bar.style.width = Math.max(0, 100 - s / DUELL_T * 100) + "%"; if (s >= DUELL_T){ clearInterval(id); cb(-1, DUELL_T); } }, 100);
    return k => { clearInterval(id); cb(k, (performance.now() - t0) / 1000); };
  }
  const punkte = (ok, s) => ok ? 100 + Math.round(50 * Math.max(0, 1 - s / DUELL_T)) : 0;

  /* --- ein Gerät, abwechselnd --- */
  function lokal(namen){
    const Q = duellFragen(t, Math.floor(Math.random() * 2 ** 31)), P = [0, 0], R = [[], []];
    let i = 0;
    function zug(s){
      el.innerHTML = `<div class="du-ueber panel"><p><b>${esc(namen[s])}</b> ist dran${s ? " – Bildschirm weitergeben, nicht spicken!" : "."}</p><button class="btn" id="du-los">Bereit</button></div>`;
      $("#du-los").onclick = () => {
        el.innerHTML = frageHtml(Q[i], i, `<span class="label">${esc(namen[s])}</span>`) + `<div class="du-zeit" id="du-zeit"><i></i></div>`; tex(el);
        const fertig = timer((k, sek) => { R[s][i] = {k, ok: k === Q[i].r, p: punkte(k === Q[i].r, sek)}; P[s] += R[s][i].p; s === 0 ? zug(1) : aufloesen(); });
        el.querySelectorAll(".du-opt").forEach(b => b.onclick = () => fertig(+b.dataset.k));
      };
    }
    function aufloesen(){
      const q = Q[i];
      el.innerHTML = frageHtml(q, i) + `<div class="panel"><p>${namen.map((n, s) => `<b>${esc(n)}</b>: ${R[s][i].k < 0 ? "keine Antwort" : "ABCD"[R[s][i].k]} ${R[s][i].ok ? `✓ +${R[s][i].p}` : "✗"}`).join(" · ")}</p>
        <p class="note">${md(esc(q.erkl || ""))}</p><p><b>Stand:</b> ${esc(namen[0])} ${P[0]} – ${P[1]} ${esc(namen[1])}</p></div>
        <div class="row"><button class="btn" id="du-weiter">${i + 1 < DUELL_N ? "Nächste Frage" : "Ergebnis"}</button></div>`;
      el.querySelectorAll(".du-opt").forEach((b, k) => { b.disabled = true; if (k === q.r) b.classList.add("ok"); });
      tex(el);
      $("#du-weiter").onclick = () => { i++; i < DUELL_N ? zug(0) : ende(); };
    }
    function ende(){
      const sieg = P[0] === P[1] ? "Unentschieden!" : `${esc(namen[P[0] > P[1] ? 0 : 1])} gewinnt! 🏆`;
      el.innerHTML = `<div class="panel du-end"><h3>${sieg}</h3><p>${esc(namen[0])}: <b>${P[0]}</b> Punkte (${R[0].filter(x => x.ok).length} richtig) · ${esc(namen[1])}: <b>${P[1]}</b> Punkte (${R[1].filter(x => x.ok).length} richtig)</p>
        <div class="row"><button class="btn" id="du-rev">Revanche</button><button class="btn ghost" id="du-menu">Zurück</button></div></div>`;
      $("#du-rev").onclick = () => lokal(namen); $("#du-menu").onclick = start;
    }
    zug(0);
  }

  /* --- zwei Geräte über Codes --- */
  function fern(seed){
    const code = code32(seed, 5), Q = duellFragen(t, seed + t.id.length * 7919);
    el.innerHTML = `<div class="panel du-ueber"><p>Duell-Code: <b class="du-code">${code}</b></p><p class="note">Schicke den Code deinem Gegner. Er öffnet dasselbe Thema und tippt ihn unter „Beitreten“ ein. Ihr könnt gleichzeitig oder nacheinander spielen.</p>
      <div class="row"><button class="btn" id="du-los">Spiel starten</button><button class="btn ghost" id="du-copy">Code kopieren</button></div></div>`;
    $("#du-copy").onclick = () => navigator.clipboard?.writeText(code).then(() => typeof toast === "function" && toast("Code kopiert"));
    $("#du-los").onclick = () => spielen(0);
    let P = 0, rich = 0;
    function spielen(i){
      el.innerHTML = frageHtml(Q[i], i, `<span class="label">${P} Punkte</span>`) + `<div class="du-zeit" id="du-zeit"><i></i></div>`; tex(el);
      const fertig = timer((k, sek) => {
        const ok = k === Q[i].r; P += punkte(ok, sek); if (ok) rich++;
        el.querySelectorAll(".du-opt").forEach((b, j) => { b.disabled = true; if (j === Q[i].r) b.classList.add("ok"); else if (j === k) b.classList.add("no"); });
        setTimeout(() => i + 1 < DUELL_N ? spielen(i + 1) : ende(), 1300);
      });
      el.querySelectorAll(".du-opt").forEach(b => b.onclick = () => fertig(+b.dataset.k));
    }
    function ende(){
      const pr = (seed + P * 31) % 32, mein = `${code}-${code32(P, 3)}${B32[pr]}`;
      el.innerHTML = `<div class="panel du-end"><h3>${P} Punkte</h3><p>${rich} von ${DUELL_N} richtig.</p>
        <p>Dein Ergebnis-Code: <b class="du-code">${mein}</b></p>
        <div class="du-namen"><input id="du-geg" placeholder="Ergebnis-Code des Gegners" autocapitalize="characters"><button class="btn" id="du-vgl">Vergleichen</button></div>
        <p id="du-sieg"></p><div class="row"><button class="btn ghost" id="du-menu">Zurück</button></div></div>`;
      $("#du-menu").onclick = start;
      $("#du-vgl").onclick = () => {
        const s = $("#du-geg").value.trim().toUpperCase().replace(/[^0-9A-Z]/g, ""), out = $("#du-sieg");
        if (s.length !== 9 || s.slice(0, 5) !== code){ out.textContent = "Der Code gehört nicht zu diesem Duell."; return; }
        const G = zahl32(s.slice(5, 8)); if (B32[(seed + G * 31) % 32] !== s[8]){ out.textContent = "Der Code ist ungültig (Tippfehler?)."; return; }
        out.innerHTML = P === G ? `<b>Unentschieden</b> – beide ${P} Punkte.` : P > G ? `<b>Du gewinnst! 🏆</b> ${P} : ${G}` : `<b>Knapp verloren.</b> ${P} : ${G}`;
      };
    }
  }
  start();
}

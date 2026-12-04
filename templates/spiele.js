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

/* ======================= 13 · Fehlerdetektiv ======================= */
/* Ein Rechenbeispiel mit Zufallswerten, in einem Schritt steckt ein typischer Klausurfehler (B.fehler), die folgenden
   Schritte rechnen konsequent mit (Folgefehler). Gesucht ist der erste falsche Schritt. */
function detektivPool(t){ return (t.buchbeispiele?.beispiele || []).flatMap(B => (B.fehler || []).map(f => ({B, f}))); }
function zufallsWerte(B){
  return Object.fromEntries(B.eingaben.map(e => {
    if (e.typ === "auswahl") return [e.id, e.wert];
    const lo = grenze(e, -1), hi = grenze(e, 1), n = Math.max(0, Math.round((hi - lo) / e.step));
    return [e.id, +(lo + Math.floor(Math.random() * (n + 1)) * e.step).toFixed(6)];
  }));
}
function rechneFehler(B, p, f){   /* f = null: richtig; sonst ab f.schritt mit den geänderten Ausdrücken */
  const ctx = {...MATHCTX, ...BUCHFN, ...B.konstanten, ...p}, dg = {};
  B.eingaben.forEach(e => dg[e.id] = e.d ?? 0);
  B.schritte.forEach((st, i) => {
    if (!cond(st, ctx)) return;
    for (const w of st.werte || []){
      if (!cond(w, ctx)) continue;
      ctx[w.id] = evalExpr(f && i === f.schritt && f.werte[w.id] ? f.werte[w.id] : w.expr, ctx);
      dg[w.id] = w.d ?? 2;
    }
  });
  return {ctx, dg};
}
function detektivSchritt(B, st, n, ctx, dg, ersetze = []){
  const anders = s => ersetze.reduce((a, [alt, neu]) => a.split(alt).join(neu), s);
  const f = lines(st.formel, ctx), e = lines(st.einsetzen, ctx).map(anders);
  const block = (arr, cls) => arr.length ? `<div class="${cls}">${arr.map(x => `<div>$\\displaystyle ${fill(x, ctx, dg, B.einheiten)}$</div>`).join("")}</div>` : "";
  return `<h4><span class="rw-n">${n}</span><span>${esc(st.titel)}</span></h4>${st.text ? `<p>${fill(st.text, ctx, dg)}</p>` : ""}${block(f, "rw-f")}${block(e, "rw-e")}`;
}
function Detektiv(t, el){
  const POOL = detektivPool(t);
  let R, stand = store.get("detektiv-" + t.id, {punkte: 0, runden: 0, gefunden: 0}), letzte = -1;
  function runde(){
    for (let v = 0; v < 80; v++){
      let k = Math.floor(Math.random() * POOL.length);
      if (POOL.length > 1 && k === letzte){ v--; continue; }
      const {B, f} = POOL[k], p = zufallsWerte(B);
      let ok, falsch;
      try { ok = rechneFehler(B, p, null); falsch = rechneFehler(B, p, f); } catch(e){ continue; }
      const unterschied = Object.keys(f.werte).some(id => { const a = ok.ctx[id], b = falsch.ctx[id];
        return Number.isFinite(a) && Number.isFinite(b) && Math.abs(b - a) > 0.004 * Math.max(Math.abs(a), 1e-9); });
      if (!unterschied || !cond(B.schritte[f.schritt], falsch.ctx)) continue;
      letzte = k;
      return {B, f, p, ok, falsch, versuche: 0, tipp: false, fertig: false, falscheWahl: new Set()};
    }
    return null;
  }
  function neu(){ R = runde(); zeichnen(); }
  function zeichnen(){
    if (!R){ el.innerHTML = `<p class="note">Für dieses Thema sind noch keine Fehleraufgaben hinterlegt.</p>`; return; }
    const {B, f, falsch} = R;
    let n = 0;
    const steps = B.schritte.map((st, i) => {
      if (!cond(st, falsch.ctx)) return "";
      n++;
      const cls = R.falscheWahl.has(i) ? "dt-no" : R.fertig && i === f.schritt ? "dt-ok" : "";
      return `<section class="rw-step dt-step ${cls}" data-i="${i}">${detektivSchritt(B, st, n, falsch.ctx, falsch.dg, i === f.schritt ? f.ersetze : [])}
        ${R.fertig ? "" : `<div class="row"><button type="button" class="btn ghost dt-hier" data-i="${i}" ${R.falscheWahl.has(i) ? "disabled" : ""}>Hier steckt der Fehler</button></div>`}
        <div class="dt-msg" id="dt-m-${i}"></div></section>`;
    }).join("");
    const ein = B.eingaben.map(e => `<span><b>${e.label}</b> ${e.typ === "auswahl" ? esc(R.p[e.id]) : fmt(R.p[e.id], e.d ?? 2) + " " + esc(e.einheit || "")}</span>`).join("");
    el.innerHTML = `${spielKopf("", "Ein Rechenweg aus den Übungen mit neuen Zahlen – in <b>einem</b> Schritt steckt ein typischer Klausurfehler. Die Schritte danach rechnen mit dem falschen Wert sauber weiter (Folgefehler). Finde den <b>ersten</b> falschen Schritt: Ansatz, eingesetzte Zahlen und Ergebnis prüfen.")}
      <div class="sp-head"><div><span class="label">${esc(B.quelle || t.buchbeispiele.quelle)} · ${esc(B.titel)}</span><h3>Wo steckt der Fehler?</h3></div>
        <span class="label">${stand.gefunden} von ${stand.runden} gefunden · ${stand.punkte} Punkte</span></div>
      <div class="panel dt-auf"><p>${B.aufgabe}</p><div class="dt-ein"><span class="label">Werte in diesem Fall</span>${ein}</div></div>
      ${R.tipp && !R.fertig ? `<p class="note dt-tipp">Tipp: Der Fehler steckt im Abschnitt <b>${esc(B.schritte[f.schritt].abschnitt)}</b>.</p>` : ""}
      <div class="rw dt-steps">${steps}</div>
      <div class="row">${R.fertig ? `<button class="btn" id="dt-neu">Nächster Fall</button>` : `<button class="btn ghost" id="dt-tipp" ${R.tipp ? "disabled" : ""}>Tipp (−1 Punkt)</button><button class="btn ghost" id="dt-auf">Auflösen</button><button class="btn ghost" id="dt-skip">Anderer Fall</button>`}</div>`;
    tex(el);
    if (R.fertig){ $("#dt-neu").onclick = () => { neu(); window.scrollTo(0, 0); }; aufloesung(); return; }
    $("#dt-tipp").onclick = () => { R.tipp = true; zeichnen(); };
    $("#dt-skip").onclick = () => { neu(); window.scrollTo(0, 0); };
    $("#dt-auf").onclick = () => ende(false);
    el.querySelectorAll(".dt-hier").forEach(b => b.onclick = () => waehlen(+b.dataset.i));
  }
  function waehlen(i){
    if (i === R.f.schritt){ ende(true); return; }
    R.versuche++; R.falscheWahl.add(i);
    const spaeter = i > R.f.schritt;
    const sec = el.querySelector(`.dt-step[data-i="${i}"]`);
    sec.classList.add("dt-no"); sec.querySelector(".dt-hier").disabled = true;
    $("#dt-m-" + i).innerHTML = `<p class="note">${spaeter ? "Hier sind die Zahlen zwar falsch – aber nur, weil ein Wert von <b>weiter oben</b> falsch hereinkommt. Der Rechenweg dieses Schritts selbst stimmt." : "Dieser Schritt ist richtig gerechnet."}</p>`;
    if (R.versuche >= 3) ende(false);
  }
  function ende(gefunden){
    const pkt = gefunden ? Math.max(1, 3 - R.versuche - (R.tipp ? 1 : 0)) : 0;
    stand.runden++; if (gefunden) stand.gefunden++; stand.punkte += pkt; store.set("detektiv-" + t.id, stand);
    R.fertig = true; R.gefunden = gefunden; R.pkt = pkt; zeichnen();
    el.querySelector(".dt-ok")?.scrollIntoView({block: "center", behavior: "smooth"});
  }
  function aufloesung(){
    const {B, f, ok} = R, st = B.schritte[f.schritt];
    const box = $("#dt-m-" + f.schritt);
    box.innerHTML = `<div class="panel dt-loes"><p><b>${R.gefunden ? `Gefunden! +${R.pkt} ${R.pkt === 1 ? "Punkt" : "Punkte"}` : "Hier steckte der Fehler"}: ${esc(f.titel)}.</b> ${esc(f.erkl)}</p>
      <span class="label">So wäre der Schritt richtig</span><div class="rw-step">${detektivSchritt(B, st, "✓", ok.ctx, ok.dg)}</div></div>`;
    tex(box);
  }
  neu();
}

/* ======================= 14 · Durchstanz-Planer ======================= */
/* Stütze und Aussparung im Grundriss verschieben: u1 (Rand abgeschnitten, Schatten der Öffnung abgezogen), β, v_Ed,
   v_Rd,c, v_Rd,max, Bügel, u_out und Reihen nach DIN EN 1992-1-1 mit NA wie im Skript. Linker und unterer Bildrand = freier Plattenrand. */
const PLANER_VORLAGEN = [
  {name: "Übung 5: Innenstütze B/2", beton: "C30/37", d: 0.17, a: 0.40, b: 0.40, VEd: 638.4, rho: 1.52, cx: 2.5, cy: 2.5},
  {name: "Übung 5: Randstütze B/1 (Aufgabenblatt)", beton: "C30/37", d: 0.17, a: 0.40, b: 0.40, VEd: 219.5, rho: 1.52, cx: 2.5, cy: 0.20,
   hinweis: "V_Ed näherungsweise mit den Auflagerfaktoren 1,143 (x) · 0,393 (y) aus q_Ed = 13,58 kN/m²; Stütze bündig am Rand angenommen. Zu B/1 liegt keine Lösung vor."},
  {name: "Flachdecke Bsp. 2: Mittelstütze 3/B", beton: "C40/50", d: 0.24, a: 0.70, b: 0.40, VEd: 1307, rho: 1.31, cx: 2.5, cy: 2.5},
  {name: "Flachdecke Bsp. 2: Randstütze 3/A", beton: "C40/50", d: 0.24, a: 0.40, b: 0.40, VEd: 495, rho: 0.79, cx: 0.20, cy: 2.5,
   hinweis: "V_Ed aus den Durchlauffaktoren der Übung (0,427 / 0,480 in x mit Randeinspannung, 1,137 / 1,194 in y); ρ_l aus a_sx = 11,3 und a_sy = 31,4 cm²/m."},
  {name: "Tiefgarage: Innenstütze", beton: "C25/30", d: 0.249, a: 0.30, b: 0.30, VEd: 696.2, rho: 0.50, cx: 2.5, cy: 2.5},
];
const PL_L = 5;   /* Ausschnitt 5 × 5 m */
function plKontur(P, r){
  const pts = [], hx = P.a / 2, hy = P.b / 2, E = [[hx, -hy, -Math.PI / 2], [hx, hy, 0], [-hx, hy, Math.PI / 2], [-hx, -hy, Math.PI]];
  E.forEach(([ex, ey, t0], k) => {
    const na = Math.max(2, Math.ceil(r * Math.PI / 2 / 0.01));
    for (let i = 0; i <= na; i++){ const w = t0 + i / na * Math.PI / 2; pts.push([P.cx + ex + r * Math.cos(w), P.cy + ey + r * Math.sin(w)]); }
    const [nx, ny, t1] = E[(k + 1) % 4], p0 = pts[pts.length - 1], p1 = [P.cx + nx + r * Math.cos(t1), P.cy + ny + r * Math.sin(t1)];
    const ns = Math.ceil(Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / 0.01);
    for (let i = 1; i < ns; i++) pts.push([p0[0] + (p1[0] - p0[0]) * i / ns, p0[1] + (p1[1] - p0[1]) * i / ns]);
  });
  return pts;
}
function plSchatten(P){   /* Winkelbereich der Aussparung, wenn sie höchstens 6d vom Stützenrand entfernt ist */
  if (!P.loch) return null;
  const dx = Math.max(0, Math.abs(P.ox - P.cx) - (P.a + P.lx) / 2), dy = Math.max(0, Math.abs(P.oy - P.cy) - (P.b + P.ly) / 2);
  const abst = Math.hypot(dx, dy);
  if (abst <= 1e-9) return {ueberlappt: true, abst};
  if (abst > 6 * P.d) return {weit: true, abst};
  const mitte = Math.atan2(P.oy - P.cy, P.ox - P.cx), wr = w => Math.atan2(Math.sin(w - mitte), Math.cos(w - mitte));
  const ws = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([sx, sy]) => wr(Math.atan2(P.oy + sy * P.ly / 2 - P.cy, P.ox + sx * P.lx / 2 - P.cx)));
  return {lo: Math.min(...ws), hi: Math.max(...ws), mitte, abst, wr};
}
function plAktiv(P, S, [x, y]){
  if (x < -1e-9 || y < -1e-9) return false;
  if (S && S.wr){ const w = S.wr(Math.atan2(y - P.cy, x - P.cx)); if (w >= S.lo && w <= S.hi) return false; }
  return true;
}
function plMessen(P, S, r){   /* Länge der wirksamen Kontur und Polylinien (wirksam / unwirksam) */
  const pts = plKontur(P, r), n = pts.length, akt = pts.map(q => plAktiv(P, S, q));
  let L = 0; const laeufe = [];
  let lauf = null;
  for (let i = 0; i <= n; i++){
    const j = i % n, a = akt[j];
    if (!lauf || lauf.a !== a){ if (lauf) { lauf.pts.push(pts[j]); laeufe.push(lauf); } lauf = {a, pts: [pts[j]]}; }
    else lauf.pts.push(pts[j]);
    if (i > 0 && akt[j] && akt[(i - 1) % n]) L += Math.hypot(pts[j][0] - pts[(i - 1) % n][0], pts[j][1] - pts[(i - 1) % n][1]);
  }
  if (lauf) laeufe.push(lauf);
  return {L, laeufe};
}
function plRechnen(P){
  const R = {}, d = P.d, fck = MATHCTX.FCK(P.beton), S = plSchatten(P);
  R.S = S;
  R.randL = P.cx - P.a / 2 < 2 * d - 1e-9; R.randU = P.cy - P.b / 2 < 2 * d - 1e-9;
  R.lage = R.randL && R.randU ? "Eckstütze" : R.randL || R.randU ? "Randstütze" : "Innenstütze";
  R.beta = R.randL && R.randU ? 1.5 : R.randL || R.randU ? 1.4 : 1.1;
  R.u1voll = 2 * (P.a + P.b) + 4 * Math.PI * d;
  const m1 = plMessen(P, S, 2 * d); R.u1 = m1.L; R.k1 = m1.laeufe;
  R.u0 = R.lage === "Innenstütze" ? 2 * (P.a + P.b) : R.lage === "Eckstütze" ? Math.min(3 * d, P.a + P.b)
       : (R.randL ? Math.min(P.b + 3 * d, P.b + 2 * P.a) : Math.min(P.a + 3 * d, P.a + 2 * P.b));
  R.CRd = R.lage === "Innenstütze" && R.u0 / d < 4 ? 0.12 * (0.1 * R.u0 / d + 0.6) : 0.12;
  R.k = Math.min(2, 1 + Math.sqrt(0.2 / d));
  R.rho = Math.min(P.rho / 100, 0.02, 0.5 * 0.85 * fck / 1.5 / 435);
  R.vmin = 0.035 * Math.pow(R.k, 1.5) * Math.sqrt(fck);
  R.vRc = Math.max(R.CRd * R.k * Math.cbrt(100 * R.rho * fck), R.vmin);
  R.vEd = R.u1 > 0 ? R.beta * P.VEd / 1000 / (R.u1 * d) : Infinity;
  R.vmax = 1.4 * R.vRc;
  R.fy = Math.min(435, 250 + 0.25 * d * 1000);
  R.Asw = Math.max(0, R.vEd - 0.75 * R.vRc) * R.u1 * d / (1.5 / 0.75 * R.fy) * 1e4;
  R.status = R.vEd <= R.vRc ? "ohne" : R.vEd <= R.vmax ? "buegel" : "zuviel";
  R.reihen = [];
  if (R.status === "buegel"){
    R.uout = R.beta * P.VEd / 1000 / (0.15 / 0.18 * R.vRc * d);
    let lo = 2 * d, hi = 12;
    if (plMessen(P, S, hi).L < R.uout) R.rout = NaN;
    else { for (let i = 0; i < 40; i++){ const m = (lo + hi) / 2; if (plMessen(P, S, m).L < R.uout) lo = m; else hi = m; } R.rout = hi; }
    if (Number.isFinite(R.rout)){
      R.kout = plMessen(P, S, R.rout).laeufe;
      R.n = Math.min(10, Math.max(2, Math.ceil((R.rout - 2 * d) / (0.75 * d) + 1 - 1e-9)));
      for (let i = 0; i < R.n; i++){ const r = 0.5 * d + i * 0.75 * d; R.reihen.push({r, A: (i === 0 ? 2.5 : i === 1 ? 1.4 : 1) * R.Asw, k: plMessen(P, S, r).laeufe}); }
    }
  }
  return R;
}
function Planer(t, el){
  let P = Object.assign({vorlage: 0, loch: false, lx: 0.40, ly: 0.60, ox: 3.3, oy: 2.5}, PLANER_VORLAGEN[0], store.get("planer", {}));
  const ziehen = {};
  const sk = 92, M = 30, X = x => M + x * sk, Y = y => M + (PL_L - y) * sk;
  const poly = pts => pts.map(([x, y]) => `${X(x).toFixed(1)},${Y(y).toFixed(1)}`).join(" ");
  el.innerHTML = `${spielKopf("", "Stütze und Aussparung mit dem Finger oder der Maus verschieben. Linker und unterer Rand des Ausschnitts sind <b>freie Plattenränder</b> – nah am Rand wird aus der Innen- eine Rand- oder Eckstütze. Gerechnet wird nach DIN EN 1992-1-1 mit NA wie im Skript (β konstant, Bügel).")}
    <div class="pl-grid">
      <div class="panel pl-plan"><svg id="pl-svg" viewBox="0 0 ${2 * M + PL_L * sk} ${2 * M + PL_L * sk}" role="img" aria-label="Grundriss mit Stütze, Rundschnitten und Aussparung"></svg>
        <div class="pl-leg"><span><i class="pl-l1"></i>u₁ wirksam</span><span><i class="pl-l0"></i>nicht wirksam</span><span><i class="pl-lo"></i>u_out</span><span><i class="pl-lr"></i>Bügelreihen</span></div></div>
      <div class="pl-side">
        <div class="panel pl-in">
          <label class="pl-f"><span class="label">Vorlage aus den Aufgaben</span><select id="pl-vor">${PLANER_VORLAGEN.map((v, i) => `<option value="${i}">${esc(v.name)}</option>`).join("")}<option value="-1">Eigene Werte</option></select></label>
          <p class="note" id="pl-hinw"></p>
          <div class="pl-2">
            <label class="pl-f"><span class="label">Beton</span><select id="pl-beton">${["C20/25", "C25/30", "C30/37", "C35/45", "C40/50", "C45/55", "C50/60"].map(b => `<option>${b}</option>`).join("")}</select></label>
            <label class="pl-f"><span class="label">V_Ed [kN]</span><input type="number" id="pl-VEd" step="1" min="10"></label>
            <label class="pl-f"><span class="label">Nutzhöhe d [cm]</span><input type="number" id="pl-d" step="0.5" min="10" max="60"></label>
            <label class="pl-f"><span class="label">ρ_l [%]</span><input type="number" id="pl-rho" step="0.05" min="0.1" max="2"></label>
            <label class="pl-f"><span class="label">Stütze a (x) [cm]</span><input type="number" id="pl-a" step="5" min="20" max="120"></label>
            <label class="pl-f"><span class="label">Stütze b (y) [cm]</span><input type="number" id="pl-b" step="5" min="20" max="120"></label>
            <label class="pl-f"><span class="label">Abstand Rand links [cm]</span><input type="number" id="pl-ex" step="1" min="0"></label>
            <label class="pl-f"><span class="label">Abstand Rand unten [cm]</span><input type="number" id="pl-ey" step="1" min="0"></label>
          </div>
          <label class="pl-chk"><input type="checkbox" id="pl-loch"> Aussparung in Stützennähe</label>
          <div class="pl-2" id="pl-lochm">
            <label class="pl-f"><span class="label">Breite x [cm]</span><input type="number" id="pl-lx" step="5" min="10" max="200"></label>
            <label class="pl-f"><span class="label">Höhe y [cm]</span><input type="number" id="pl-ly" step="5" min="10" max="200"></label>
          </div>
        </div>
        <div class="panel pl-out" id="pl-out"></div>
      </div>
    </div>`;
  const felder = {VEd: [1, 1], d: [100, 1], rho: [1, 1], a: [100, 1], b: [100, 1], lx: [100, 1], ly: [100, 1]};
  function eintragen(){
    $("#pl-vor").value = P.vorlage; $("#pl-beton").value = P.beton; $("#pl-loch").checked = P.loch;
    Object.entries(felder).forEach(([k, [f]]) => $("#pl-" + k).value = +(P[k] * f).toFixed(2));
    $("#pl-ex").value = +((P.cx - P.a / 2) * 100).toFixed(1); $("#pl-ey").value = +((P.cy - P.b / 2) * 100).toFixed(1);
    $("#pl-lochm").style.display = P.loch ? "" : "none";
    $("#pl-hinw").textContent = PLANER_VORLAGEN[P.vorlage]?.hinweis || "";
  }
  function begrenzen(){
    P.cx = Math.min(PL_L - P.a / 2, Math.max(P.a / 2, P.cx)); P.cy = Math.min(PL_L - P.b / 2, Math.max(P.b / 2, P.cy));
    P.ox = Math.min(PL_L - P.lx / 2, Math.max(P.lx / 2, P.ox)); P.oy = Math.min(PL_L - P.ly / 2, Math.max(P.ly / 2, P.oy));
  }
  function zeichnen(){
    begrenzen(); store.set("planer", P);
    const R = plRechnen(P), svg = $("#pl-svg");
    let s = `<defs><pattern id="pl-h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="currentColor" stroke-width="1.2"/></pattern></defs>`;
    s += `<rect class="pl-slab" x="${X(0)}" y="${Y(PL_L)}" width="${PL_L * sk}" height="${PL_L * sk}"/>`;
    for (let i = 1; i < PL_L; i++) s += `<line class="pl-gl" x1="${X(i)}" y1="${Y(0)}" x2="${X(i)}" y2="${Y(PL_L)}"/><line class="pl-gl" x1="${X(0)}" y1="${Y(i)}" x2="${X(PL_L)}" y2="${Y(i)}"/>`;
    s += `<rect x="${X(0) - 10}" y="${Y(PL_L)}" width="10" height="${PL_L * sk + 10}" fill="url(#pl-h)" opacity=".55"/><rect x="${X(0) - 10}" y="${Y(0)}" width="${PL_L * sk + 10}" height="10" fill="url(#pl-h)" opacity=".55"/>`;
    s += `<line class="pl-rand" x1="${X(0)}" y1="${Y(PL_L)}" x2="${X(0)}" y2="${Y(0)}"/><line class="pl-rand" x1="${X(0)}" y1="${Y(0)}" x2="${X(PL_L)}" y2="${Y(0)}"/>`;
    s += `<text class="pl-t" x="${X(0) + 6}" y="${Y(PL_L) + 16}">freier Rand</text><text class="pl-t" x="${X(PL_L) - 6}" y="${Y(0) - 8}" text-anchor="end">freier Rand</text>`;
    if (R.S && R.S.wr && !R.S.ueberlappt){
      const lang = 2.6 * P.d + Math.hypot(P.a, P.b);
      [R.S.lo, R.S.hi].forEach(w => { const a = R.S.mitte + w; s += `<line class="pl-tan" x1="${X(P.cx)}" y1="${Y(P.cy)}" x2="${X(P.cx + Math.cos(a) * (lang + R.S.abst + Math.hypot(P.lx, P.ly)))}" y2="${Y(P.cy + Math.sin(a) * (lang + R.S.abst + Math.hypot(P.lx, P.ly)))}"/>`; });
    }
    (R.kout || []).forEach(l => s += `<polyline class="pl-uout ${l.a ? "" : "aus"}" points="${poly(l.pts)}"/>`);
    R.reihen.forEach(rr => rr.k.forEach(l => { if (l.a) s += `<polyline class="pl-reihe" points="${poly(l.pts)}"/>`; }));
    R.k1.forEach(l => s += `<polyline class="pl-u1 ${l.a ? "" : "aus"}" points="${poly(l.pts)}"/>`);
    if (P.loch) s += `<g class="pl-drag" data-z="loch"><rect class="pl-loch" x="${X(P.ox - P.lx / 2)}" y="${Y(P.oy + P.ly / 2)}" width="${P.lx * sk}" height="${P.ly * sk}"/><path class="pl-x" d="M${X(P.ox - P.lx / 2)} ${Y(P.oy + P.ly / 2)}L${X(P.ox + P.lx / 2)} ${Y(P.oy - P.ly / 2)}M${X(P.ox + P.lx / 2)} ${Y(P.oy + P.ly / 2)}L${X(P.ox - P.lx / 2)} ${Y(P.oy - P.ly / 2)}"/></g>`;
    s += `<g class="pl-drag" data-z="stuetze"><rect class="pl-st" x="${X(P.cx - P.a / 2)}" y="${Y(P.cy + P.b / 2)}" width="${P.a * sk}" height="${P.b * sk}"/><circle cx="${X(P.cx)}" cy="${Y(P.cy)}" r="${Math.max(P.a, P.b) * sk / 2 + 14}" fill="transparent"/></g>`;
    s += `<text class="pl-t pl-u1t" x="${X(P.cx)}" y="${Y(P.cy + P.b / 2 + 2 * P.d) - 6}" text-anchor="middle">u₁ = ${fmt(R.u1, 2)} m</text>`;
    s += `<line class="pl-mass" x1="${X(0)}" y1="${Y(PL_L) - 14}" x2="${X(1)}" y2="${Y(PL_L) - 14}"/><text class="pl-t" x="${X(0.5)}" y="${Y(PL_L) - 18}" text-anchor="middle">1 m</text>`;
    svg.innerHTML = s;
    bindZiehen(svg);
    ausgabe(R);
  }
  function ausgabe(R){
    const ampel = {ohne: ["ok", "v_Ed ≤ v_Rd,c: keine Durchstanzbewehrung nötig"], buegel: ["warn", "v_Rd,c < v_Ed ≤ v_Rd,max: Bügel nötig"], zuviel: ["bad", "v_Ed > v_Rd,max: Platte, Stütze oder Beton ändern"]}[R.status];
    const zeile = (n, v, e = "", hint = "") => `<tr><th>${n}</th><td>${v}</td><td>${e}</td></tr>${hint ? `<tr class="pl-hint"><td colspan="3">${hint}</td></tr>` : ""}`;
    const lochTxt = !P.loch ? "" : R.S?.ueberlappt ? "Aussparung berührt die Stütze – so nicht zulässig, kein Abzug gerechnet." : R.S?.weit ? `Aussparung ${fmt(R.S.abst * 100, 0)} cm > 6d = ${fmt(6 * P.d * 100, 0)} cm vom Stützenrand: kein Abzug.` : `Aussparung ${fmt(R.S.abst * 100, 0)} cm ≤ 6d vom Stützenrand: Teil von u₁ zwischen den Tangenten ist unwirksam.`;
    const abzug = R.u1voll - R.u1;
    const util = (v, g) => `<div class="util"><i style="width:${Math.min(v / g, 1) * 100}%;background:var(${v <= g ? "--good" : "--bad"})"></i></div>`;
    $("#pl-out").innerHTML = `<div class="pl-amp ${ampel[0]}"><b>${R.lage}</b> · ${ampel[1]}</div>
      <table class="pl-tab">
      ${zeile("Lage, β", `${R.lage}, β = ${fmt(R.beta, 2)}`, "", R.lage === "Innenstütze" ? "Stütze weiter als 2d vom Rand entfernt." : "Der Rundschnitt im Abstand 2d erreicht den Rand und endet dort.")}
      ${zeile("u₀", fmt(R.u0, 2), "m", R.lage === "Innenstütze" ? `u₀/d = ${fmt(R.u0 / P.d, 2)} ${R.u0 / P.d < 4 ? "< 4 → C_Rd,c abgemindert" : "≥ 4 → C_Rd,c = 0,12"}` : "")}
      ${zeile("u₁", fmt(R.u1, 2), "m", abzug > 0.005 ? `voll ${fmt(R.u1voll, 2)} m, abgezogen ${fmt(abzug, 2)} m (${[R.lage !== "Innenstütze" ? "Rand" : "", P.loch && R.S?.wr ? "Aussparung" : ""].filter(Boolean).join(" und ")})` : "")}
      ${lochTxt ? `<tr class="pl-hint"><td colspan="3">${lochTxt}</td></tr>` : ""}
      ${zeile("v_Ed = β V_Ed/(u₁ d)", fmt(R.vEd, 3), "MN/m²")}
      ${zeile("v_Rd,c", fmt(R.vRc, 3), "MN/m²", `k = ${fmt(R.k, 2)}, ρ_l = ${fmt(R.rho * 100, 2)} %, v_min = ${fmt(R.vmin, 3)}`)}
      <tr><td colspan="3">${util(R.vEd, R.vRc)}<span class="label">v_Ed / v_Rd,c = ${fmt(R.vEd / R.vRc, 2)}</span></td></tr>
      ${zeile("v_Rd,max = 1,4 v_Rd,c", fmt(R.vmax, 3), "MN/m²")}
      <tr><td colspan="3">${util(R.vEd, R.vmax)}<span class="label">v_Ed / v_Rd,max = ${fmt(R.vEd / R.vmax, 2)}</span></td></tr>
      ${R.status === "buegel" ? `
      ${zeile("A_sw je Reihe", fmt(R.Asw, 2), "cm²", `s_r = 0,75d = ${fmt(0.75 * P.d * 100, 1)} cm, f_ywd,ef = ${fmt(R.fy, 0)} N/mm²`)}
      ${zeile("u_out", Number.isFinite(R.rout) ? fmt(R.uout, 2) : "–", "m", Number.isFinite(R.rout) ? `mit 0,15/0,18 · v_Rd,c; Abstand ${fmt(R.rout, 2)} m vom Stützenrand` : "Rundschnitt zu groß – Annahmen prüfen")}
      ${Number.isFinite(R.rout) ? zeile("Bügelreihen", R.n, "", R.reihen.map((r, i) => `R${i + 1}: ${fmt(r.A, 2)} cm²`).join(" · ")) : ""}` : ""}
      </table>
      <p class="note">Vereinfachungen: rechteckige Stütze, β konstant nach NA (1,10 / 1,40 / 1,50), Aussparung über die Tangenten vom Stützenmittelpunkt (Sonderfall l₁ > l₂ nicht berücksichtigt).</p>`;
  }
  function bindZiehen(svg){
    if (svg.dataset.gebunden) return; svg.dataset.gebunden = "1";
    svg.addEventListener("pointerdown", ev => {
      const g = ev.target.closest(".pl-drag"); if (!g) return;
      ev.preventDefault(); svg.setPointerCapture(ev.pointerId);
      const z = g.dataset.z, pt = punkt(svg, ev);
      ziehen.z = z; ziehen.dx = (z === "loch" ? P.ox : P.cx) - pt[0]; ziehen.dy = (z === "loch" ? P.oy : P.cy) - pt[1];
    });
    svg.addEventListener("pointermove", ev => {
      if (!ziehen.z) return;
      const q = punkt(svg, ev), nx = Math.round((q[0] + ziehen.dx) * 100) / 100, ny = Math.round((q[1] + ziehen.dy) * 100) / 100;
      if (ziehen.z === "loch"){ P.ox = nx; P.oy = ny; } else { P.cx = nx - P.a / 2 < 0.04 ? P.a / 2 : nx; P.cy = ny - P.b / 2 < 0.04 ? P.b / 2 : ny; }
      rahmen();
    });
    const los = () => { if (ziehen.z){ ziehen.z = null; eintragen(); } };
    svg.addEventListener("pointerup", los); svg.addEventListener("pointercancel", los);
  }
  let rq = 0;
  function rahmen(){ if (rq) return; rq = requestAnimationFrame(() => { rq = 0; zeichnen(); $("#pl-ex").value = +((P.cx - P.a / 2) * 100).toFixed(1); $("#pl-ey").value = +((P.cy - P.b / 2) * 100).toFixed(1); }); }
  function punkt(svg, ev){ const p = svg.createSVGPoint(); p.x = ev.clientX; p.y = ev.clientY; const q = p.matrixTransform(svg.getScreenCTM().inverse()); return [(q.x - M) / sk, PL_L - (q.y - M) / sk]; }
  $("#pl-vor").onchange = e => { const i = +e.target.value; P.vorlage = i; if (i >= 0) Object.assign(P, PLANER_VORLAGEN[i]); eintragen(); zeichnen(); };
  $("#pl-beton").onchange = e => { P.beton = e.target.value; P.vorlage = -1; eintragen(); zeichnen(); };
  $("#pl-loch").onchange = e => { P.loch = e.target.checked; if (P.loch){ P.ox = P.cx + P.a / 2 + 2.2 * P.d + P.lx / 2; P.oy = P.cy; } eintragen(); zeichnen(); };
  Object.entries(felder).forEach(([k, [f]]) => $("#pl-" + k).oninput = e => { const v = parseFloat(e.target.value); if (!Number.isFinite(v) || v <= 0) return; P[k] = v / f; P.vorlage = -1; $("#pl-vor").value = -1; $("#pl-hinw").textContent = ""; zeichnen(); });
  $("#pl-ex").oninput = e => { const v = parseFloat(e.target.value); if (Number.isFinite(v) && v >= 0){ P.cx = v / 100 + P.a / 2; zeichnen(); } };
  $("#pl-ey").oninput = e => { const v = parseFloat(e.target.value); if (Number.isFinite(v) && v >= 0){ P.cy = v / 100 + P.b / 2; zeichnen(); } };
  eintragen(); zeichnen();
}

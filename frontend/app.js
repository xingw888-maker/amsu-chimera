let DATA = null;

// Defense-in-depth: every value that originates from backend data is HTML-escaped
// before it touches innerHTML. The evidence is captured by us, but we never trust
// data into markup -- so a swapped/edited evidence file can't inject script.
function esc(v) {
  if (v === null || v === undefined) return "";
  return String(v)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

async function load() {
  const res = await fetch("/api/chimera");
  DATA = await res.json();
  if (DATA.error) { document.getElementById("narrative").textContent = "Error: " + DATA.error; return; }
  document.getElementById("narrative").textContent = DATA.narrative;  // textContent = safe
  renderLimbs();
  renderRegistry();
}

function toneClass(t) {
  return { pass:"b-pass", mixed:"b-mixed", stop:"b-stop", pending:"b-pending", hold:"b-hold" }[t] || "b-mixed";
}

function renderLimbs() {
  const el = document.getElementById("limbs");
  const { seismic, climate, ledger, a2a } = DATA.limbs;
  el.innerHTML = "";

  // Seismic card
  const winsHtml = seismic.windows.map(w => {
    if (!w.available) return `<div class="win"><span>${esc(w.id)} · ${esc(w.file)}</span><span class="bad">missing</span></div>`;
    const v = w.sha_verified === true ? `<span class="ok">SHA ✓</span>`
            : w.sha_verified === false ? `<span class="bad">SHA ✗</span>`
            : `<span>SHA —</span>`;
    const cov = w.coverage_fraction != null ? (w.coverage_fraction*100).toFixed(2)+"%" : "—";
    return `<div class="win"><span>${esc(w.id)} · coverage ${esc(cov)} · gaps ${esc(w.obspy_gaps ?? "—")}</span>${v}</div>`;
  }).join("");
  el.appendChild(card(`
    <h2>${esc(seismic.title)}</h2>
    <div class="tech">${esc(seismic.tech)}<br>${esc(seismic.station)}</div>
    <span class="badge ${seismic.status === 'PROBE_TECH_PASS' ? 'b-pass' : (seismic.status === 'SHA_MISMATCH' ? 'b-stop' : 'b-hold')}">${esc(seismic.status)}</span>
    ${winsHtml}
    <div class="notes">⚠ ${esc(seismic.honest_note)}</div>
    <button class="evbtn" onclick="openDrawer('seismic')">🔍 Evidence drawer</button>
  `));

  // Climate card
  const h = climate.headline;
  const notes = climate.honest_notes.map(n => `<li>${esc(n)}</li>`).join("");
  el.appendChild(card(`
    <h2>${esc(climate.title)}</h2>
    <div class="tech">${esc(climate.tech)}</div>
    <div class="metric">${esc(h.value)}</div>
    <div class="ci">${esc(h.metric)} · verdict "${esc(h.verdict)}"<br>
      Bootstrap interval station×year [${esc(h.bootstrap_station_year.join(", "))}]<br>
      year-block [${esc(h.bootstrap_year_block.join(", "))}]</div>
    <ul class="notes">${notes}</ul>
    <button class="evbtn" onclick="openDrawer('climate')">🔍 Evidence drawer</button>
  `));

  // Ledger card
  const pr = ledger.principles.map(p => `<li>${esc(p)}</li>`).join("");
  el.appendChild(card(`
    <h2>${esc(ledger.title)}</h2>
    <div class="tech">${esc(ledger.tech)}</div>
    <span class="badge b-pass">${esc(ledger.status)}</span>
    <ul class="notes">${pr}</ul>
    <button class="evbtn" onclick="openDrawer('ledger')">🔍 Evidence drawer</button>
  `));

  // A2A economy card (real two-agent commerce)
  if (a2a) {
    const scenes = (a2a.scenes || []).map(s => {
      const rej = s.kind === "rejection";
      const badge = rej
        ? `<span class="${s.rejection_verified ? 'ok' : 'bad'}">Rejected ${esc(s.http_status)}${s.rejection_verified ? ' ✓' : ''}</span>`
        : `<span class="ok">${esc(s.http_status)}</span>`;
      return `<div class="win"><span>${esc(s.headline)} · ${esc(s.proves)}</span>${badge}</div>`;
    }).join("");
    // narration text: escape first, THEN turn real newlines into <br>
    const nar = a2a.narration && a2a.narration.text
      ? `<div class="metric" style="font-size:14px;line-height:1.5;text-align:left">${esc(a2a.narration.text).replace(/\n/g, "<br>")}</div>
         <div class="ci">iFlytek ${esc(a2a.narration.model || "")} · ${a2a.narration.called ? "live call" : "not called"}` +
         (a2a.narration.usage ? ` · tokens ${esc(a2a.narration.usage.total_tokens)}` : "") + `</div>`
      : "";
    el.appendChild(card(`
      <h2>${esc(a2a.title)}</h2>
      <div class="tech">${esc(a2a.tech)}</div>
      <span class="badge b-pass">${esc(a2a.status)}</span>
      ${scenes}
      ${nar}
      <div class="notes">⚠ ${esc(a2a.honest_note)}</div>
      <button class="evbtn" onclick="openDrawer('a2a')">🔍 Evidence drawer</button>
    `));
  }
}

function card(html) { const d = document.createElement("div"); d.className = "card"; d.innerHTML = html; return d; }

function renderRegistry() {
  const el = document.getElementById("registry");
  el.innerHTML = DATA.honest_registry.map(r => `
    <div class="reg">
      <div class="line">${esc(r.line)}</div>
      <span class="badge ${toneClass(r.tone)}">${esc(r.status)}</span>
      <div class="note">${esc(r.note)}</div>
    </div>`).join("");
}

function openDrawer(which) {
  const d = DATA.limbs[which];
  document.getElementById("drawer-title").textContent = "Evidence drawer · " + d.title;  // textContent = safe
  let body = "";
  if (which === "seismic") {
    d.windows.filter(w => w.available).forEach(w => {
      body += `<div class="kv"><b>${esc(w.id)} · ${esc(w.file)} · ${esc(w.bytes.toLocaleString())} B</b>
        <div class="sha">live:   ${esc(w.sha256)}</div>
        <div class="sha">frozen: ${esc(w.sha256_frozen || "—")}</div>
        <span class="verif ${w.sha_verified?'b-pass':'b-stop'}">${w.sha_verified?'SHA match':'mismatch'}</span>
        &nbsp; ObsPy gaps ${esc(w.obspy_gaps)} · ${esc(w.obspy_gap_seconds)}s · start ${esc(w.utc_start||'—')}</div>`;
    });
    body += kv("Source (read-only)", d.evidence.source);
    body += kv("Receipt", d.evidence.receipt);
    body += kv("Generated UTC", d.evidence.generated_utc);
  } else if (which === "climate") {
    body += kv("Metric", d.headline.metric + " = " + d.headline.value + " · " + d.headline.verdict);
    body += kv("Bootstrap interval station×year", JSON.stringify(d.headline.bootstrap_station_year));
    body += kv("Bootstrap interval year-block", JSON.stringify(d.headline.bootstrap_year_block));
    body += kv("Source", d.evidence.source);
    body += kv("rows_sha16", d.evidence.rows_sha16);
    body += kv("Replay check", d.evidence.note);
  } else if (which === "a2a") {
    body += kv("Full real chain", `${d.evidence.steps_met}/${d.evidence.steps_total}  steps met (byte-level recording)`);
    body += kv("Capture mode", d.evidence.capture_mode);
    // Internal agent / collaboration / artifact UUIDs are not leaked (platform-internal
    // identifiers unrelated to proof); only the evidence-bearing delivered-file SHA256
    // is kept (file-integrity proof).
    body += kv("Delivered file SHA256", (d.evidence.actors || {}).delivered_sha256);
    (d.scenes || []).forEach(s => {
      const cls = s.kind === "rejection"
        ? (s.rejection_verified ? "b-pass" : "b-stop")
        : "b-pass";
      const tag = s.kind === "rejection" ? "Rejected as designed" : "Success";
      body += `<div class="kv"><b>[${esc(s.http_status)}] ${esc(s.headline)}</b>
        <span class="verif ${cls}">${tag}</span><br>
        <span style="color:#9aa">${esc(s.proves)}</span><br>
        <span class="sha">${esc(s.detail || "")}</span></div>`;
    });
    if (d.narration) {
      body += kv("iFlytek narration discipline", d.narration.discipline);
      body += kv("iFlytek original text", (d.narration.text || "").replace(/\n/g, " "));
    }
    body += kv("Source (read-only)", d.evidence.source);
    body += kv("Honest note", d.honest_note);
  } else {
    body += kv("Tech", d.tech);
    d.principles.forEach((p,i)=> body += kv("Principle "+(i+1), p));
    body += kv("Source", d.evidence.source);
    body += kv("Receipt highlights", d.evidence.note);
  }
  document.getElementById("drawer-body").innerHTML = body;
  document.getElementById("drawer").classList.add("open");
  document.getElementById("backdrop").classList.add("show");
}

// kv escapes the value; the key is a static label we control.
function kv(k, v) { return `<div class="kv"><b>${k}</b>${v === null || v === undefined ? "—" : esc(v)}</div>`; }
function closeDrawer() {
  document.getElementById("drawer").classList.remove("open");
  document.getElementById("backdrop").classList.remove("show");
}

load();

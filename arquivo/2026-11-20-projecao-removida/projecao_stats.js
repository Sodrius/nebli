(() => {
  // 20/11 (Davi: "a matemática não bate… quando vai estabilizar ou até onde vai aumentar"): projeção pelo FSRS card a
  // card, NEBLI inteiro, em revisões/dia. Cálculo em nebli/projecao_fsrs.py; esta página só desenha.
  const grid = document.querySelector('[class*="graphs-container"]') || document.querySelector('.graphs-container');
  const search = document.querySelector('#statisticsSearchText');
  if (!grid || typeof pycmd !== 'function') return;
  let panel = document.getElementById('nebli-projecao');
  if (panel) { panel._refresh?.(); return; }

  const pick = sel => document.querySelector(sel);
  const refH1 = [...grid.querySelectorAll('h1')][0];
  const refCard = refH1 ? refH1.closest('[class*="container"]') : null;
  const refSub = pick('[class*="subtitle"]');
  const refTip = pick('[class*="tooltip"]');
  const refGraph = pick('svg[class*="graph"]') || pick('[class*="graph"] svg');
  const cls = el => (el && el.className && typeof el.className === 'string') ? el.className : '';
  const store = {
    get(k, d) { try { const v = localStorage.getItem('nebli-proj-' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem('nebli-proj-' + k, JSON.stringify(v)); } catch (e) {} },
  };

  panel = document.createElement('div');
  panel.id = 'nebli-projecao';
  panel.className = cls(refCard?.parentElement && refCard.parentElement !== grid ? refCard.parentElement : null);
  const card = document.createElement('div');
  card.className = cls(refCard);
  if (!refCard) card.style.cssText = 'width:100%;background:var(--canvas-elevated);border:1px solid var(--border-subtle);border-radius:var(--border-radius-medium,10px);padding:1rem 1.75rem .75rem 1.25rem;box-sizing:border-box';
  const row = `class="np-row"`;
  card.innerHTML = `
    <style>
      #nebli-projecao .np-row{text-align:center;margin:.3em 0;display:flex;justify-content:center;align-items:center;flex-wrap:wrap;gap:.15em .2em}
      #nebli-projecao label{cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;margin:0 .35em}
      #nebli-projecao input[type=radio],#nebli-projecao input[type=checkbox]{margin-inline-end:.3em}
      #nebli-projecao input[type=number]{width:4.2em;margin:0 .3em;font:inherit;color:inherit;background:transparent;border:1px solid var(--border);border-radius:4px;padding:1px 4px}
      #nebli-projecao .np-sep{display:inline-block;width:1em}
      #nebli-projecao .np-link{cursor:pointer;text-decoration:underline;opacity:.7;margin-left:.2em}
      #nebli-projecao .np-sum-wrap{display:flex;justify-content:center}
      #nebli-projecao .np-sum td{padding:3px}
      #nebli-projecao .np-sum td:first-child{text-align:end;white-space:nowrap;vertical-align:top}
      #nebli-projecao .np-sum td:last-child{text-align:start}
      #nebli-projecao .np-dim{color:var(--fg-subtle)}
      #nebli-projecao .np-note{font-size:.85em;color:var(--fg-subtle);text-align:center;max-width:46em;margin:.6em auto 0;line-height:1.45}
    </style>
    <div class="position-relative"><h1 class="${cls(refH1)}" ${refH1 ? '' : 'style="border-bottom:1px solid var(--border);padding-bottom:.25em"'}>Projeção de revisões</h1></div>
    <div class="${cls(refSub)}" style="${refSub ? '' : 'text-align:center;margin-bottom:.6em'}">NEBLI inteiro, simulado card a card pelo FSRS com o seu jeito de responder e de suspender.</div>
    <div ${row}>
      <label><input type="radio" name="np-r" value="30"> 1 mês</label>
      <label><input type="radio" name="np-r" value="90"> 3 meses</label>
      <label><input type="radio" name="np-r" value="180"> 6 meses</label>
      <label><input type="radio" name="np-r" value="365"> 1 ano</label>
      <span class="np-sep"></span><span>Teto:</span>
      <label><input type="radio" name="np-c" value="400"> 400</label>
      <label><input type="radio" name="np-c" value="500"> 500</label>
      <label><input type="radio" name="np-c" value="600"> 600</label>
    </div>
    <div ${row}>
      <span>Novos começados por dia:</span><input type="number" id="np-n" min="0" max="500" step="5"><span class="np-link" id="np-n-reset" title="Volta para a média das últimas 4 semanas">medido</span>
      <span class="np-sep"></span>
      <label title="Projeta só os cards da busca acima, em vez do NEBLI inteiro"><input type="checkbox" id="np-only"> só a busca acima</label>
    </div>
    <div ${row} id="np-blocks"></div>
    <div id="np-graph" style="position:relative"></div>
    <div id="np-summary"></div>`;
  panel.appendChild(card);
  grid.insertBefore(panel, grid.children[2] || null);

  const tip = document.createElement('div');
  tip.className = cls(refTip);
  tip.style.cssText = (refTip ? '' : 'white-space:nowrap;padding:12px 14px;border-radius:5px;font-size:14px;color:var(--fg);background:var(--canvas-overlay);box-shadow:0 2px 8px #00000026;') + 'position:fixed;opacity:0;pointer-events:none;z-index:10;transition:opacity .15s';
  document.body.appendChild(tip);

  const $ = s => card.querySelector(s);
  const graph = $('#np-graph'), summary = $('#np-summary'), blocksBox = $('#np-blocks'), nInput = $('#np-n'), onlyBox = $('#np-only');
  const val = name => Number(card.querySelector(`input[name="${name}"]:checked`)?.value);
  const fmt = (v, d = 0) => Number(v).toLocaleString('pt-BR', {maximumFractionDigits: d, minimumFractionDigits: d});
  const pct = v => fmt(v * 100) + '%';
  const shift = i => { const t = new Date(); t.setDate(t.getDate() + i); return t; };
  const dateOf = (i, long) => { const t = shift(i), o = long ? {weekday: 'short', day: '2-digit', month: 'short'} : {day: '2-digit', month: 'short'}; if (t.getFullYear() !== new Date().getFullYear()) o.year = 'numeric'; return t.toLocaleDateString('pt-BR', o); };
  const MES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'];
  const short = i => { const t = shift(i); return `${t.getDate()} ${MES[t.getMonth()]}`; };
  const nice = v => { const p = Math.pow(10, Math.floor(Math.log10(v))); return [1, 2, 2.5, 5, 10].map(m => m * p).find(m => m >= v); };
  const week = (arr, i) => { const a = arr.slice(Math.max(0, i - 3), i + 4); return a.reduce((x, y) => x + y, 0) / a.length; };
  const daysTxt = i => i === 0 ? 'hoje, com os atrasados' : i < 0 ? `há ${-i} dia${i === -1 ? '' : 's'}` : `em ${i} dia${i === 1 ? '' : 's'}`;

  for (const [name, def] of [['np-r', store.get('horizonte', 90)], ['np-c', store.get('teto', 500)]])
    card.querySelectorAll(`input[name="${name}"]`).forEach(i => { i.checked = Number(i.value) === def; });
  if (!val('np-r')) card.querySelector('input[name="np-r"][value="90"]').checked = true;
  if (!val('np-c')) card.querySelector('input[name="np-c"][value="500"]').checked = true;
  let perDay = store.get('novos', null), blocksOn = store.get('blocos', []);
  onlyBox.checked = !!store.get('so-busca', false);
  let result = null, serial = 0, lastKey = '', timer = null;

  function drawBlocks() {
    if (!result || !result.blocks) { blocksBox.innerHTML = ''; return; }
    const names = Object.keys(result.blocks);
    if (!names.length) { blocksBox.innerHTML = ''; return; }
    blocksBox.innerHTML = '<span>Depois da fila, abrir:</span>' + names.map(b =>
      `<label title="Cards suspensos nunca estudados deste bloco"><input type="checkbox" value="${b}" ${blocksOn.includes(b) ? 'checked' : ''}> ${b} <span class="np-dim">&nbsp;(${fmt(result.blocks[b])})</span></label>`).join('');
    blocksBox.querySelectorAll('input').forEach(i => i.onchange = () => {
      blocksOn = [...blocksBox.querySelectorAll('input:checked')].map(x => x.value);
      store.set('blocos', blocksOn); request();
    });
  }

  function draw() {
    tip.style.opacity = 0;
    if (!result) { graph.innerHTML = ''; summary.innerHTML = '<div class="np-note">Simulando seus cards pelo FSRS… (alguns segundos)</div>'; return; }
    if (!result.available) { graph.innerHTML = ''; summary.innerHTML = `<div class="np-note">${result.reason || 'Sem dados suficientes.'}</div>`; return; }
    const n = val('np-r'), cap = val('np-c'), P = result.premissas;
    if (document.activeElement !== nInput) nInput.value = fmt(result.per_day, 0).replace('.', '');
    const tot = result.total.slice(0, n), rev = result.review.slice(0, n), lrn = result.learn.slice(0, n);
    const lo = result.p10.slice(0, n), hi = result.p90.slice(0, n);  // já são média de 7 dias por rodada
    const hR = result.history_review, hN = result.history_new;
    const h = Math.min(hR.length, n), hr = hR.slice(-h), hn = hN.slice(-h);
    const span = h + n;
    const top = Math.max(1, cap * 1.08, ...tot, ...hi, ...hr.map((v, i) => v + hn[i]));
    const stepY = nice(top / 5), max = stepY * Math.ceil(top / stepY);
    const w = 600, H = 250, L = 40, T = 12, PW = 548, PH = 200, bw = PW / span;
    const y = v => T + PH - Math.min(v, max) / max * PH, x = i => L + (i + h) * bw;
    const gap = bw > 3 ? .6 : 0, bwid = bw > 3 ? bw - gap : bw + .2;
    let s = `<svg class="${cls(refGraph)}" viewBox="0 0 ${w} ${H}" style="width:100%" role="img" aria-label="Revisões por dia: histórico real e projeção">`;
    for (let v = 0; v <= max + 1e-9; v += stepY) {
      const yy = y(v);
      s += `<g class="tick"><line x1="${L}" x2="${L + PW}" y1="${yy}" y2="${yy}" stroke="currentColor" opacity=".1"/><text x="${L - 6}" y="${yy + 3}" text-anchor="end" fill="currentColor" opacity=".5" font-size="10">${fmt(v)}</text></g>`;
    }
    const step = span <= 70 ? 10 : span <= 200 ? 30 : 60;
    for (let i = Math.ceil(-h / step) * step; i < n; i += step) s += `<g class="tick"><line x1="${x(i) + bw / 2}" x2="${x(i) + bw / 2}" y1="${T + PH}" y2="${T + PH + 4}" stroke="currentColor" opacity=".3"/><text x="${x(i) + bw / 2}" y="${T + PH + 15}" text-anchor="middle" fill="currentColor" opacity=".5" font-size="10">${i === 0 ? 'hoje' : short(i)}</text></g>`;
    const bar = (i, a, b, op) => {
      const ya = y(a), yb = y(a + b);
      let g = `<g opacity="${op}"><rect x="${x(i)}" y="${ya}" width="${bwid}" height="${T + PH - ya}" fill="var(--state-review)"/>`;
      if (b > 0) g += `<rect x="${x(i)}" y="${yb}" width="${bwid}" height="${ya - yb}" fill="var(--state-new)"/>`;
      return g + '</g>';
    };
    for (let k = 0; k < h; k++) s += bar(k - h, hr[k], hn[k], .42);
    // faixa típica (P10–P90 das simulações, média de 7 dias) atrás das barras
    s += `<polygon points="${lo.map((v, i) => `${x(i) + bw / 2},${y(v)}`).concat(hi.map((v, i) => `${x(i) + bw / 2},${y(v)}`).reverse()).join(' ')}" fill="currentColor" opacity=".09"/>`;
    for (let i = 0; i < n; i++) s += bar(i, rev[i], lrn[i], 1);
    if (h) s += `<line x1="${x(0) - gap / 2}" x2="${x(0) - gap / 2}" y1="${T - 4}" y2="${T + PH}" stroke="currentColor" opacity=".35"/>`;
    const ln = result.last_new_day;
    if (ln !== null && ln < n) s += `<line x1="${x(ln) + bw / 2}" x2="${x(ln) + bw / 2}" y1="${T}" y2="${T + PH}" stroke="var(--state-new)" stroke-dasharray="3 3" opacity=".9"/><text x="${x(ln) + bw / 2 + 3}" y="${T + 9}" fill="var(--state-new)" font-size="10">novos acabam</text>`;
    s += `<line x1="${L}" x2="${L + PW}" y1="${y(cap)}" y2="${y(cap)}" stroke="var(--state-learn, #e8833a)" stroke-dasharray="5 3" stroke-width="1.3"/><text x="${L + 4}" y="${y(cap) - 4}" fill="var(--state-learn, #e8833a)" font-size="10">teto ${fmt(cap)}</text>`;
    for (let i = -h; i < n; i++) s += `<rect class="np-hover" data-i="${i}" x="${x(i)}" y="${T}" width="${bw}" height="${PH}" fill="currentColor" opacity="0"/>`;
    graph.innerHTML = s + '</svg>';

    const line = (sw, label, v) => `<tr><td>${sw ? `<span style="color:${sw}">■</span> ` : ''}${label}</td><td style="text-align:right">${v}</td></tr>`;
    graph.querySelectorAll('.np-hover').forEach(r => {
      r.addEventListener('mousemove', e => {
        const i = Number(r.dataset.i);
        r.setAttribute('opacity', '.08');
        let body;
        if (i < 0) {
          const k = i + h;
          body = line('', 'Revisões que você fez', `<b>${fmt(hr[k] + hn[k])}</b>`) + line('var(--state-review)', 'cards que já estudava', fmt(hr[k])) + line('var(--state-new)', 'novos no 1º dia', fmt(hn[k]));
        } else {
          body = line('', 'Revisões previstas', `<b>${fmt(tot[i])}</b>`) + line('var(--state-review)', 'cards já estudados', fmt(rev[i])) + line('var(--state-new)', 'novos no 1º dia', fmt(lrn[i])) + line('', 'faixa típica (semana)', `${fmt(lo[i])}–${fmt(hi[i])}`);
        }
        tip.innerHTML = `<b>${dateOf(i, true)}</b> <span style="opacity:.6">(${daysTxt(i)})</span><table style="border-spacing:1em .1em;margin-left:-1em">${body}</table>`;
        tip.style.left = Math.max(8, e.clientX > window.innerWidth / 2 ? e.clientX - tip.offsetWidth - 16 : Math.min(e.clientX + 16, window.innerWidth - tip.offsetWidth - 8)) + 'px';
        tip.style.top = Math.max(8, e.clientY - tip.offsetHeight - 12) + 'px';
        tip.style.opacity = 1;
      });
      r.addEventListener('mouseleave', () => { tip.style.opacity = 0; r.setAttribute('opacity', '0'); });
    });

    // Resumo: as perguntas de Davi, em frases.
    const sm = result.total.map((_, i) => week(result.total, i));
    const mins = v => P.seconds_per_answer ? ` <span class="np-dim">(≈ ${fmt(v * P.seconds_per_answer / 60)} min)</span>` : '';
    let pk = 1; for (let i = 1; i < n; i++) if (sm[i] > sm[pk]) pk = i;
    const rows = [['Próximos 7 dias', `~${fmt(result.next7)} revisões/dia` + mins(result.next7)]];
    rows.push(['Pico', `~${fmt(sm[pk])}/dia por volta de ${dateOf(pk)}` + (pk >= n - 4 ? ' <span class="np-dim">(ainda subindo no fim do período)</span>' : '')]);
    if (ln === null) rows.push(['Novos', 'nenhum na fila']);
    else if (ln < n) {
      const a = Math.min(result.total.length - 1, ln + 30);
      rows.push(['Novos acabam', `${dateOf(ln)} <span class="np-dim">(${fmt(result.pool)} cards no seu ritmo)</span>`]);
      rows.push(['30 dias depois', `~${fmt(sm[a])}/dia` + (a >= n ? ' <span class="np-dim">(além do período)</span>' : '')]);
    } else rows.push(['Novos', `não acabam no período <span class="np-dim">(${fmt(result.pool)} cards)</span>`]);
    rows.push([`Fim do período (${dateOf(n - 1)})`, `~${fmt(sm[n - 1])}/dia`]);
    let fit = Infinity;
    for (let d = 7; d < n; d++) if (result.cum[d] > 0) fit = Math.min(fit, (cap - week(result.base, d)) / result.cum[d]);
    fit = Math.max(0, fit);
    rows.push([`Para ficar até ${fmt(cap)}/dia`, fit === Infinity ? '—' : fit < 1 ? `nem sem novos <span class="np-dim">(as revisões que já existem passam do teto)</span>` : `até ~${fmt(fit)} novos/dia neste período <span class="np-dim">(cada novo/dia mantido ≈ ${fmt(result.reviews_per_new_after_year)} revisões/dia depois de 1 ano)</span>`]);
    const bt = result.backtest || {}, wk = bt.weekly || [];
    const btTxt = bt.error === undefined ? '' : ` Teste: partindo de 28 dias atrás, com os novos que você de fato começou, a previsão errou ${fmt(bt.error * 100)}% no total` + (wk.length ? ` (semanas entre ${fmt(Math.min(...wk) * 100)}% e ${fmt(Math.max(...wk) * 100, 0)}%).` : '.');
    summary.innerHTML = `<div class="np-sum-wrap"><table class="np-sum"><tbody>${rows.map(([a, b]) => `<tr><td>${a}:</td><td>${b}</td></tr>`).join('')}</tbody></table></div>` +
      `<div class="np-note">Medido nas últimas 4 semanas: ${fmt(P.new_per_day)} novos/dia; ${pct(P.first_again)} dos novos com “Errei” na 1ª vez; ${pct(P.on_sight)} suspensos sem estudar; ${pct(P.kept_30)} dos estudados seguem ativos após 30 dias; dias sem estudo ${pct(P.skip)}. ` +
      `${fmt(P.active)} cards em revisão e ${fmt(P.queue)} novos na fila. FSRS com os parâmetros de cada preset; intervalos como o Anki de fato marca; faixa sombreada = 80% das simulações.${btTxt}</div>`;
  }

  function request() {
    const per = perDay === null || perDay === '' ? null : Number(perDay);
    const body = {search: search ? search.value : '', only_search: onlyBox.checked, per_day: per, blocks: blocksOn};
    const key = JSON.stringify(body);
    if (key === lastKey && result) { draw(); return; }
    clearTimeout(timer);
    const id = ++serial;
    if (key !== lastKey) { result = null; draw(); }
    lastKey = key;
    pycmd('nebli-projecao:' + JSON.stringify({...body, request_id: id}), data => {
      if (id !== serial) return;
      if (data && data.status === 'pending') { timer = setTimeout(() => { if (id === serial) { lastKey = ''; poll(body); } }, 800); return; }
      result = data; drawBlocks(); draw();
    });
  }
  function poll(body) { lastKey = JSON.stringify(body); const id = ++serial;
    pycmd('nebli-projecao:' + JSON.stringify({...body, request_id: id}), data => {
      if (id !== serial) return;
      if (data && data.status === 'pending') { timer = setTimeout(() => { if (id === serial) poll(body); }, 800); return; }
      result = data; drawBlocks(); draw();
    });
  }
  card.querySelectorAll('input[name="np-r"]').forEach(i => i.onchange = () => { store.set('horizonte', val('np-r')); draw(); });
  card.querySelectorAll('input[name="np-c"]').forEach(i => i.onchange = () => { store.set('teto', val('np-c')); draw(); });
  nInput.onchange = () => { perDay = nInput.value === '' ? null : Math.max(0, Number(nInput.value)); store.set('novos', perDay); request(); };
  $('#np-n-reset').onclick = () => { perDay = null; store.set('novos', null); request(); };
  onlyBox.onchange = () => { store.set('so-busca', onlyBox.checked); request(); };
  panel._refresh = () => { if (onlyBox.checked && search && JSON.parse(lastKey || '{}').search !== search.value) request(); };
  request();
})();

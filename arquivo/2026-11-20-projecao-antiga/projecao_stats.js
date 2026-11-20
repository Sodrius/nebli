(() => {
  // F-20261112-CLAUDE-04: projeção pelo uso real, no visual dos gráficos nativos das Estatísticas (classes copiadas da página).
  // 15/11 (Davi: "design melhor… mais próximo das coisas reais dos stats / considerar a taxa de cards que suspendo"):
  // histórico real à esquerda de "hoje", resumo no formato do Future Due, caixa "Contar minhas suspensões".
  const grid = document.querySelector('[class*="graphs-container"]') || document.querySelector('.graphs-container');
  const search = document.querySelector('#statisticsSearchText');
  if (!grid || !search || typeof pycmd !== 'function') return;
  let panel = document.getElementById('nebli-projecao');
  if (panel) { panel._refresh?.(); return; }

  const pick = sel => document.querySelector(sel);
  const refH1 = [...grid.querySelectorAll('h1')][0];
  const refCard = refH1 ? refH1.closest('[class*="container"]') : null;
  const refSub = pick('[class*="subtitle"]');
  const refTip = pick('[class*="tooltip"]');
  const refGraph = pick('svg[class*="graph"]') || pick('[class*="graph"] svg');
  const cls = el => (el && el.className && typeof el.className === 'string') ? el.className : '';

  panel = document.createElement('div');
  panel.id = 'nebli-projecao';
  panel.className = cls(refCard?.parentElement && refCard.parentElement !== grid ? refCard.parentElement : null);
  const card = document.createElement('div');
  card.className = cls(refCard);
  if (!refCard) card.style.cssText = 'width:100%;background:var(--canvas-elevated);border:1px solid var(--border-subtle);border-radius:var(--border-radius-medium,10px);padding:1rem 1.75rem .75rem 1.25rem;box-sizing:border-box';
  const row = `style="text-align:center;margin:.25em 0;display:flex;justify-content:center;align-items:center;flex-wrap:wrap"`;
  card.innerHTML = `
    <style>
      #nebli-projecao label{cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;margin:0 .4em}
      #nebli-projecao input[type=radio],#nebli-projecao input[type=checkbox]{margin-inline-end:.3em}
      #nebli-projecao .np-sep{display:inline-block;width:1.2em}
      #nebli-projecao .np-sum-wrap{display:flex;justify-content:center}
      #nebli-projecao .np-sum td{padding:3px}
      #nebli-projecao .np-sum td:first-child{text-align:end;white-space:nowrap}
      #nebli-projecao .np-sum td:last-child{text-align:start}
      #nebli-projecao .np-dim{color:var(--fg-subtle);opacity:1}
    </style>
    <div class="position-relative"><h1 class="${cls(refH1)}" ${refH1 ? '' : 'style="border-bottom:1px solid var(--border);padding-bottom:.25em"'}>Projeção de revisões</h1></div>
    <div class="${cls(refSub)}" style="${refSub ? '' : 'text-align:center;margin-bottom:.6em'}">Revisões por dia se você mantiver o ritmo do período escolhido do passado.</div>
    <div ${row}>
      <label title="Tira da projeção os cards que você costuma suspender"><input type="checkbox" id="np-susp" checked> Suspensões</label>
      <label><input type="radio" name="np-r" value="30" checked> 1 mês</label>
      <label><input type="radio" name="np-r" value="90"> 3 meses</label>
      <label><input type="radio" name="np-r" value="365"> 1 ano</label>
    </div>
    <div ${row}>
      <span>Passado:</span>
      <label><input type="radio" name="np-w" value="14"> 14 d</label>
      <label><input type="radio" name="np-w" value="30" checked> 30 d</label>
      <label><input type="radio" name="np-w" value="60"> 60 d</label>
      <label><input type="radio" name="np-w" value="90"> 90 d</label>
      <span class="np-sep"></span>
      <span>Teto:</span>
      <label><input type="radio" name="np-c" value="400"> 400</label>
      <label><input type="radio" name="np-c" value="500" checked> 500</label>
      <label><input type="radio" name="np-c" value="600"> 600</label>
    </div>
    <div id="np-graph" style="position:relative"></div>
    <div id="np-summary"></div>`;
  panel.appendChild(card);
  grid.insertBefore(panel, grid.children[2] || null);

  const tip = document.createElement('div');
  tip.className = cls(refTip);
  tip.style.cssText = (refTip ? '' : 'white-space:nowrap;padding:12px 14px;border-radius:5px;font-size:14px;color:var(--fg);background:var(--canvas-overlay);box-shadow:0 2px 8px #00000026;') + 'position:fixed;opacity:0;pointer-events:none;z-index:10;transition:opacity .15s';
  document.body.appendChild(tip);

  const graph = card.querySelector('#np-graph'), summary = card.querySelector('#np-summary'), suspBox = card.querySelector('#np-susp');
  const val = name => Number(card.querySelector(`input[name="${name}"]:checked`).value);
  const fmt = (v, d = 0) => Number(v).toLocaleString('pt-BR', {maximumFractionDigits: d, minimumFractionDigits: d});
  const pct = v => fmt(v * 100) + '%';
  const shift = i => { const t = new Date(); t.setDate(t.getDate() + i); return t; };
  const dateOf = i => { const t = shift(i), o = {weekday: 'short', day: '2-digit', month: 'short'}; if (t.getFullYear() !== new Date().getFullYear()) o.year = 'numeric'; return t.toLocaleDateString('pt-BR', o); };
  const nice = v => { const p = Math.pow(10, Math.floor(Math.log10(v))); return [1, 2, 2.5, 5, 10].map(m => m * p).find(m => m >= v); };
  const semana = (arr, i) => { const a = arr.slice(Math.max(0, i - 3), i + 4); return a.reduce((x, y) => x + y, 0) / a.length; };
  const daysTxt = i => i === 0 ? 'hoje, com os atrasados' : i < 0 ? `há ${-i} dia${i === -1 ? '' : 's'}` : `em ${i} dia${i === 1 ? '' : 's'}`;
  let result = null, serial = 0, lastKey = '';
  let cap = 500;
  try { cap = [400, 500, 600].includes(Number(localStorage.getItem('nebli-teto'))) ? Number(localStorage.getItem('nebli-teto')) : 500; } catch (e) {}

  function draw() {
    tip.style.opacity = 0;
    if (!result) { graph.innerHTML = ''; summary.textContent = 'Lendo seu histórico…'; return; }
    if (!result.available) { graph.innerHTML = ''; summary.textContent = result.reason || 'Sem dados suficientes neste recorte.'; return; }
    const susp = suspBox.checked && result.with_suspensions;
    const n = val('np-r'), u = result.usage;
    const allTot = susp ? result.total : result.total_without_suspensions;
    const allRev = susp ? result.review : result.review_without_suspensions;
    const tot = allTot.slice(0, n), rev = allRev.slice(0, n), lrn = result.learn.slice(0, n);
    // Teto (Davi, 15/11: "quanto tenho que suspender para ficar em até 500 por dia"): carga = fixo + novos/dia × por_novo.
    const capData = susp ? result.capacity : result.capacity_without_suspensions;
    const qNow = susp ? (u.suspend_on_sight || 0) : 0, seen = u.new_per_day / (1 - qNow);
    let nMax = Infinity, overFixed = -1;
    for (let d = 1; d < n; d++) {  // dia 0 tem os atrasados; o teto vale do dia seguinte em diante
      const f = capData.fixed[d], b = capData.per_new[d];
      if (f > cap && overFixed < 0) overFixed = d;
      if (b > 0) nMax = Math.min(nMax, (cap - f) / b);
    }
    nMax = Math.max(0, nMax);
    const fits = nMax >= u.new_per_day;
    const capLine = fits ? null : tot.map((_, d) => capData.fixed[d] + Math.min(nMax, u.new_per_day) * capData.per_new[d]);
    // Histórico real à esquerda: no máximo o mesmo número de dias da projeção mostrada.
    const hN = (u.history_new || []), hR = (u.history_review || []);
    const h = Math.min(hN.length, n), hn = hN.slice(-h), hr = hR.slice(-h);
    const span = h + n, real = u.answers_per_day;
    const top = Math.max(1, real, cap * 1.08, ...tot, ...hn.map((v, i) => v + hr[i]));
    const stepY = nice(top / 5), max = stepY * Math.ceil(top / stepY);
    const w = 600, H = 250, L = 40, T = 12, PW = 548, PH = 200, bw = PW / span;
    const y = v => T + PH - v / max * PH, x = i => L + (i + h) * bw;  // i: dia relativo a hoje
    const gap = bw > 3 ? .6 : 0, bwid = bw > 3 ? bw - gap : bw + .2;
    let s = `<svg class="${cls(refGraph)}" viewBox="0 0 ${w} ${H}" style="width:100%" role="img" aria-label="Revisões por dia: histórico real e projeção">`;
    for (let v = 0; v <= max + 1e-9; v += stepY) {
      const yy = y(v);
      s += `<g class="tick"><line x1="${L}" x2="${L + PW}" y1="${yy}" y2="${yy}" stroke="currentColor" opacity=".1"/><text x="${L - 6}" y="${yy + 3}" text-anchor="end" fill="currentColor" opacity=".5" font-size="10">${fmt(v)}</text></g>`;
    }
    const step = span <= 70 ? 10 : span <= 200 ? 30 : 60;
    for (let i = Math.ceil(-h / step) * step; i < n; i += step) s += `<g class="tick"><line x1="${x(i) + bw / 2}" x2="${x(i) + bw / 2}" y1="${T + PH}" y2="${T + PH + 4}" stroke="currentColor" opacity=".3"/><text x="${x(i) + bw / 2}" y="${T + PH + 15}" text-anchor="middle" fill="currentColor" opacity=".5" font-size="10">${i}</text></g>`;
    for (let k = 0; k < h; k++) {
      const i = k - h, yr = y(hr[k]), yl = y(hr[k] + hn[k]);
      s += `<g class="np-bar" data-i="${i}" opacity=".42"><rect x="${x(i)}" y="${yr}" width="${bwid}" height="${T + PH - yr}" fill="var(--state-review)"/>`;
      if (hn[k] > 0) s += `<rect x="${x(i)}" y="${yl}" width="${bwid}" height="${yr - yl}" fill="var(--state-new)"/>`;
      s += '</g>';
    }
    for (let i = 0; i < n; i++) {
      const yr = y(rev[i]), yl = y(rev[i] + lrn[i]);
      s += `<g class="np-bar" data-i="${i}"><rect x="${x(i)}" y="${yr}" width="${bwid}" height="${T + PH - yr}" fill="var(--state-review)"/>`;
      if (lrn[i] > 0) s += `<rect x="${x(i)}" y="${yl}" width="${bwid}" height="${yr - yl}" fill="var(--state-new)"/>`;
      s += '</g>';
    }
    if (h) s += `<line x1="${x(0) - gap / 2}" x2="${x(0) - gap / 2}" y1="${T - 4}" y2="${T + PH}" stroke="currentColor" opacity=".35"/>`;
    // teto e "como ficaria suspendendo o necessário"
    s += `<line x1="${L}" x2="${L + PW}" y1="${y(cap)}" y2="${y(cap)}" stroke="var(--state-learn, #e8833a)" stroke-dasharray="5 3" stroke-width="1.3"/><text x="${L + 4}" y="${y(cap) - 4}" fill="var(--state-learn, #e8833a)" font-size="10">teto ${fmt(cap)}</text>`;
    if (capLine) s += `<polyline points="${capLine.map((v, i) => `${x(i) + bw / 2},${y(Math.max(0, v))}`).join(' ')}" fill="none" stroke="var(--fg)" stroke-width="1.5" opacity=".85"/>`;
    for (let i = -h; i < n; i++) s += `<rect class="np-hover" data-i="${i}" x="${x(i)}" y="${T}" width="${bw}" height="${PH}" fill="currentColor" opacity="0"/>`;
    graph.innerHTML = s + '</svg>';

    const line = (sw, label, v, d = 0) => `<tr><td>${sw ? `<span style="color:${sw}">■</span> ` : ''}${label}</td><td style="text-align:right">${fmt(v, d)}</td></tr>`;
    graph.querySelectorAll('.np-hover').forEach(r => {
      r.addEventListener('mousemove', e => {
        const i = Number(r.dataset.i);
        r.setAttribute('opacity', '.08');
        let body;
        if (i < 0) {
          const k = i + h;
          body = `<tr><td>Revisões que você fez</td><td style="text-align:right"><b>${fmt(hr[k] + hn[k])}</b></td></tr>` + line('var(--state-review)', 'cards que já estudava', hr[k]) + line('var(--state-new)', 'novos no 1º dia', hn[k]);
        } else {
          body = `<tr><td>Revisões previstas</td><td style="text-align:right"><b>${fmt(tot[i])}</b></td></tr>` + line('var(--state-review)', 'cards que você já estuda', rev[i]) + line('var(--state-new)', 'novos no 1º dia', lrn[i]);
          if (capLine) body += line('', 'suspendendo para o teto', capLine[i]);
        }
        tip.innerHTML = `<b>${dateOf(i)}</b> <span style="opacity:.6">(${daysTxt(i)})</span><table style="border-spacing:1em .1em;margin-left:-1em">${body}</table>`;
        tip.style.left = Math.max(8, e.clientX > window.innerWidth / 2 ? e.clientX - tip.offsetWidth - 16 : Math.min(e.clientX + 16, window.innerWidth - tip.offsetWidth - 8)) + 'px';
        tip.style.top = Math.max(8, e.clientY - tip.offsetHeight - 12) + 'px';
        tip.style.opacity = 1;
      });
      r.addEventListener('mouseleave', () => { tip.style.opacity = 0; r.setAttribute('opacity', '0'); });
    });

    // Resumo como o dos gráficos nativos: tabela "Rótulo: valor".
    const end = n - 1, endTxt = n === 30 ? 'Daqui a 1 mês' : n === 90 ? 'Daqui a 3 meses' : 'Daqui a 1 ano';
    const pk = tot.indexOf(Math.max(...tot.slice(1))) || 0;
    let need, newTxt = `${fmt(u.new_per_day)}`;
    if (fits) need = `já fica abaixo (pico ${fmt(tot[pk])})`;
    else if (nMax < 0.5) need = `mesmo sem novos passa do teto${overFixed > 0 ? ` em ${dateOf(overFixed)}` : ''}`;
    else { need = `suspender ${pct(1 - nMax / seen)} dos novos <span class="np-dim">(hoje ${pct(qNow)})</span>`; newTxt += ` → até ${fmt(nMax)} <span class="np-dim">(linha clara)</span>`; }
    const q = susp ? (u.suspend_on_sight || 0) : 0, closed = u.stock_closed || 0;
    const stockDays = u.new_per_day ? (result.new_pool + closed) * (1 - q) / u.new_per_day : 0;
    const stockTxt = `${fmt(result.new_pool)} na fila` + (closed ? ` + ${fmt(closed)} em decks fechados` : '') + (stockDays ? ` <span class="np-dim">(≈ ${fmt(stockDays)} dias no seu ritmo)</span>` : '');
    const mins = v => u.seconds_per_answer ? ` <span class="np-dim">(≈ ${fmt(v * u.seconds_per_answer / 60)} min)</span>` : '';
    const rows = [
      [`Média nos últimos ${u.window} dias`, `${fmt(real)} revisões/dia` + mins(real)],
      [endTxt, `~${fmt(semana(allTot, Math.min(end, 361)))} revisões/dia` + mins(semana(allTot, Math.min(end, 361)))],
      [`Para ficar em até ${fmt(cap)}`, need],
      ['Novos começados por dia', newTxt],
      ['Novos em estoque', stockTxt],
    ];
    summary.innerHTML = `<div class="np-sum-wrap"><table class="np-sum"><tbody>${rows.map(([a, b]) => `<tr><td>${a}:</td><td>${b}</td></tr>`).join('')}</tbody></table></div>`;
  }

  function request() {
    const key = search.value + '|' + val('np-w');
    if (key === lastKey && result) { draw(); return; }
    lastKey = key; const id = ++serial; result = null; draw();
    pycmd('nebli-projecao:' + JSON.stringify({search: search.value, window: val('np-w'), request_id: id}), data => {
      if (id !== serial) return;
      result = data; draw();
    });
  }
  card.querySelectorAll('input[name="np-w"]').forEach(i => i.onchange = request);
  card.querySelectorAll('input[name="np-r"]').forEach(i => i.onchange = draw);
  suspBox.onchange = draw;
  card.querySelectorAll('input[name="np-c"]').forEach(i => { i.checked = Number(i.value) === cap; i.onchange = () => { cap = Number(i.value); try { localStorage.setItem('nebli-teto', String(cap)); } catch (e) {} draw(); }; });
  panel._refresh = () => { if (search.value + '|' + val('np-w') !== lastKey) request(); };
  request();
})();

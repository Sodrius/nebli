(() => {
  // F-20261112-CLAUDE-04: projeção pelo uso real, no visual dos gráficos nativos das Estatísticas (classes copiadas da página).
  const grid = document.querySelector('[class*="graphs-container"]') || document.querySelector('.graphs-container');
  const search = document.querySelector('#statisticsSearchText');
  if (!grid || !search || typeof pycmd !== 'function') return;
  let panel = document.getElementById('nebli-projecao');
  if (panel) { panel._refresh?.(); return; }

  const pick = sel => document.querySelector(sel);
  const refH1 = [...grid.querySelectorAll('h1')][0];
  const refCard = refH1 ? refH1.closest('[class*="container"]') : null;
  const refSub = pick('[class*="subtitle"]');
  const refRadio = pick('[class*="radio-group"]');
  const refTip = pick('[class*="tooltip"]');
  const refGraph = pick('svg[class*="graph"]') || pick('[class*="graph"] svg');
  const cls = el => (el && el.className && typeof el.className === 'string') ? el.className : '';

  panel = document.createElement('div');
  panel.id = 'nebli-projecao';
  panel.className = cls(refCard?.parentElement && refCard.parentElement !== grid ? refCard.parentElement : null);
  const card = document.createElement('div');
  card.className = cls(refCard);
  if (!refCard) card.style.cssText = 'width:100%;background:var(--canvas-elevated);border:1px solid var(--border-subtle);border-radius:var(--border-radius-medium,10px);padding:1rem 1.75rem .75rem 1.25rem;box-sizing:border-box';
  card.innerHTML = `
    <div class="position-relative"><h1 class="${cls(refH1)}" ${refH1 ? '' : 'style="border-bottom:1px solid var(--border);padding-bottom:.25em"'}>Revisões por dia (projeção NEBLI)</h1></div>
    <div class="${cls(refSub)}" style="${refSub ? '' : 'text-align:center;margin-bottom:1em'}">Se você continuar como vem fazendo: começando novos no mesmo ritmo e revisando tudo o que vence todo dia.</div>
    <div class="${cls(refRadio)}" style="${refRadio ? '' : 'margin:.5em'};text-align:center" id="np-window">
      Seu padrão: <label><input type="radio" name="np-w" value="30" checked> 30 dias</label>
      <label><input type="radio" name="np-w" value="60"> 60 dias</label>
      <label><input type="radio" name="np-w" value="90"> 90 dias</label>
    </div>
    <div class="${cls(refRadio)}" style="${refRadio ? '' : 'margin:.5em'};text-align:center" id="np-range">
      <label><input type="radio" name="np-r" value="30" checked> 1 mês</label>
      <label><input type="radio" name="np-r" value="90"> 3 meses</label>
      <label><input type="radio" name="np-r" value="365"> 1 ano</label>
    </div>
    <div id="np-graph" style="position:relative"></div>
    <div id="np-summary" style="display:flex;justify-content:center"></div>
    <div style="font-size:.8em;opacity:.6;text-align:center;margin-top:.5em">Calculado do seu histórico neste recorte: novos que você começou por dia, respostas por card no dia (erros e aprendizagem incluídos) e os intervalos que você teve. Não é simulação do FSRS.</div>`;
  panel.appendChild(card);
  grid.insertBefore(panel, grid.children[2] || null);

  const tip = document.createElement('div');
  tip.className = cls(refTip);
  tip.style.cssText = (refTip ? '' : 'position:absolute;white-space:nowrap;padding:15px;border-radius:5px;font-size:15px;color:var(--fg);background:var(--canvas-overlay);box-shadow:0 2px 8px #00000026;') + 'position:fixed;opacity:0;pointer-events:none;z-index:10;transition:opacity .15s';
  document.body.appendChild(tip);

  const graph = card.querySelector('#np-graph'), summary = card.querySelector('#np-summary');
  const val = name => Number(card.querySelector(`input[name="${name}"]:checked`).value);
  const fmt = (v, d = 0) => Number(v).toLocaleString('pt-BR', {maximumFractionDigits: d, minimumFractionDigits: d});
  const dateOf = (i, ano = false) => { const t = new Date(); t.setDate(t.getDate() + i); const o = {day: '2-digit', month: 'short'}; if (ano || t.getFullYear() !== new Date().getFullYear()) o.year = 'numeric'; return t.toLocaleDateString('pt-BR', o); };
  const axisDate = (i, n) => { const t = new Date(); t.setDate(t.getDate() + i); return n > 90 ? t.toLocaleDateString('pt-BR', {month: 'short', year: '2-digit'}) : t.toLocaleDateString('pt-BR', {day: '2-digit', month: 'short'}); };
  const nice = v => { const p = Math.pow(10, Math.floor(Math.log10(v))); return [1, 2, 2.5, 5, 10].map(m => m * p).find(m => m >= v); };
  const semana = (arr, i) => { const a = arr.slice(Math.max(0, i - 3), i + 4); return a.reduce((x, y) => x + y, 0) / a.length; };
  let result = null, serial = 0, lastKey = '';

  function draw() {
    tip.style.opacity = 0;
    if (!result) { graph.innerHTML = ''; summary.textContent = 'Lendo seu histórico…'; return; }
    if (!result.available) { graph.innerHTML = ''; summary.textContent = result.reason || 'Sem dados suficientes neste recorte.'; return; }
    const n = val('np-r'), tot = result.total.slice(0, n), rev = result.review.slice(0, n), lrn = result.learn.slice(0, n);
    const real = result.usage.answers_per_day;
    const stepY = nice(Math.max(1, real, ...tot) / 5), max = stepY * Math.ceil(Math.max(1, real, ...tot) / stepY);
    const w = 600, h = 250, L = 40, T = 10, PW = 545, PH = 200, bw = PW / n;
    const y = v => T + PH - v / max * PH;
    let s = `<svg class="${cls(refGraph)}" viewBox="0 0 ${w} ${h}" style="width:100%" role="img" aria-label="Revisões por dia projetadas">`;
    for (let v = 0; v <= max + 1e-9; v += stepY) {
      const yy = y(v);
      s += `<g class="tick"><line x1="${L}" x2="${L + PW}" y1="${yy}" y2="${yy}" stroke="currentColor" opacity=".1"/><text x="${L - 6}" y="${yy + 3}" text-anchor="end" fill="currentColor" opacity=".5" font-size="10">${fmt(v)}</text></g>`;
    }
    const step = n <= 30 ? 7 : n <= 90 ? 15 : 60;
    for (let i = 0; i < n; i += step) s += `<g class="tick"><text x="${L + i * bw + bw / 2}" y="${T + PH + 16}" text-anchor="middle" fill="currentColor" opacity=".5" font-size="10">${axisDate(i, n)}</text></g>`;
    for (let i = 0; i < n; i++) {
      const x = L + i * bw, yr = y(rev[i]), yl = y(rev[i] + lrn[i]);
      s += `<rect class="np-bar" data-i="${i}" x="${x}" y="${yr}" width="${bw > 3 ? bw - .6 : bw + .2}" height="${T + PH - yr}" fill="var(--state-review)"/>`;
      if (lrn[i] > 0) s += `<rect class="np-bar" data-i="${i}" x="${x}" y="${yl}" width="${bw > 3 ? bw - .6 : bw + .2}" height="${yr - yl}" fill="var(--state-new)"/>`;
    }
    s += `<line x1="${L}" x2="${L + PW}" y1="${y(real)}" y2="${y(real)}" stroke="var(--fg)" stroke-dasharray="4 3" opacity=".7"/><text x="${L + PW}" y="${y(real) - 4}" text-anchor="end" fill="currentColor" font-size="10" opacity=".8">hoje você faz ${fmt(real)}/dia</text>`;
    for (let i = 0; i < n; i++) s += `<rect class="np-hover" data-i="${i}" x="${L + i * bw}" y="${T}" width="${bw}" height="${PH}" fill="transparent"/>`;
    graph.innerHTML = s + '</svg>';

    const bars = [...graph.querySelectorAll('.np-bar')];
    graph.querySelectorAll('.np-hover').forEach(r => {
      r.addEventListener('mousemove', e => {
        const i = Number(r.dataset.i);
        bars.forEach(b => b.style.opacity = Number(b.dataset.i) === i ? 1 : .55);
        tip.innerHTML = `<b>${dateOf(i)}</b> ${i === 0 ? '(hoje, inclui atrasados)' : `(em ${i} dia${i === 1 ? '' : 's'})`}<table style="border-spacing:1em 0"><tr><td>Revisões no dia</td><td style="text-align:right"><b>${fmt(tot[i])}</b></td></tr><tr><td><span style="color:var(--state-review)">■</span> cards que você já estuda</td><td style="text-align:right">${fmt(rev[i])}</td></tr><tr><td><span style="color:var(--state-new)">■</span> aprendizagem dos novos</td><td style="text-align:right">${fmt(lrn[i])}</td></tr><tr><td>novos começados</td><td style="text-align:right">${fmt(result.new[i], 1)}</td></tr></table>`;
        tip.style.left = Math.max(8, e.clientX > window.innerWidth / 2 ? e.clientX - tip.offsetWidth - 16 : Math.min(e.clientX + 16, window.innerWidth - tip.offsetWidth - 8)) + 'px';
        tip.style.top = Math.max(8, e.clientY - tip.offsetHeight - 12) + 'px';
        tip.style.opacity = 1;
      });
      r.addEventListener('mouseleave', () => { tip.style.opacity = 0; bars.forEach(b => b.style.opacity = 1); });
    });

    const mean = tot.reduce((a, b) => a + b, 0) / n;
    const pk = tot.indexOf(Math.max(...tot));
    const u = result.usage, all = result.total;
    const rows = [
      ['Você faz hoje (média real)', `${fmt(u.answers_per_day)} revisões/dia`],
      ['Novos que você começa', `${fmt(u.new_per_day, 1)} por dia`],
      ['Daqui a 1 mês', `~${fmt(semana(all, 29))} revisões/dia`],
      ['Daqui a 3 meses', `~${fmt(semana(all, 89))} revisões/dia`],
      ['Daqui a 1 ano', `~${fmt(semana(all, 361))} revisões/dia`],
      [`Média no período mostrado`, `${fmt(mean)} revisões/dia (pico ${fmt(tot[pk])} em ${dateOf(pk)})`],
      ['Novos disponíveis hoje no recorte', result.new_pool_days ? `${fmt(result.new_pool)} (≈ ${fmt(result.new_pool_days)} dias no seu ritmo)` : `${fmt(result.new_pool)}`],
    ];
    summary.innerHTML = `<table style="border-spacing:1em 0">${rows.map(([a, b]) => `<tr><td>${a}</td><td style="text-align:right"><b>${b}</b></td></tr>`).join('')}</table>`;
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
  panel._refresh = () => { if (search.value + '|' + val('np-w') !== lastKey) request(); };
  request();
})();

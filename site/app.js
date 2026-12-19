(function () {
  const $ = (s) => document.querySelector(s);
  const PAGE = 48;
  let DATA = null, cat = '', shown = PAGE, list = [];
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem('fp_' + k) || '[]'); } catch (e) { return []; } },
    set(k, v) { try { localStorage.setItem('fp_' + k, JSON.stringify(v)); } catch (e) {} }
  };
  let favs = new Set(store.get('fav')), dones = new Set(store.get('done'));
  const save = () => { store.set('fav', [...favs]); store.set('done', [...dones]); $('#s-feitos').textContent = dones.size; };
  const fmt = (n) => n.toLocaleString('pt-BR');
  const norm = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  fetch('catalog.json').then((r) => r.json()).then((d) => { DATA = d; init(); });

  function init() {
    const total = DATA.items.length, pieces = DATA.items.reduce((a, i) => a + i.parts, 0);
    $('#s-fol').textContent = total; $('#s-pec').textContent = fmt(pieces); $('#s-feitos').textContent = dones.size;
    // colagem do hero
    const pick = [58, 316, 100, 130, 12, 200].map((i) => DATA.items[Math.min(i, total - 1)]);
    const pos = [['2%', '0%', -6], ['50%', '6%', 5], ['8%', '36%', 4], ['52%', '40%', -4], ['2%', '70%', -3], ['50%', '74%', 6]];
    pick.forEach((it, k) => {
      const im = el('img'); im.src = 'thumbs/' + it.id + '.jpg'; im.alt = it.title; im.loading = 'eager';
      im.style.cssText = `left:${pos[k][0]};top:${pos[k][1]};transform:rotate(${pos[k][2]}deg);width:${k < 4 ? 44 : 38}%`;
      $('#collage').appendChild(im);
    });
    // categorias
    DATA.cats.forEach((c) => {
      const its = DATA.items.filter((i) => i.cat === c.key).slice(2, 6);
      const card = el('div', 'cat');
      card.innerHTML = `<div class="mosaic">${its.map((i) => `<img loading="lazy" alt="" src="thumbs/${i.id}.jpg">`).join('')}</div><h3>${esc(c.name)}</h3><div class="n">${c.n} folhas · ${fmt(c.pieces)} peças</div><div class="row"><button class="btn sm" data-cat="${c.key}">Ver moldes</button><a class="btn sm alt" href="${c.file}" target="_blank" rel="noopener">PDF</a></div>`;
      card.querySelector('button').onclick = () => { setCat(c.key); $('#biblioteca').scrollIntoView(); };
      $('#cats').appendChild(card);
    });
    // chips
    renderChips();
    ['#q', '#lv', '#st'].forEach((s) => $(s).addEventListener('input', () => { shown = PAGE; render(); }));
    $('#more').onclick = () => { shown += PAGE; render(); };
    $('#modal').addEventListener('click', (e) => { if (e.target.id === 'modal') closeM(); });
    addEventListener('keydown', (e) => { if (e.key === 'Escape') closeM(); });
    render();
  }

  function renderChips() {
    const box = $('#chips'); box.innerHTML = '';
    const mk = (key, name, n) => { const b = el('button', 'chip' + (cat === key ? ' on' : ''), `${esc(name)}<small>${n}</small>`); b.onclick = () => setCat(key); box.appendChild(b); };
    mk('', 'Todos', DATA.items.length);
    DATA.cats.forEach((c) => mk(c.key, c.name, c.n));
  }
  function setCat(k) { cat = k; shown = PAGE; renderChips(); render(); }

  function filtered() {
    const q = norm($('#q').value.trim()), lv = $('#lv').value, st = $('#st').value;
    return DATA.items.filter((i) =>
      (!cat || i.cat === cat) && (!lv || i.level === lv) &&
      (!q || norm(i.title + ' ' + i.catname + ' ' + i.skill + ' ' + i.id + ' ' + i.colors.join(' ')).includes(q)) &&
      (!st || (st === 'fav' && favs.has(i.id)) || (st === 'done' && dones.has(i.id)) || (st === 'todo' && !dones.has(i.id))));
  }

  function render() {
    list = filtered();
    $('#count').textContent = `${list.length} de ${DATA.items.length} moldes`;
    const g = $('#grid'); g.innerHTML = '';
    if (!list.length) g.appendChild(el('div', 'empty', 'Nenhum molde encontrado. Tente outra busca 🧵'));
    list.slice(0, shown).forEach((i) => {
      const c = el('div', 'card');
      c.tabIndex = 0;
      c.innerHTML = `<img loading="lazy" alt="${esc(i.title)}" src="thumbs/${i.id}.jpg">${dones.has(i.id) ? '<span class="done">✓ feito</span>' : ''}<button class="fav" aria-label="Favoritar">${favs.has(i.id) ? '❤️' : '🤍'}</button><div class="b"><div class="id">${i.id}</div><div class="t">${esc(i.title)}</div><div class="tags"><span class="tag lv-${i.level}">${i.level}</span><span class="tag t">${i.parts} peças</span></div></div>`;
      c.querySelector('.fav').onclick = (e) => { e.stopPropagation(); toggle(favs, i.id); render(); };
      c.onclick = () => openM(i);
      c.onkeydown = (e) => { if (e.key === 'Enter') openM(i); };
      g.appendChild(c);
    });
    $('#more').style.display = list.length > shown ? '' : 'none';
  }
  function toggle(set, id) { set.has(id) ? set.delete(id) : set.add(id); save(); }

  function openM(i) {
    const m = $('#mbox');
    const c = DATA.cats.find((x) => x.key === i.cat);
    m.innerHTML = `<button class="x" aria-label="Fechar">✕</button><img alt="${esc(i.title)}" src="thumbs/${i.id}.jpg"><div class="mbody"><span class="id">${i.id} · ${esc(i.catname).toUpperCase()}</span><h3>${esc(i.title)}</h3><div class="tags"><span class="tag lv-${i.level}">${i.level}</span><span class="tag t">⏱ ${i.time}</span><span class="tag t">${i.parts} peças</span></div>
      <div class="kv"><b>Habilidade</b><span>${esc(i.skill || '—')}</span><b>Feltros</b><span>${esc(i.colors.join(', '))}</span><b>Base</b><span>feltro ${esc(i.base)} 15×15 cm</span><b>Onde está</b><span>${esc(c.name)} · página ${i.page}</span></div>
      <a class="btn" target="_blank" rel="noopener" href="${c.file}#page=${i.page}">Abrir molde (PDF)</a>
      <a class="btn alt" target="_blank" rel="noopener" href="pdf/AnimaFelt_COMPLETO.pdf#page=${i.pageAll}">Abrir no kit completo</a>
      <div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn alt sm" id="m-fav">${favs.has(i.id) ? '❤️ Favorito' : '🤍 Favoritar'}</button><button class="btn alt sm" id="m-done">${dones.has(i.id) ? '✓ Feito — desmarcar' : 'Marcar como feito'}</button></div></div>`;
    m.querySelector('.x').onclick = closeM;
    m.querySelector('#m-fav').onclick = () => { toggle(favs, i.id); openM(i); render(); };
    m.querySelector('#m-done').onclick = () => { toggle(dones, i.id); openM(i); render(); };
    $('#modal').classList.add('on');
  }
  function closeM() { $('#modal').classList.remove('on'); }
})();

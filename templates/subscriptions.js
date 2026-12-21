'use strict';
(() => {
  const $ = id => document.getElementById(id);
  const state = {page: 0, size: 25};
  const element = (type, text, cls) => {
    const result = document.createElement(type);
    if (text != null) result.textContent = text;
    if (cls) result.className = cls;
    return result;
  };
  const heading = {feeds: '基础', extensions: '可选'};
  const option = (id, label, value) => $(id).add(new Option(label, value));
  const normalize = x => x.toLowerCase().replace(/[\s._·/-]/g, '');
  const stale = r => r.expires && !(Date.parse(r.expires) > Date.now());
  function details(row) {
    const key = $('client').value;
    const [native, shared, loss, commonLoss] = row.links[key];
    const common = $('mode').value === 'common';
    const files = common && shared ? shared : native;
    const branch = $('link').value === 'latest' ? row.branch : catalog.branches[row.branch];
    return {urls: files.map(index => catalog.base + branch + '/' + catalog.paths[index]),
            loss: common ? commonLoss : loss};
  }
  function show(row) {
    if (stale(row)) { render(); return; }
    const {urls, loss} = details(row);
    $('title').textContent = row.name;
    const parts = [catalog.clients[$('client').value], '建议动作 · ' + catalog.actions[row.action]];
    if (row.branch === 'feeds' && ['dns-public-cn', 'dns-public-world'].includes(row.id))
      parts.push('建议动作按通用默认配置给出。若已关闭公共加密 DNS 拦截，国内组直连，海外组走默认代理。设备自选配置独立生效。');
    if (urls.length > 1) parts.push('请一起导入全部 ' + urls.length + ' 个文件。');
    if (row.guarded) parts.push('已应用精确广告例外。纯拦截表会移除冲突的上级后缀，可能少拦部分子域。'
      + '在独立威胁判断之后、广告规则之前保留 PfLocalDirect 对 file.40017.cn、js.40017.cn、pic3.40017.cn、pic4.40017.cn、pic5.40017.cn 的精确动作，勿豁免整域。');
    if (loss) parts.push('本组有 ' + loss + ' 个未保留的条件。');
    if (row.expires) parts.push('本期有效至 ' + new Date(row.expires).toLocaleString() + '。静态文件不会自动停用，需由客户端管理有效期。');
    if ($('link').value === 'latest') parts.push('这是跟随发布的链接。分片或有效期变化后，请核对最新目录。');
    $('info').textContent = parts.join('  ');
    $('feedback').textContent = urls.length + ' 个文件';
    $('urls').value = urls.join('\n');
    $('detail').showModal();
    $('copy').focus();
  }
  function render() {
    const words = $('query').value.trim().split(/\s+/).map(normalize);
    const result = catalog.rows.filter(row =>
      (!$('family').value || row.family === $('family').value) &&
      (!$('area').value || row.branch === $('area').value) &&
      words.every(w => normalize([row.name, row.id, row.family, catalog.actions[row.action]].join(' ')).includes(w)));
    const pages = Math.max(1, Math.ceil(result.length / state.size));
    state.page = Math.min(pages - 1, Math.max(0, state.page));
    const hits = result.filter(row => details(row).loss > 0).length;
    $('result').textContent = result.length.toLocaleString() + ' 组  ·  ' +
      (result.length - hits).toLocaleString() + ' 组完整  ·  ' + hits + ' 组有条件差异';
    $('hint').textContent = $('mode').value === 'common' ?
      '跨端一致按所有客户端都能表达的条件生成，部分正则会省略。' :
      '原生优先保留所选客户端支持的条件。有差异的分组会标出省略数量。';
    $('prev').disabled = !state.page;
    $('next').disabled = state.page + 1 >= pages;
    $('page').textContent = (state.page + 1) + ' / ' + pages;
    $('empty').hidden = result.length > 0;
    const target = $('rows');
    target.replaceChildren();
    const from = state.page * state.size;
    for (const row of result.slice(from, from + state.size)) {
      const {urls, loss} = details(row);
      const tr = element('tr');
      const name = element('td'), kind = element('td'), detail = element('td'), actions = element('td');
      tr.append(name, kind, detail, actions);
      name.append(element('strong', row.name));
      if (row.name !== row.id) name.append(element('small', row.id, 'path'));
      kind.append(element('span', row.family), element('small', heading[row.branch] + ' · ' + catalog.actions[row.action]));
      detail.append(element('span', loss ? '少 ' + loss + ' 项' : '完整', loss ? 'warn' : 'pill'));
      if (row.guarded) detail.append(element('small', '已含广告例外'));
      if (row.expires) detail.append(element('small', '到期 ' + new Date(row.expires).toLocaleDateString()));
      const button = element('button', stale(row) ? '本期已过期' : '查看链接' + (urls.length > 1 ? ' (' + urls.length + ')' : ''));
      button.disabled = !!stale(row);
      button.setAttribute('aria-label', row.id + ' 订阅链接');
      button.addEventListener('click', () => show(row));
      actions.append(button);
      target.append(tr);
    }
  }
  function updateFamilies() {
    const old = $('family').value;
    $('family').replaceChildren();
    option('family', '全部分类', '');
    const families = new Set(catalog.rows.filter(r => !$('area').value || $('area').value === r.branch).map(r => r.family));
    for (const name of families) option('family', name, name);
    if (families.has(old)) $('family').value = old;
  }
  $('edition').textContent = catalog.tag;
  for (const key of catalog.order) option('client', catalog.clients[key], key);
  updateFamilies();
  for (const id of ['area', 'family', 'client', 'mode', 'link', 'query']) {
    $(id).addEventListener(id === 'query' ? 'input' : 'change', () => {
      if (id === 'area') updateFamilies();
      if (['query', 'area', 'family'].includes(id)) state.page = 0;
      render();
    });
  }
  $('clear').onclick = () => {
    $('area').value = $('family').value = $('query').value = '';
    updateFamilies(); state.page = 0; render(); $('query').focus();
  };
  $('prev').onclick = () => { state.page--; render(); $('result').scrollIntoView(); };
  $('next').onclick = () => { state.page++; render(); $('result').scrollIntoView(); };
  $('close').onclick = () => $('detail').close();
  $('copy').onclick = async () => {
    try {
      await navigator.clipboard.writeText($('urls').value);
      $('feedback').textContent = '链接已复制';
    } catch {
      $('urls').focus(); $('urls').select();
      $('feedback').textContent = '已选中，按 Ctrl+C 或使用系统复制';
    }
  };
  render();
})();

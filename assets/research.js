'use strict';
const root = new URL(document.body.dataset.root, location.href);
const listURL = new URL('alpha.html', root);
const params = new URLSearchParams(location.search);
const size = 25;
const el = id => document.getElementById(id);
const esc = value => String(value ?? '—').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const percent = v => v != null && v !== '' && Number.isFinite(Number(v)) ? (100 * Number(v)).toFixed(2) + '%' : '—';
function listLink(values) {
  const url = new URL(listURL);
  for (const [key,value] of Object.entries(values)) if (value) url.searchParams.set(key,value);
  return url.href;
}
const listKeys = ['q', 'tag', 'region', 'category', 'universe', 'delay', 'page'];
function listState() {
  return Object.fromEntries(listKeys.filter(key=>params.has(key)).map(key=>[key,params.get(key)]));
}
function categoryNames(value) {
  return [...new Set((value || '').split('/').map(name=>name.trim()).filter(Boolean))];
}
function categoryCell(row) {
  return categoryNames(row.category).filter(name=>name!=='未核验').map(name=>{
    const href=listLink({...listState(), category:name, page:''});
    return `<a class="category-choice" href="${esc(href)}">${esc(name)}</a>`;
  }).join(' ');
}
function detailLink(row) {
  const url=new URL('research.html',root);
  url.searchParams.set('id',row.alpha_id);
  if (el('filters')) {
    for (const [key,value] of Object.entries(listState())) url.searchParams.set(key,value);
  }
  return url.href;
}
function table(rows, compact=false) {
  const headers = compact
    ? ['名称 / ID','平台标识','市场','Sharpe','Fitness','更新日期']
    : ['名称 / ID','数据类别','市场','Delay','股票池','Sharpe','Fitness','收益率','换手率','回撤','平台标识','更新日期'];
  return '<div class="scroll" tabindex="0"><table><thead><tr>'+headers.map(h=>'<th scope="col">'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>{
    const href = esc(detailLink(r));
    const label = ['未核验','无此两类标识'].includes(r.platform_labels) ? 'quiet' : 'badge';
    const name = `<a class="name" href="${href}">${esc(r.name)}<span class="sub">${esc(r.alpha_id || r.local_id)}</span></a>`;
    const badge = `<span class="${label}">${esc(r.platform_labels)}</span>`;
    const cells = compact
      ? [name, badge, esc(r.region), esc(r.sharpe), esc(r.fitness)]
      : [name, categoryCell(r), esc(r.region), esc(r.delay), esc(r.universe), esc(r.sharpe),
         esc(r.fitness), percent(r.returns), percent(r.turnover), percent(r.drawdown), badge];
    cells.push(esc(r.updated.slice(0,10)));
    return '<tr>'+cells.map(v=>'<td>'+v+'</td>').join('')+'</tr>';
  }).join('')+'</tbody></table></div>';
}
function home(rows) {
  el('total').textContent = rows.length.toLocaleString();
  const markets=new Map();
  for (const row of rows) markets.set(row.region,(markets.get(row.region)||0)+1);
  el('coverage').textContent = '覆盖 '+markets.size+' 个市场';
  for (const [region,count] of [...markets].sort((a,b)=>b[1]-a[1])) {
    const a=document.createElement('a');
    a.href=listLink({region});
    a.textContent=region+' · '+count.toLocaleString();
    el('markets').append(a);
  }
  el('latest').innerHTML = table(rows.slice(0,5),true);
}
function catalog(rows) {
  const form = el('filters');
  const fields = ['region', 'category', 'universe', 'delay'];
  for (const field of fields) {
    const values = rows.flatMap(row => field === 'category' ? categoryNames(row.category) : [row[field]]);
    const options = [...new Set(values.filter(Boolean))];
    options.sort((a, b) => a.localeCompare(b, 'en', {numeric: true}));
    for (const value of options) form.elements[field].add(new Option(value, value));
  }
  for (const control of form.querySelectorAll('[name]')) control.value=params.get(control.name)||'';
  const values = ()=>Object.fromEntries(new FormData(form));
  form.onsubmit = event=>{event.preventDefault();location.assign(listLink(values()));};
  form.querySelectorAll('select').forEach(select=>select.onchange=()=>form.requestSubmit());
  const filters = values();
  el('clear-filters').hidden = !Object.values(filters).some(Boolean);
  for (const select of form.querySelectorAll('select')) {
    select.classList.toggle('applied', Boolean(select.value));
  }
  const {q,tag} = filters;
  const query = q.trim().toLowerCase();
  const hits = rows.filter(r=>fields.every(field => !filters[field] || (field === 'category'
      ? categoryNames(r.category).includes(filters.category) : r[field] === filters[field]))
    && (!tag || r.platform_labels.includes(tag))
    && [r.name,r.alpha_id,r.local_id].some(v=>v.toLowerCase().includes(query)));
  const pages = Math.ceil(hits.length/size);
  if (!pages) {
    el('summary').textContent='0 条结果';
    el('results').innerHTML='<p class="empty">没有符合条件的 Alpha。<a href="alpha.html">清除筛选</a></p>';
    return;
  }
  const page = Math.max(1,Math.min(pages,parseInt(params.get('page'),10)||1));
  const start=(page-1)*size;
  el('summary').textContent=`共 ${hits.length} 条 · 显示 ${start+1}–${Math.min(start+size,hits.length)} 条 · 第 ${page} / ${pages} 页`;
  el('results').innerHTML=table(hits.slice(start,start+size));
  const pageHref = n => esc(listLink({...filters, page:n}));
  const step = (n, label) => n >= 1 && n <= pages
    ? `<a class="step" href="${pageHref(n)}">${label}</a>`
    : `<span class="step disabled" aria-disabled="true">${label}</span>`;
  const numbers = [...new Set([1,page-1,page,page+1,pages].filter(n=>n>=1 && n<=pages))].sort((a,b)=>a-b);
  const buttons = numbers.map((n,i)=>{
    const gap = i && n-numbers[i-1]>1 ? '<span class="gap" aria-hidden="true">…</span>' : '';
    const item = n===page ? `<strong aria-current="page" aria-label="第 ${n} 页">${n}</strong>`
      : `<a href="${pageHref(n)}" aria-label="第 ${n} 页">${n}</a>`;
    return gap+item;
  }).join('');
  el('pages').innerHTML = `<span class="page-count">第 ${page} / ${pages} 页</span>
    <div class="page-controls">${step(page-1,'上一页')}<div class="page-numbers">${buttons}</div>${step(page+1,'下一页')}</div>`;

}
const parameterNames = {
  region:'市场', universe:'股票池', instrumentType:'资产类型', delay:'Delay', decay:'Decay',
  neutralization:'中性化', truncation:'截断比例', pasteurization:'净化处理', unitHandling:'单位处理',
  nanHandling:'缺失值处理', maxTrade:'交易量限制', maxPosition:'持仓限制', language:'语言',
  simulationMode:'模拟模式', visualization:'可视化', startDate:'开始日期', endDate:'结束日期',
  testPeriod:'测试期', selectionLimit:'入选上限', selectionHandling:'筛选方式', componentActivation:'成分启用阶段'
};
const resultNames = {
  sharpe:'Sharpe', fitness:'Fitness', returns:'收益率', turnover:'换手率', drawdown:'回撤',
  margin:'Margin', longCount:'多头数量', shortCount:'空头数量', pnl:'盈亏', bookSize:'组合规模',
  selfCorrelation:'自身相关性', prodCorrelation:'生产相关性', startDate:'样本内起始日'
};
const codeNames = {regular:'Regular · 因子表达式', selection:'Selection · 筛选条件', combo:'Combo · 组合权重'};
function facts(values, labels) {
  return '<dl class="facts">'+Object.entries(values).map(([key,v])=>{
    let value=v;
    if (['returns','turnover','drawdown','truncation'].includes(key)) value=percent(v);
    else if (typeof v==='boolean') value=v?'开启':'关闭';
    else if (typeof v==='number') value=v.toLocaleString('en-US',{maximumFractionDigits:10});
    return '<div><dt>'+esc(labels[key] || key)+'</dt><dd>'+esc(value)+'</dd></div>';
  }).join('')+'</dl>';
}
function sectionBlock(id, title, content) {
  return '<section id="'+id+'"><h2>'+title+'</h2>'+content+'</section>';
}
function showDetail(row, data) {
  const aid=row.alpha_id;
  const description='<p>'+esc(data.description)+'</p><small>根据提交代码整理</small>';
  const originals=Object.entries(data.original).map(([key,text])=>
    '<h3>'+codeNames[key]+'</h3><p>'+esc(text)+'</p>').join('');
  const notes=(originals?'<details><summary>BRAIN 原始描述</summary>'+originals+'</details>':'')+
    (data.hypothesis?'<details><summary>原始研究假设</summary><p>'+esc(data.hypothesis)+'</p></details>':'');
  const tags=data.tags.map(t=>'<span>'+esc(t)+'</span>').join('');
  const code=Object.entries(data.code).map(([key,text])=>
    '<div class="code-head"><h3>'+codeNames[key]+'</h3><button type="button" data-copy="'+key+'">复制代码</button></div>'+
    '<pre><code>'+esc(text)+'</code></pre>').join('');
  const checks=data.checks.length?'<details><summary>平台检查（'+data.checks.length+' 项）</summary>'+
    '<p>检查结果取自 BRAIN 样本内快照，提交状态以 ACTIVE 记录为准。</p>'+
    '<div class="scroll"><table><thead><tr><th>检查项</th><th>指标值</th><th>阈值</th><th>结果</th></tr></thead><tbody>'+
    data.checks.map(c=>'<tr><td>'+esc(c.name)+'</td><td>'+esc(c.value)+'</td><td>'+esc(c.limit)+'</td><td>'+esc(c.result)+'</td></tr>').join('')+
    '</tbody></table></div></details>':'';
  const refs=['<a href="https://platform.worldquantbrain.com/alpha/'+aid+'">BRAIN · '+aid+' 因子详情</a>（需登录）',
    '<a href="https://api.worldquantbrain.com/alphas/'+aid+'">BRAIN · 原始回测与提交记录</a>（需 API 授权）',
    '<a href="https://github.com/JinbaoSite/worldquant/blob/main/data/submitted_details.json#L'+data.sourceLine+'">项目快照 · '+aid+' 的代码、参数与结果</a>'];
  for (const source of data.sources) {
    if (source.startsWith('data/已提交/')) {
      refs.push('<a href="https://github.com/JinbaoSite/worldquant/blob/main/'+esc(encodeURI(source))+'">项目研究卡 · '+esc(source.split('/').pop())+'</a>');
    } else refs.push(esc(source));
  }
  const section=el('research-detail');
  section.innerHTML='<header class="alpha-head"><small>'+esc(aid)+'　·　已提交</small><h1>'+esc(row.name)+'</h1>'+
    '<span>提交时间　'+esc(data.submitted.replace('T',' '))+'</span></header>'+
    sectionBlock('description','描述',description+notes)+
    sectionBlock('tags','标签','<div class="alpha-tags">'+tags+'</div>')+
    sectionBlock('code','Code',code)+
    sectionBlock('parameters','回测参数',facts(data.settings,parameterNames))+
    sectionBlock('results','回测结果','<small>样本内 · IS</small>'+facts(data.results,resultNames)+checks)+
    sectionBlock('references','参考资料','<ul><li>'+refs.join('</li><li>')+'</li></ul>');
  for (const button of section.querySelectorAll('[data-copy]')) {
    button.onclick=async()=>{
      try {
        await navigator.clipboard.writeText(data.code[button.dataset.copy]);
        button.textContent='已复制';
      } catch {
        const range=document.createRange();
        range.selectNodeContents(button.parentElement.nextElementSibling);
        const selection=window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        button.textContent='已选中，请复制';
      }
      setTimeout(()=>{button.textContent='复制代码';},2400);
    };
  }
  document.title=aid+' · '+row.name;
}
async function researchDetail(rows) {
  const section=el('research-detail');
  const local=section.dataset.slug || params.get('local');
  const id=section.dataset.slug ? section.dataset.alpha : params.get('id');
  const row=section.dataset.slug
    ? rows.find(r=>r.local_id===local) || rows.find(r=>r.alpha_id===id)
    : rows.find(r=>id ? r.alpha_id===id : local && r.local_id===local);
  el('back').href=listLink(listState());
  if (!row) {
    section.textContent='已提交的因子库中未找到这个 Alpha。';
    return;
  }
  const aid=row.alpha_id;
  const response=await fetch(new URL('assets/research/'+aid[0].toLowerCase()+'.json',root));
  if (!response.ok) throw Error('research detail');
  showDetail(row,(await response.json())[aid]);
}
async function start() {
  const response=await fetch(new URL('assets/catalog.json',root));
  if (!response.ok) throw Error('catalog');
  const rows=(await response.json()).filter(r=>r.status==='已提交' && r.alpha_id);
  if(el('research-detail')) await researchDetail(rows);
  else if(el('filters')) catalog(rows);
  else home(rows);
}
start().catch(()=>{const target=el('summary')||el('latest')||el('research-detail');if(target)target.textContent='因子清单加载失败，请刷新重试。';});

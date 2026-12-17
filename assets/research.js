'use strict';
const root = new URL(document.body.dataset.root, location.href);
const listURL = new URL('alpha.html', root);
const params = new URLSearchParams(location.search);
const size = 25;
const states = ['已提交','已回测','待提交','待优化','待回测','已归档'];
const colors = ['#6db290','#97c9bc','#85aabd','#d7ad65','#aaa1cc','#839590'];
const el = id => document.getElementById(id);
const esc = value => String(value || '—').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const percent = v => v && Number.isFinite(Number(v)) ? (100 * Number(v)).toFixed(2) + '%' : '—';
function listLink(values) {
  const url = new URL(listURL);
  for (const [key,value] of Object.entries(values)) if (value) url.searchParams.set(key,value);
  return url.href;
}
const listKeys = ['q', 'status', 'tag', 'region', 'category', 'universe', 'delay', 'page'];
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
  url.searchParams.set(row.alpha_id ? 'id' : 'local',row.alpha_id || row.local_id);
  if (el('filters')) {
    for (const [key,value] of Object.entries(listState())) url.searchParams.set(key,value);
  }
  return url.href;
}
function table(rows, compact=false) {
  const headers = compact
    ? ['名称 / ID','状态','平台标识','市场','Sharpe','Fitness','更新日期']
    : ['名称 / ID','数据类别','市场','Delay','股票池','Sharpe','Fitness','收益率','换手率','回撤','平台标识','状态','更新日期'];
  return '<div class="scroll" tabindex="0"><table><thead><tr>'+headers.map(h=>'<th scope="col">'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>{
    const href = esc(detailLink(r));
    const label = ['未核验','无此两类标识'].includes(r.platform_labels) ? 'quiet' : 'badge';
    const name = `<a class="name" href="${href}">${esc(r.name)}<span class="sub">${esc(r.alpha_id || r.local_id)}</span></a>`;
    const badge = `<span class="${label}">${esc(r.platform_labels)}</span>`;
    const cells = compact
      ? [name, esc(r.status), badge, esc(r.region), esc(r.sharpe), esc(r.fitness)]
      : [name, categoryCell(r), esc(r.region), esc(r.delay), esc(r.universe), esc(r.sharpe),
         esc(r.fitness), percent(r.returns), percent(r.turnover), percent(r.drawdown), badge, esc(r.status)];
    cells.push(esc(r.updated.slice(0,10)));
    return '<tr>'+cells.map(v=>'<td>'+v+'</td>').join('')+'</tr>';
  }).join('')+'</tbody></table></div>';
}
function home(rows) {
  el('total').textContent = rows.length.toLocaleString();
  states.forEach((s,i)=>{
    const count = rows.filter(r=>r.status===s).length;
    const card = document.createElement('a');
    card.href = listLink({status:s});
    card.style.setProperty('--accent',colors[i]);
    card.innerHTML = s+'<strong>'+count+'</strong>';
    el('counts').append(card);
    if (count) {
      const segment = document.createElement('i');
      segment.style.cssText = 'flex:'+count+';background:'+colors[i];
      el('distribution').append(segment);
    }
  });
  const markets=new Map();
  for (const row of rows) markets.set(row.region,(markets.get(row.region)||0)+1);
  for (const [region,count] of [...markets].sort((a,b)=>b[1]-a[1])) {
    const a=document.createElement('a');
    a.href=listLink({region,status:'全部'});
    a.textContent=region+' · '+count.toLocaleString();
    el('markets').append(a);
  }
  el('latest').innerHTML = table(rows.filter(r=>r.status!=='已归档').slice(0,5),true);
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
  const {q,status,tag} = filters;
  const query = q.trim().toLowerCase();
  const hits = rows.filter(r=>(status ? status==='全部' || r.status===status : r.status!=='已归档')
    && fields.every(field => !filters[field] || (field === 'category'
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
function detail(rows) {
  el('back').href=listLink(listState());
  const slug=decodeURIComponent(location.pathname.split('/').pop()).replace(/\.html$/,'');
  const row=rows.find(r=>r.local_id===slug);
  if (!row) return;
  const title=el('factor').querySelector('h1');
  if (!title) return;
  title.insertAdjacentHTML('afterend','<p>'+esc(row.alpha_id||row.local_id)+' · '+esc(row.status)+' · '+esc(row.platform_labels)+'</p><div class="metrics">'+
    [['Sharpe',row.sharpe],['Fitness',row.fitness],['换手率',percent(row.turnover)],['回撤',percent(row.drawdown)]].map(([label,v])=>'<span>'+label+'<b>'+esc(v)+'</b></span>').join('')+'</div>');
  const titles={Alpha:'因子表达式',Settings:'回测参数',Result:'回测结果',Preperties:'研究记录'};
  for (const h of el('factor').querySelectorAll('h2')) if (titles[h.textContent.trim()]) h.textContent=titles[h.textContent.trim()];
}
async function researchDetail(rows) {
  const aid=params.get('id');
  const local=params.get('local');
  const row=aid ? rows.find(r=>r.alpha_id===aid) : rows.find(r=>local && r.local_id===local);
  const section=el('research-detail');
  el('back').href=listLink(listState());
  if (!row) {
    section.textContent='未找到这个 Alpha。';
    return;
  }
  if (row.detail.endsWith('.md')) {
    const card=new URL(row.detail.replace(/\.md$/,'.html'),root);
    card.search=new URLSearchParams(listState()).toString();
    location.replace(card.href);
    return;
  }
  const response=await fetch(new URL('assets/research/'+aid[0].toLowerCase()+'.json',root));
  if (!response.ok) throw Error('research detail');
  const data=(await response.json())[aid];
  const fields=[['市场',row.region],['数据类别',row.category],['股票池',row.universe],['Delay',row.delay],
    ['Sharpe',row.sharpe],['Fitness',row.fitness],['收益率',percent(row.returns)],['换手率',percent(row.turnover)],
    ['回撤',percent(row.drawdown)],['更新日期',row.updated.slice(0,10)]];
  section.innerHTML='<h1>'+esc(row.name)+'</h1><p>'+esc(aid)+' · '+esc(row.status)+' · '+esc(row.platform_labels)+'</p>'+
    '<table>'+fields.map(([label,v])=>'<tr><th>'+label+'</th><td>'+esc(v)+'</td></tr>').join('')+'</table>'+
    (data.expression?'<h2>因子表达式</h2><pre>'+esc(data.expression)+'</pre>':'')+
    (data.hypothesis?'<h2>研究逻辑</h2><p>'+esc(data.hypothesis)+'</p>':'')+
    (data.fail_reason?'<h2>未通过检查</h2><p>'+esc(data.fail_reason)+'</p>':'')+
    '<h2>记录来源</h2><ul>'+data.sources.map(s=>'<li>'+esc(s)+'</li>').join('')+'</ul>';
  document.title=aid+' · '+row.name;
}
async function start() {
  const response=await fetch(new URL('assets/catalog.json',root));
  if (!response.ok) throw Error('catalog');
  const rows=await response.json();
  if(el('research-detail')) await researchDetail(rows);
  else if(el('filters')) catalog(rows);
  else if(el('factor')) detail(rows);
  else home(rows);
}
start().catch(()=>{const target=el('summary')||el('latest')||el('research-detail');if(target)target.textContent='因子清单加载失败，请刷新重试。';});

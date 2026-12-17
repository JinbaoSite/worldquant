import json,time
from scripts.analysis.analyze_pnl import load_alphas,dated_changes
from scripts.research.research_campaign import ROOT,credentials
from worldquant.brain_client import BrainClient,retry_seconds
c=BrainClient(*credentials(),timeout=120);c.login()
for aid,(slug,a) in load_alphas().items():
 if a.get('status')!='ACTIVE' and slug not in {'analyst_cashflow_yield','range_normalized_intraday','bt20_book_cap_change_r25','profitability_trend_126','analyst_fcf_yield','bt20_operating_cap_change_r25','profit_assets_trend','bt20_ebitda_enterprise_change_r25','put_flow_intraday_r18','innovation_intraday_r18','goodwill_intraday_r18','volume_shock_daily_reversal','relative_5d_volume_reversal','put_flow_quality_r18'}:continue
 p=ROOT/'private/pnl'/f'{aid}.json'
 if p.exists():continue
 deadline=time.monotonic()+120
 while True:
  r=c._request('GET',f'/alphas/{aid}/recordsets/pnl',deadline=deadline)
  if retry_seconds(r.headers.get('Retry-After'),0)>0:
   c._pause(retry_seconds(r.headers['Retry-After']),deadline);continue
  data=r.json();dated_changes(data);p.write_text(json.dumps(data));print('CACHED',aid,flush=True);break

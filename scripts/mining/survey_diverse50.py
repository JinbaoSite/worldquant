"""Refresh every currently backtest-passing account candidate, then select by Sharpe."""
from worldquant.diverse50_common import *
from scripts.research.research_campaign import credentials
from scripts.research.research_round import eligible

def main():
    import fcntl
    lock=(WORK/'survey.lock').open('w');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    creds=credentials();c=BrainClient(*creds,timeout=900);c.login()
    active=listing(c,'ACTIVE');unsubmitted=listing(c,'UNSUBMITTED',**{'is.sharpe>':'1.24999','is.fitness>':'0.99999'})
    # The account list includes full metrics/checks and code; re-read details if omitted.
    for aid,a in list(unsubmitted.items()):
        if not (a.get('is') or {}).get('checks') or not a.get('regular'):unsubmitted[aid]=c.get_alpha(aid)
    candidates={aid:a for aid,a in unsubmitted.items() if eligible(a)}
    save(WORK/'active_initial.json',list(active.values()));save(WORK/'candidates_initial.json',list(candidates.values()))
    print('SCOPE',len(active),'ACTIVE',len(candidates),'PASSING_UNSUBMITTED',flush=True)
    active_series=pull_all(c,creds,sorted(active),'ACTIVE_PNL')
    series=pull_all(c,creds,sorted(candidates),'CANDIDATE_PNL')
    entries={}
    for i,(aid,a) in enumerate(candidates.items(),1):
        entries[aid]={'alpha':a,'origin':'existing_reverified','active_correlation':compare_active(series[aid],active_series)}
        if i%100==0:print('ACTIVE_COMPARED',i,flush=True)
    retained,decisions,_=select_sharpe(entries,series)
    save(WORK/'survey.json',{'checked_at':now(),'active_ids':sorted(active),'candidate_ids':sorted(candidates),'entries':entries,'retained':retained,'decisions':decisions,'active_stable':set(listing(c,'ACTIVE'))==set(active)})
    print('SURVEY_FINAL','passing',len(entries),'ACTIVE_ELIGIBLE',sum(e['active_correlation']['max_abs_correlation']<.7 for e in entries.values()),'RETAINED',len(retained),flush=True)

if __name__=='__main__':main()

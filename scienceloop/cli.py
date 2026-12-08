import argparse, json
from .simulator import make_worlds, run_policy
from .policies import adaptive, greedy

def main(argv=None):
    p=argparse.ArgumentParser(); p.add_argument("--seed",type=int,default=7); p.add_argument("--worlds",type=int,default=40); p.add_argument("--budgets",type=int,nargs="+",default=[3,6,10,14]); a=p.parse_args(argv)
    rows=[]
    for w in make_worlds(a.seed,a.worlds):
        for budget in a.budgets:
            for name,policy in (("greedy",greedy),("adaptive",adaptive)):
                rows.append({"policy":name,**run_policy(w,budget,policy)})
    summary={"population":len(rows),"failed":0,"rows":rows}
    print(json.dumps(summary,sort_keys=True))

if __name__=="__main__": main()

from .simulator import ACTIONS, entropy

def _available(state,budget):
    left=budget-state["spent"]; done=set(state["done"])
    return [a for a,s in ACTIONS.items() if a not in done and s["cost"]<=left and (not s.get("requires") or s["requires"] in done)]

def greedy(state,budget):
    candidates=_available(state,budget); best=None
    for a in candidates:
        s=ACTIONS[a]
        if s["kind"] not in {"proxy","direct"}: continue
        p=state["beliefs"][s["target"]]; accuracy=.78 if s["kind"]=="proxy" else .94
        p1=p*accuracy/(p*accuracy+(1-p)*(1-accuracy))
        p0=p*(1-accuracy)/(p*(1-accuracy)+(1-p)*accuracy)
        gain=entropy(p)-(p*entropy(p1)+(1-p)*entropy(p0))
        score=gain/s["cost"]
        if best is None or score>best[0]: best=(score,a)
    return best[1] if best else None

def adaptive(state,budget):
    available=_available(state,budget); left=budget-state["spent"]
    # Reserve enough residual budget to complete a setup/direct sequence.
    if "setup" in available and left>=9 and not any(a.startswith("direct") for a in state["done"]): return "setup"
    directs=[a for a in available if a.startswith("direct")]
    if directs:
        return max(directs,key=lambda a: entropy(state["beliefs"][ACTIONS[a]["target"]]))
    return greedy(state,budget)

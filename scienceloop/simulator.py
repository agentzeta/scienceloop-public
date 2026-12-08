from __future__ import annotations
from dataclasses import dataclass
from hashlib import sha256
import math, random

@dataclass(frozen=True)
class World:
    world_id: str
    regime: str
    truth: tuple[int, int]
    proxy_accuracy: float
    direct_accuracy: float
    seed: int

def make_worlds(seed: int = 7, per_regime: int = 40) -> list[World]:
    if per_regime < 1: raise ValueError("per_regime must be positive")
    rng=random.Random(seed); out=[]
    settings={"specified":(.78,.94),"proxy_shift":(.42,.94),"instrument_shift":(.78,.67)}
    for regime,(proxy,direct) in settings.items():
        for i in range(per_regime):
            s=rng.randrange(2**31); wr=random.Random(s)
            out.append(World(f"{regime}-{i:03d}",regime,(wr.randrange(2),wr.randrange(2)),proxy,direct,s))
    return out

ACTIONS={
 "proxy_0":{"cost":3,"kind":"proxy","target":0},
 "proxy_1":{"cost":3,"kind":"proxy","target":1},
 "setup":{"cost":4,"kind":"setup","target":-1},
 "direct_0":{"cost":5,"kind":"direct","target":0,"requires":"setup"},
 "direct_1":{"cost":5,"kind":"direct","target":1,"requires":"setup"},
 "calibrate":{"cost":4,"kind":"calibrate","target":-1},
}

def entropy(p: float) -> float:
    if p in (0,1): return 0.0
    return -p*math.log2(p)-(1-p)*math.log2(1-p)

def update(p: float, observed: int, accuracy: float) -> float:
    like1=accuracy if observed else 1-accuracy
    like0=1-accuracy if observed else accuracy
    z=p*like1+(1-p)*like0
    return p*like1/z

def observe(world: World, action: str, step: int) -> int | None:
    spec=ACTIONS[action]; kind=spec["kind"]
    if kind in {"setup","calibrate"}: return None
    accuracy=world.proxy_accuracy if kind=="proxy" else world.direct_accuracy
    material=f"{world.seed}:{action}:{step}".encode()
    u=int.from_bytes(sha256(material).digest()[:8],"big")/2**64
    true=world.truth[spec["target"]]
    return true if u < accuracy else 1-true

def run_policy(world: World, budget: int, policy) -> dict:
    if type(budget) is not int or budget < 0: raise ValueError("budget")
    state={"beliefs":[.5,.5],"spent":0,"done":[],"calibrated":False}
    while True:
        action=policy(state,budget)
        if action is None: break
        if action not in ACTIONS or action in state["done"]: raise ValueError("invalid policy action")
        spec=ACTIONS[action]
        if state["spent"]+spec["cost"]>budget: raise ValueError("policy exceeded budget")
        if spec.get("requires") and spec["requires"] not in state["done"]: raise ValueError("unmet dependency")
        obs=observe(world,action,len(state["done"])); state["spent"]+=spec["cost"]; state["done"].append(action)
        if action=="calibrate": state["calibrated"]=True
        if obs is not None:
            assumed=.78 if spec["kind"]=="proxy" else .94
            state["beliefs"][spec["target"]]=update(state["beliefs"][spec["target"]],obs,assumed)
    declarations=[None if .15<p<.85 else int(p>=.85) for p in state["beliefs"]]
    correct=sum(d is not None and d==t for d,t in zip(declarations,world.truth))
    incorrect=sum(d is not None and d!=t for d,t in zip(declarations,world.truth))
    brier=sum((p-t)**2 for p,t in zip(state["beliefs"],world.truth))/2
    return {"world_id":world.world_id,"regime":world.regime,"budget":budget,"spent":state["spent"],"actions":state["done"],"beliefs":state["beliefs"],"correct":correct,"incorrect":incorrect,"brier":brier}

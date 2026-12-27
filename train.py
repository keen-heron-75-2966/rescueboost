#!/usr/bin/env python3
"""RescueBoost long-stay risk model.
Target: P(AdoptionSpeed>=3) = still waiting after 30 days.
Uses real Kaggle starter train.csv if given (--data), else clearly-labelled
SYNTHETIC data mimicking schema so pipeline/app can be tested pre-download.
Pure stdlib logistic regression (no sklearn needed); exports weights JSON
the static app uses in-browser -> $0 inference.
"""
import argparse, csv, json, math, random, pathlib
FEATURES=["is_cat","age_months_log","fee_log","photo_amt","video_amt","desc_len_log",
"vaccinated","dewormed","sterilized","health_issue","maturity_size","fur_length","quantity","has_name"]
def sigmoid(z): return 1/(1+math.exp(-max(-30,min(30,z))))
def synth(n=4000,seed=42):
    r=random.Random(seed); rows=[]
    for _ in range(n):
        age=r.choice([1,2,3,6,12,24,36,60]); cat=r.random()<.55
        photo=r.randint(0,8); vacc=r.random()<.6; ster=r.random()<.4; health=r.random()<.15
        desc=r.randint(20,600); fee=r.choice([0,0,50,100,150,300])
        # plausible ground truth: older, fewer photos, unvaccinated, health -> longer wait
        z=-1.2+0.035*age-0.22*photo-0.5*vacc-0.4*ster+0.9*health-0.001*desc+0.002*fee+(0.2 if cat else 0)
        y=1 if r.random()<sigmoid(z) else 0
        rows.append(({"is_cat":int(cat),"age_months_log":math.log1p(age),"fee_log":math.log1p(fee),
        "photo_amt":photo,"video_amt":r.randint(0,2),"desc_len_log":math.log1p(desc),
        "vaccinated":int(vacc),"dewormed":int(r.random()<.5),"sterilized":int(ster),
        "health_issue":int(health),"maturity_size":r.randint(1,3),"fur_length":r.randint(1,3),
        "quantity":1,"has_name":int(r.random()<.9)},y))
    return rows
def load_real(path):
    rows=[]
    with open(path,newline='',encoding='utf-8',errors='ignore') as f:
        for r in csv.DictReader(f):
            try: y=1 if int(float(r["AdoptionSpeed"]))>=3 else 0
            except: continue
            g=lambda k,d=0: float(r.get(k) or d)
            rows.append(({"is_cat":int(g("Type")==2),"age_months_log":math.log1p(g("Age")),
            "fee_log":math.log1p(g("Fee")),"photo_amt":g("PhotoAmt"),"video_amt":g("VideoAmt"),
            "desc_len_log":math.log1p(len(r.get("Description") or "")),
            "vaccinated":int(g("Vaccinated")==1),"dewormed":int(g("Dewormed")==1),
            "sterilized":int(g("Sterilized")==1),"health_issue":int(g("Health")>1),
            "maturity_size":g("MaturitySize",2),"fur_length":g("FurLength",1),
            "quantity":g("Quantity",1),"has_name":int(bool((r.get("Name") or "").strip()))},y))
    return rows
def auc(pairs):
    pos=[p for p,y in pairs if y]; neg=[p for p,y in pairs if not y]
    return sum((a>b)+.5*(a==b) for a in pos for b in neg)/(len(pos)*len(neg))
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--data"); ap.add_argument("--out",default="model/weights.json"); a=ap.parse_args()
    rows=load_real(a.data) if a.data else synth(); synthetic=not bool(a.data)
    random.Random(1).shuffle(rows); cut=int(.8*len(rows)); tr,te=rows[:cut],rows[cut:]
    mu={f:sum(x[f] for x,_ in tr)/len(tr) for f in FEATURES}
    sd={f:(sum((x[f]-mu[f])**2 for x,_ in tr)/len(tr))**.5 or 1 for f in FEATURES}
    w={f:0.0 for f in FEATURES}; b=0.0
    for epoch in range(300):
        gw={f:0.0 for f in FEATURES}; gb=0.0
        for x,y in tr:
            p=sigmoid(b+sum(w[f]*(x[f]-mu[f])/sd[f] for f in FEATURES)); e=p-y; gb+=e
            for f in FEATURES: gw[f]+=e*(x[f]-mu[f])/sd[f]
        for f in FEATURES: w[f]-=0.5*(gw[f]/len(tr)+0.01*w[f])
        b-=0.5*gb/len(tr)
    pred=lambda x: sigmoid(b+sum(w[f]*(x[f]-mu[f])/sd[f] for f in FEATURES))
    base=sum(y for _,y in te)/len(te)
    metrics={"n":len(rows),"synthetic":synthetic,"test_auc":round(auc([(pred(x),y) for x,y in te]),4),
    "baseline_rate":round(base,4),"target":"P(AdoptionSpeed>=3, waiting >30d)"}
    out={"features":FEATURES,"weights":w,"bias":b,"mean":mu,"std":sd,"metrics":metrics}
    pathlib.Path(a.out).parent.mkdir(parents=True,exist_ok=True); pathlib.Path(a.out).write_text(json.dumps(out,indent=2))
    print(json.dumps(metrics,indent=2)); print("weights ->",a.out)
if __name__=="__main__": main()

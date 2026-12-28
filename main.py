"""Satellite infrastructure monitoring. Synthetic-data learning project, stdlib only."""
import json, math, random, statistics
def generate_observations(days=120, seed=9):
    rng=random.Random(seed); rows=[]; level=0.55
    for d in range(days):
        level=max(0.1,min(0.95,level+rng.uniform(-0.02,0.025)+(0.18 if d==80 else 0)))
        cloud=rng.uniform(0,0.7)
        rows.append({"day":d,"site":"site_a","tanks_detected":24-(3 if cloud>0.55 else 0),"utilisation":round(level+rng.uniform(-0.015,0.015),4),"cloud_cover":round(cloud,3),"capacity_bbl":240000})
    return rows
def estimate_storage(rows):
    usable=[r for r in rows if r["cloud_cover"]<0.55]
    latest=usable[-1]
    return {"latest_day":latest["day"],"utilisation":latest["utilisation"],"estimated_volume_bbl":round(latest["utilisation"]*latest["capacity_bbl"]),"usable_observations":len(usable),"coverage_rate":round(len(usable)/len(rows),4)}
def detect_anomalies(rows,window=14,z_limit=3.5):
    usable=[r for r in rows if r["cloud_cover"]<0.55]; out=[]
    for i in range(window,len(usable)):
        hist=[r["utilisation"] for r in usable[i-window:i]]
        med=statistics.median(hist); mad=statistics.median([abs(x-med) for x in hist]) or 0.01
        z=0.6745*(usable[i]["utilisation"]-med)/mad
        if abs(z)>z_limit: out.append({"day":usable[i]["day"],"utilisation":usable[i]["utilisation"],"robust_z":round(z,2)})
    return out
def trend_summary(rows):
    usable=[r for r in rows if r["cloud_cover"]<0.55]; first=statistics.mean(r["utilisation"] for r in usable[:14]); last=statistics.mean(r["utilisation"] for r in usable[-14:])
    return {"early_mean_utilisation":round(first,4),"recent_mean_utilisation":round(last,4),"change":round(last-first,4)}
def run_pipeline():
    rows=generate_observations()
    return {"project":"Satellite Infrastructure Monitoring and Storage Estimation Analytics","storage":estimate_storage(rows),"anomalies":detect_anomalies(rows)[:5],"trend":trend_summary(rows)}
if __name__=="__main__": print(json.dumps(run_pipeline(),indent=2))

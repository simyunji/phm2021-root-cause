import ast, glob, os, re, sys, zipfile
import numpy as np, pandas as pd
RAW, OUT = sys.argv[1], sys.argv[2]
fields = pd.read_csv(glob.glob(os.path.join(RAW,"*","*","fields.csv"))[0], index_col=0)
FL = {s: fields.loc[s].dropna().tolist() for s in fields.index}
COLS = [f"{s}_{c}" for s in FL for c in FL[s]]
def parse(path):
    raw = pd.read_csv(path, index_col=0).iloc[:, 0]; cols = {}
    for sig, s in raw.items():
        a = np.array(ast.literal_eval(s.replace("nan","None")), dtype=float); names = FL[sig]
        if a.shape[1] != len(names):
            names = [n for n in names if n != "vTrend"]; cols[f"{sig}_vTrend"] = pd.Series(np.full(len(a), np.nan))
        for j, n in enumerate(names): cols[f"{sig}_{n}"] = pd.Series(a[:, j])
    return pd.DataFrame(cols)[COLS]
for sub in ["training1","training2","test","release2"]:
    frames=[]
    for p in sorted(glob.glob(os.path.join(RAW,"*",sub,"class*.csv"))):
        m = re.search(r"class_\s*(\d+)_(\d+)_data", os.path.basename(p)); c,n = int(m[1]), int(m[2])
        df = parse(p)
        df.insert(0,"time_sec",np.arange(len(df))*10); df.insert(0,"window",np.arange(len(df)))
        df.insert(0,"fault_class",c); df.insert(0,"experiment_id",f"{sub}_c{c}_{n}"); frames.append(df)
    w = pd.concat(frames, ignore_index=True)
    csv = os.path.join(OUT, f"phm2021_windows_{sub}.csv"); w.to_csv(csv, index=False)
    with zipfile.ZipFile(csv+".zip","w",zipfile.ZIP_DEFLATED) as z: z.write(csv, os.path.basename(csv))
    os.remove(csv); print(sub, w.shape, os.path.getsize(csv+".zip")//1e6, "MB")
    if sub=="training1":
        ex = w[w.experiment_id=="training1_c0_0"].head(6)
        keep=["experiment_id","fault_class","window","time_sec"]+[c for c in COLS if c.startswith(("Pressure_","FusePicked_","SharpnessImage_","Temperature_","CpuTemperature_","FeederAction1_"))]
        ex[keep].to_csv(os.path.join(OUT,"example_first6windows.csv"),index=False,encoding="utf-8-sig")

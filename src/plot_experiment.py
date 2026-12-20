"""PHM 2021 실험 1건을 공정 순서대로 그리는 스크립트.

사용법: 아래 DATA_DIR과 FILE만 내 컴퓨터 경로로 바꾸고 실행
필요 패키지: pip install pandas numpy matplotlib
"""
import ast
import os
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

DATA_DIR = sys.argv[1] if len(sys.argv) > 1 else r"C:\PHM2021\training1"  # fields.csv가 있는 폴더
FILE = sys.argv[2] if len(sys.argv) > 2 else "class_ 0_0_data.csv"         # 그릴 실험 파일
OUT = sys.argv[3] if len(sys.argv) > 3 else "experiment_plot.png"

# 한글 글꼴: 윈도우는 맑은 고딕, 없으면 다음 후보 사용
from matplotlib import font_manager
_installed = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams["font.family"] = next(
    (f for f in ["Malgun Gothic", "AppleGothic", "NanumGothic", "WenQuanYi Zen Hei"] if f in _installed), "DejaVu Sans")
plt.rcParams["axes.unicode_minus"] = False


def load_experiment(data_dir, file):
    """중첩 리스트 CSV 1개를 '1행 = 10초 구간, 열 = 신호_통계량' 표로 편다."""
    fields = pd.read_csv(os.path.join(data_dir, "fields.csv"), index_col=0)
    raw = pd.read_csv(os.path.join(data_dir, file), index_col=0).iloc[:, 0]
    cols = {}
    for sig, cell in raw.items():
        arr = np.array(ast.literal_eval(cell.replace("nan", "None")), dtype=float)
        names = fields.loc[sig].dropna().tolist()
        if arr.shape[1] != len(names):          # NumberFuseDetected는 vTrend가 빠진 경우가 있음
            names = [n for n in names if n != "vTrend"]
        for j, n in enumerate(names):
            cols[f"{sig}_{n}"] = pd.Series(arr[:, j])
    df = pd.DataFrame(cols)
    df.insert(0, "minute", np.arange(len(df)) * 10 / 60)   # 구간 번호 × 10초 → 분
    return df


df = load_experiment(DATA_DIR, FILE)

# 퓨즈가 지나가는 순서대로 패널 배치: (열 이름, 제목, y축 이름)
panels = [
    ("Pressure_value", "① 피더: 피더 차단막을 움직이는 압력 탱크의 압력", "압력 (10초 평균)"),
    ("FusePicked_vCnt", "② 로봇팔: 10초 동안 집은 퓨즈 수", "개수"),
    ("VacuumFusePicked_value", "③ 진공 그리퍼: 퓨즈를 들고 있을 때 진공도", "진공도 (음수일수록 강함)"),
    ("FuseHeatSlope_value", "④ 테스트벤치: 퓨즈 가열 속도 (높을수록 정상)", "가열 기울기"),
    ("EPOSCurrent_value", "⑤ 분류 모터: 정상/불량 나누는 모터 전류", "전류"),
    ("SmartMotorSpeed_value", "⑥ 대형 컨베이어: 퓨즈를 피더로 돌려보내는 모터 속도", "속도"),
]

fig, axes = plt.subplots(len(panels), 1, figsize=(11, 13), sharex=True)
for ax, (col, title, ylab) in zip(axes, panels):
    ax.plot(df["minute"], df[col], lw=0.9, color="#3366aa")
    ax.set_title(title, loc="left", fontsize=11)
    ax.set_ylabel(ylab, fontsize=9)
    ax.grid(alpha=0.3)
axes[-1].set_xlabel("실험 시작 후 경과 시간 (분)  ·  점 하나 = 10초 구간 1개")
fig.suptitle(f"PHM 2021 실험 {FILE.replace('_data.csv', '')}  (구간 {len(df)}개)", fontsize=13)
fig.tight_layout()
fig.savefig(OUT, dpi=120)
print("저장:", OUT, df.shape)

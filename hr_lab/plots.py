import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns


def plots(tables, out):
    sns.set_theme(style="whitegrid")
    labels = {"department":"Phòng ban", "overtime":"Làm thêm giờ",
              "income":"Thu nhập tháng", "tenure":"Thâm niên (năm)",
              "satisfaction":"Mức hài lòng"}
    for key, title in labels.items():
        df = tables[key]
        fig, ax = plt.subplots(figsize=(9,4), layout="constrained")
        names = [f"{v}\n(n={n})" for v,n in zip(df.iloc[:,0], df.n)]
        bars = ax.bar(names, df.pct, color="#15756e", width=.58)
        ax.bar_label(bars, fmt="%.2f%%", padding=4)
        ax.set(ylim=(0,max(1, df.pct.max()*1.25)), title=title+" · IBM giả lập", ylabel="Tỷ lệ nghỉ việc (%)")
        fig.savefig(out / (key+".png"), dpi=140)
        plt.close(fig)
    df = tables["department_ot"]
    fig, ax = plt.subplots(figsize=(8,4), layout="constrained")
    grid = df.pivot(index="Department",columns="OverTime",values="pct")
    notes = df.assign(note=[f"{r.pct:.1f}% ({r.departed}/{r.n})" for r in df.itertuples()])
    sns.heatmap(grid, annot=notes.pivot(index="Department",columns="OverTime",values="note"),
                fmt="", cmap="YlGnBu", vmin=0, ax=ax)
    ax.set(title="Tỷ lệ nghỉ việc (%) · IBM giả lập", xlabel="Làm thêm giờ", ylabel="Phòng ban")
    fig.savefig(out / "department_ot.png", dpi=140)
    plt.close(fig)

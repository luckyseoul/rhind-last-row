# Figures for "The last row of the Rhind 2/n table". Data: least caps from scripts/independent/out/rhind4-out.txt
import pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
INK="#103449"; TEAL="#006862"; AMBER="#c2780a"; SOFT="#6b7f8e"
plt.rcParams.update({"font.family":"DejaVu Sans","axes.edgecolor":INK,"axes.labelcolor":INK,"xtick.color":INK,
  "ytick.color":INK,"text.color":INK,"axes.spines.top":False,"axes.spines.right":False})
out=pathlib.Path(__file__).parent
cap={3:6,5:15,7:21,9:18,11:55,13:65,15:20,17:68,19:114,21:35,23:230,25:75,27:54,29:203,31:155,33:66,35:42,37:296,39:78,
41:328,43:301,45:60,47:376,49:147,51:102,53:477,55:88,57:114,59:531,61:549,63:72,65:117,67:536,69:138,71:497,73:365,
75:100,77:99,79:790,81:162,83:498,85:187,87:174,89:801,91:130,93:186,95:228,97:776,99:110,101:1414}
fig,ax=plt.subplots(figsize=(9,4.2),dpi=160)
ns=sorted(cap)
cols=[AMBER if n==101 else (TEAL if n==89 else INK) for n in ns]
ax.bar(ns,[cap[n] for n in ns],width=1.5,color=cols)
ax.axhline(890,color=SOFT,ls="--",lw=1); ax.text(4,905,"largest denominator in the papyrus table: 890",color=SOFT,fontsize=9)
ax.axhline(801,color=TEAL,ls=":",lw=1)
ax.annotate("89 needs 801",(89,801),xytext=(60,1050),color=TEAL,fontsize=9,arrowprops=dict(arrowstyle="-",color=TEAL,lw=.8))
ax.annotate("101 needs 1414",(101,1414),xytext=(70,1330),color=AMBER,fontsize=9,arrowprops=dict(arrowstyle="-",color=AMBER,lw=.8))
ax.set_xlabel("odd n"); ax.set_ylabel("smallest cap B")
ax.set_title("Smallest cap allowing a row for 2/n (at most four terms) that starts below n",loc="left",fontsize=11,fontweight="bold")
ax.set_xlim(0,104); ax.set_ylim(0,1500)
fig.tight_layout(); fig.savefig(out/"fig1_caps.png"); plt.close(fig)

# Figure 2: when 2/101 can first be written differently, by number of terms
fig,ax=plt.subplots(figsize=(8,3.6),dpi=160)
labels=["2 terms","3 or 4 terms","5 terms","6 or more"]
anyalt=[5151,1414,808,707]; below=[5151,1414,1010,1010]
y=range(len(labels))
ax.barh([i+0.2 for i in y],anyalt,height=0.38,color=SOFT,label="any other row")
ax.barh([i-0.2 for i in y],below,height=0.38,color=TEAL,label="a row starting below 101")
for i in y:
    if anyalt[i]<890: ax.text(anyalt[i]*0.97,i+0.2,str(anyalt[i]),va="center",ha="right",fontsize=8,color="white")
    else: ax.text(anyalt[i]*1.03,i+0.2,str(anyalt[i]),va="center",fontsize=8,color=SOFT)
    ax.text(below[i]*1.03,i-0.2,str(below[i]),va="center",fontsize=8,color=TEAL)
ax.axvline(890,color=AMBER,ls="--",lw=1); ax.text(905,3.72,"papyrus maximum 890",color=AMBER,fontsize=8.5,ha="left"); ax.set_ylim(-0.6,4.0)
ax.set_yticks(list(y)); ax.set_yticklabels(labels); ax.set_xscale("log"); ax.set_xlim(500,9000)
ax.set_xticks([600,800,1000,1500,2000,3000,5000]); ax.set_xticklabels(["600","800","1000","1500","2000","3000","5000"]); ax.minorticks_off()
ax.set_xlabel("smallest cap B (log scale)"); ax.legend(frameon=False,fontsize=9,loc="upper right")
ax.set_title("2/101 = 1/101 + 1/202 + 1/303 + 1/606: when can it be replaced?",loc="left",fontsize=11,fontweight="bold")
fig.tight_layout(); fig.savefig(out/"fig2_alternatives.png"); plt.close(fig)
print("ok")

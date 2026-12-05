"""Original figures. Run: python figures/make_figures.py (matplotlib, numpy)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NAVY, TEAL, AMBER, GRAY = '#17324D', '#087F8C', '#B66B08', '#667684'
plt.rcParams.update({'font.family':'DejaVu Sans', 'font.size':9,
                     'axes.labelsize':9, 'axes.titlesize':10,
                     'xtick.labelsize':9, 'ytick.labelsize':9,
                     'svg.fonttype':'none', 'pdf.fonttype':42})

def finish(fig, name):
    for ext in ('svg','pdf','png'):
        fig.savefig(HERE / f'{name}.{ext}', dpi=240, facecolor='white')
    plt.close(fig)

def box(ax, xy, w, h, text, color=NAVY, dashed=False):
    x,y=xy
    ax.add_patch(FancyBboxPatch((x,y),w,h, boxstyle='round,pad=0.012',
                 fc='white',ec=color,lw=1.25,ls='--' if dashed else '-'))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',color=color)

def arrow(ax, a, b, color=TEAL, dashed=False):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',color=color,
                 lw=1.4,linestyle='--' if dashed else '-'))

# Figure 1: epistemic status is encoded explicitly, not inferred from arrows.
fig, ax=plt.subplots(figsize=(6.7,3.8)); fig.subplots_adjust(.035,.035,.985,.95)
ax.set(xlim=(-.02,1.01),ylim=(0,1)); ax.axis('off')
ax.text(0,.97,'A  Verifizierter Stand: getrennte Implementierungen',weight='bold',color=NAVY)
box(ax,(.01,.66),.29,.22,'Machine God · Rust\ne0c6ac5\nTerminaladapter fehlen')
box(ax,(.35,.66),.29,.22,'smallH · 01d77d5\nIdentitätsregister\nund Abstammung')
box(ax,(.69,.66),.29,.22,'frankenstein-voice\nPython / Piper\nSatzpipeline')
ax.text(.01,.60,'Keine durchgängig verifizierte Kopplung zwischen diesen Pfaden.',color=GRAY)
ax.text(0,.51,'B  Entwurf: Signalweg und separate Rückmeldung',weight='bold',color=NAVY)
labels=['GWT','FAS\nSAY','Akustik','Vocoder\n/ PCM','Beobachtete\nAusgabe']
xs=[.01,.20,.39,.58,.79]; widths=[.14,.14,.14,.15,.19]
for x,w,label in zip(xs,widths,labels):box(ax,(x,.29),w,.14,label,TEAL,True)
for i in range(4):arrow(ax,(xs[i]+widths[i],.36),(xs[i+1],.36),TEAL,True)
arrow(ax,(.885,.29),(.885,.16),AMBER,True)
arrow(ax,(.885,.16),(.08,.16),AMBER,True)
arrow(ax,(.08,.16),(.08,.29),AMBER,True)
ax.text(.49,.19,'GWT-Reentry: bestätigtes Ausgabeereignis',ha='center',color=AMBER)
ax.text(.01,.045,'Gestrichelt = vorgeschlagene Integration; kein Nachweis einer Live-Runtime.',color=GRAY)
finish(fig,'fig01_boundaries')

# Figure 2: symbolic time axis; no fabricated measurements or latency budgets.
fig,ax=plt.subplots(figsize=(6.7,3.65));fig.subplots_adjust(.035,.04,.985,.95)
ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
ax.text(0,.97,'Messgrenzen bei Double-talk und Abbruch',weight='bold',color=NAVY)
for y,label in [(.75,'Mikrofon'),(.55,'Ausgabe'),(.35,'Kontrolle')]:
    ax.text(.005,y,label,va='center',color=NAVY)
    ax.plot([.19,.97],[y,y],color='#D9E0E5',lw=1)
box(ax,(.19,.70),.09,.10,'Sprache',TEAL)
box(ax,(.55,.70),.22,.10,'Double-talk',AMBER)
box(ax,(.39,.50),.45,.10,'PCM der Epoche e',TEAL)
box(ax,(.55,.30),.19,.10,'Cancel: e → e+1',AMBER)
for x,y,lab in [(.28,.70,'t₀'),(.39,.50,'t₁'),(.55,.30,'t_c'),(.84,.50,'tₛ')]:
    ax.plot([x,x],[y-.065,y+.12],color=NAVY,lw=1)
    ax.text(x,y+.14,lab,ha='center',color=NAVY)
ax.text(.87,.44,'Ruhe',color=GRAY)
ax.text(.01,.20,'t₀: physisches Ende der Eingabe · t₁: erster physischer Sprachoutput',color=NAVY)
ax.text(.01,.14,'t_c: akzeptiertes Cancel · tₛ: letzter alter Output oberhalb der Ruhegrenze',color=NAVY)
ax.text(.01,.08,'E2E-Antwort = t₁ − t₀     Abbruchnachlauf = tₛ − t_c',color=TEAL,weight='bold')
ax.text(.01,.02,'Extern synchronisiert messen; alte Epochen verwerfen. Zeitachse schematisch.',color=GRAY)
finish(fig,'fig02_timing')

# Figure 3: read the real eight held-out rows. No smoothing or inferred MOS.
rows=[]
pilot_data = ROOT/'lab/speechpilot/results.txt' if (ROOT/'lab/speechpilot/results.txt').is_file() else ROOT/'speechpilot/results.txt'
for line in pilot_data.read_text().splitlines():
    p=line.split()
    if len(p)==6 and p[0].isdigit():rows.append([float(v) for v in p])
d=np.asarray(rows); assert d.shape==(8,6)
fig,axs=plt.subplots(1,2,figsize=(6.7,3.7),sharey=True)
fig.subplots_adjust(left=.10,right=.98,bottom=.30,top=.82,wspace=.13)
x=np.arange(8)
for ax,b,m,title in [(axs[0],2,3,'A  Geschätzte Bandleistung'),(axs[1],4,5,'B  Reanalysiertes PCM')]:
    ax.vlines(x,d[:,m],d[:,b],color='#BDC9D0',lw=2)
    ax.plot(x,d[:,b],'o',color=AMBER,label='Feste Interpolation',ms=4)
    ax.plot(x,d[:,m],'o',color=TEAL,label='Trainiertes Residuum',ms=4)
    ax.set_title(title,loc='left',color=NAVY,pad=10)
    ax.set_xticks(x,[f'{int(i):02d}' for i in d[:,0]])
    ax.set_xlabel('Gehaltener Satz (ID)');ax.set_ylim(2.8,8.1)
    ax.grid(axis='y',color='#E5E9ED',lw=.7);ax.set_axisbelow(True)
    ax.spines[['top','right']].set_visible(False)
axs[0].set_ylabel('Log-Bandleistungsfehler (dB) ↓')
fig.suptitle('Deutscher Oracle-Pilot: alle acht Satzpaare',x=.10,ha='left',color=NAVY,fontsize=11,weight='bold')
handles,labels=axs[0].get_legend_handles_labels()
fig.legend(handles,labels,loc='lower center',bbox_to_anchor=(.52,.125),ncol=2,frameon=False)
fig.text(.10,.095,'Gepoolt: 6,097 → 3,641 dB (A); 7,333 → 5,081 dB (B).',color=NAVY)
fig.text(.10,.035,'8 Sätze · 20,97 s · 1 Sprecher · Oracle-Features; kein TTS-/Hörqualitätsnachweis.',color=GRAY)
finish(fig,'fig03_oracle_pilot')

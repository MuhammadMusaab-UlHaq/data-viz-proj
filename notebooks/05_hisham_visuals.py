"""V4, V8 and accessibility QA. Run from anywhere inside the project.
Requires pandas, numpy, matplotlib. V8 requires data/clean/persons_clean.csv.
"""
from pathlib import Path
import json
import os
import zipfile
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_rgb
from matplotlib.ticker import PercentFormatter
ROOT = Path(__file__).resolve().parents[1]
AGG, FIG, DESIGN = ROOT/'data/agg', ROOT/'figures', ROOT/'design'
for p in (AGG, FIG, DESIGN): p.mkdir(parents=True, exist_ok=True)
INK='#191919'; INK_SECONDARY='#595959'; GRID='#E7E7E7'; BLUE='#0072B2'; LIGHT_LINE='#B6D5F8'
CATEGORICAL=['#0072B2','#D55E00','#009E73','#E69F00','#CC79A7','#56B4E9','#333333','#767676']
SEQUENTIAL=['#EFF6FC','#D2E6F5','#A0C8E5','#569AC9','#166DA9','#083A70']
SOURCE='Source: NYPD via NYC Open Data, downloaded 2026-11-24; partial November excluded.'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.titleweight':'bold','axes.titlelocation':'left','axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'savefig.dpi':220,'savefig.bbox':'tight','figure.facecolor':'white','axes.facecolor':'white','text.color':INK})
DAYS=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
def linear(rgb):
    rgb=np.asarray(rgb); return np.where(rgb<=0.04045,rgb/12.92,((rgb+0.055)/1.055)**2.4)
def srgb(rgb):
    rgb=np.clip(rgb,0,1); return np.where(rgb<=0.0031308,12.92*rgb,1.055*rgb**(1/2.4)-0.055)
def luminance(rgb): return float(linear(rgb) @ np.array([.2126,.7152,.0722]))
def contrast(a,b):
    a,b=sorted([luminance(a),luminance(b)]); return (b+.05)/(a+.05)
def text_colour(rgb):
    return 'white' if contrast(rgb,[1,1,1])>=contrast(rgb,[0,0,0]) else 'black'
# Machado et al. 2009 severity-100 matrices, in linear RGB.
MATRICES={'Protanopia':np.array([[.152286,1.052583,-.204868],[.114503,.786281,.099216],[-.003882,-.048116,1.051998]]),'Deuteranopia':np.array([[.367322,.860646,-.227968],[.280085,.672501,.047413],[-.011820,.042940,.968881]]),'Tritanopia':np.array([[1.255528,-.076749,-.178779],[-.078411,.930809,.147602],[.004733,.691367,.303900]])}
def simulate(rgb,kind):
    if kind=='Normal': return rgb
    if kind=='Grayscale': return np.repeat(srgb(linear(rgb) @ np.array([.2126,.7152,.0722]))[...,None],3,axis=-1)
    return srgb(linear(rgb) @ MATRICES[kind].T)
def label_style(rgb):
    views=[simulate(np.asarray(rgb),k) for k in ['Normal',*MATRICES,'Grayscale']]
    opts=[(min(contrast(v,to_rgb(c)) for v in views),c) for c in ['black','white']]
    score,c=max(opts)
    return (c,None) if score>=4.5 else ('black',dict(facecolor='white',edgecolor='none',boxstyle='round,pad=0.13'))
def save(fig,name):
    fig.savefig(FIG/(name+'.png')); fig.savefig(FIG/(name+'.svg')); plt.close(fig)
def v4():
    df=pd.read_csv(AGG/'hour_weekday.csv').set_index('hour').reindex(index=range(24),columns=DAYS)
    if df.isna().any().any(): raise ValueError('Missing hour/day cells in aggregation')
    vals=df.to_numpy(); cmap=LinearSegmentedColormap.from_list('project_blue',SEQUENTIAL); norm=plt.Normalize(0,vals.max())
    fig,ax=plt.subplots(figsize=(11,11.4)); fig.subplots_adjust(left=.12,right=.88,top=.87,bottom=.10)
    im=ax.imshow(vals,cmap=cmap,norm=norm,aspect='auto'); ax.set_xticks(range(7),[d[:3] for d in DAYS],fontweight='bold'); ax.xaxis.tick_top(); ax.set_yticks(range(24),[f'{h:02d}:00' for h in range(24)]); ax.set_ylabel('Crash hour (local time)'); ax.tick_params(length=0,pad=6)
    ax.set_xticks(np.arange(-.5,7,1),minor=True); ax.set_yticks(np.arange(-.5,24,1),minor=True); ax.grid(which='minor',color='white',linewidth=.7); ax.tick_params(which='minor',bottom=False,left=False); ax.axvline(4.5,color=INK,linewidth=2)
    ratios=[]
    for i,j in np.ndindex(vals.shape):
        rgb=cmap(norm(vals[i,j]))[:3]; tc,bg=label_style(rgb); ratios.append(contrast([1,1,1] if bg else rgb,to_rgb(tc))); ax.text(j,i,f'{vals[i,j]:,}',ha='center',va='center',fontsize=9,color=tc,bbox=bg,fontweight='bold' if (i,j)==(16,4) else 'normal')
    from matplotlib.patches import Rectangle
    ax.add_patch(Rectangle((4-.49,16-.49),.98,.98,fill=False,edgecolor='white',lw=2.3))
    cb=fig.colorbar(im,ax=ax,pad=.035,shrink=.78); cb.set_label('Recorded crashes'); cb.ax.yaxis.set_major_formatter(lambda x,pos:f'{x:,.0f}'); cb.outline.set_visible(False)
    fig.text(.12,.955,'V4 | Crashes peak during weekday commutes',fontsize=18,fontweight='bold'); fig.text(.12,.921,'Weekend early-morning counts are higher; Friday at 16:00 is the busiest cell.',fontsize=11,color=INK_SECONDARY)
    fig.text(.12,.063,f'{vals.sum():,} crashes | July 2012-October 2026 | counts, not exposure-adjusted risk.',fontsize=10,color=INK_SECONDARY); fig.text(.12,.039,SOURCE,fontsize=9,color=INK_SECONDARY)
    save(fig,'V4_hour_weekday_heatmap')
    z=df.loc[1:4].sum(); week=z.iloc[:5].mean(); weekend=z.iloc[5:].mean()
    print(f'V4: {vals.sum():,} crashes; Friday 16:00 {df.loc[16,"Friday"]:,}; weekend/weekday 01:00-04:59 = {weekend/ week:.3f}; minimum label contrast {min(ratios):.2f}:1')
    # Quantitative check of every cell under each simulation; show the actual heatmap with no labels in the QA sheet.
    kinds=['Normal',*MATRICES,'Grayscale']; rgb=cmap(norm(vals))[...,:3]
    fig,axs=plt.subplots(1,5,figsize=(15,7),sharey=True); fig.subplots_adjust(top=.84,bottom=.17,wspace=.25,left=.07,right=.98)
    qa=[]
    for ax,kind in zip(axs,kinds):
        sim=simulate(rgb,kind); ax.imshow(sim,aspect='auto'); ax.set_title(kind,fontsize=11); ax.set_xticks(range(7),[d[0] for d in DAYS]); ax.set_yticks(range(0,24,3),[f'{i:02d}:00' for i in range(0,24,3)]); ax.tick_params(length=0); ax.axvline(4.5,color=INK,lw=1)
        cr=[contrast([1,1,1] if label_style(rgb[i,j])[1] else sim[i,j],to_rgb(label_style(rgb[i,j])[0])) for i,j in np.ndindex(vals.shape)]
        # darkness order checked at 256 points
        scale=simulate(cmap(np.linspace(0,1,256))[:,:3],kind); lum=np.array([luminance(v) for v in scale]); mono=bool(np.all(np.diff(lum)<=1e-7))
        qa.append((kind,min(cr),mono)); ax.set_xlabel(f'Min. text contrast\n{min(cr):.2f}:1')
    fig.suptitle('Accessibility check | V4 heatmap',x=.07,ha='left',fontsize=19,fontweight='bold'); fig.text(.07,.88,'Simulated full-severity colour vision deficiencies and grayscale. Identical scale in each view.',fontsize=11,color=INK_SECONDARY); fig.text(.07,.055,'Cell values are printed in the production chart; simulated views show colour encoding alone. Simulation is not a substitute for user testing.',fontsize=10,color=INK_SECONDARY)
    fig.savefig(DESIGN/'V4_colourblind_checks.png'); plt.close(fig)
    pd.DataFrame(qa,columns=['simulation','min_label_contrast_ratio','monotonic_luminance']).to_csv(DESIGN/'V4_accessibility_results.csv',index=False)
    return df
BINS=[0,15,24,34,44,54,64,74,110]; LABELS=['1-15','16-24','25-34','35-44','45-54','55-64','65-74','75+']; STATUSES=['Injured','Killed']
def v8():
    path=Path(os.environ.get('PERSONS_CLEAN_PATH', str(ROOT/'data/clean/persons_clean.csv')))
    if not path.exists(): print('V8 NOT GENERATED: missing cleaned person table'); return None
    archive=zipfile.ZipFile(path) if path.suffix.lower()=='.zip' else None
    stream=archive.open('persons_clean.csv') if archive else path
    counts=pd.DataFrame(0,index=LABELS,columns=STATUSES); totals=pd.Series(0,index=STATUSES,dtype='int64')
    for part in pd.read_csv(stream,usecols=['crash_datetime','is_partial_month','person_injury','person_age'],chunksize=200_000):
        dates=pd.to_datetime(part.crash_datetime,errors='coerce'); partial=part.is_partial_month.astype(str).str.lower().eq('true')
        part=part.loc[dates.notna() & ~partial & dates.ge('2012-07-01') & dates.lt('2026-11-01') & part.person_injury.isin(STATUSES)].copy()
        totals=totals.add(part.person_injury.value_counts().reindex(STATUSES,fill_value=0),fill_value=0)
        age=pd.to_numeric(part.person_age,errors='coerce'); part['age_group']=pd.cut(age,BINS,labels=LABELS,right=True)
        counts=counts.add(pd.crosstab(part.age_group,part.person_injury).reindex(index=LABELS,columns=STATUSES,fill_value=0),fill_value=0)
    if archive:
        stream.close(); archive.close()
    known=counts.sum(); missing=totals-known
    if (known==0).any(): raise ValueError('No known ages in at least one victim category')
    shares=counts.div(known,axis=1)*100
    out=pd.DataFrame({'age_group':LABELS,'injured_count':counts.Injured.values,'killed_count':counts.Killed.values,'injured_pct':shares.Injured.values,'killed_pct':shares.Killed.values}); out.to_csv(AGG/'victim_age.csv',index=False)
    pd.DataFrame({'total':totals,'known_age':known,'missing_age':missing,'missing_pct':missing/totals*100}).to_csv(AGG/'victim_age_coverage.csv')
    fig,axs=plt.subplots(1,2,figsize=(12,6.4),sharey=True); fig.subplots_adjust(left=.12,right=.94,top=.76,bottom=.22,wspace=.33); maxval=max(10,shares.to_numpy().max()*1.43)
    for ax,status,color in zip(axs,STATUSES,[BLUE,CATEGORICAL[1]]):
        bars=ax.barh(LABELS,shares[status],color=color); ax.set_xlim(0,maxval); ax.set_title(f'{status} | known age n = {known[status]:,}',fontsize=12); ax.set_xlabel('Share of known-age victims (%)'); ax.xaxis.set_major_formatter(PercentFormatter(100)); ax.grid(axis='x',color=GRID); ax.set_axisbelow(True)
        for b,p,n in zip(bars,shares[status],counts[status]): ax.text(p+maxval*.015,b.get_y()+b.get_height()/2,f'{p:.1f}% ({n:,})',va='center',fontsize=9,color=INK)
    axs[0].invert_yaxis(); axs[0].set_ylabel('Age group (years)')
    fig.text(.12,.94,'V8 | Age distribution of injured and killed people',fontsize=17,fontweight='bold'); fig.text(.12,.89,'Separate percentages allow comparison despite the large difference in total counts.',fontsize=11,color=INK_SECONDARY)
    fig.text(.12,.11,f'Age unavailable: injured {missing.Injured:,} ({missing.Injured/totals.Injured:.1%}); killed {missing.Killed:,} ({missing.Killed/totals.Killed:.1%}).',fontsize=10,color=INK_SECONDARY); fig.text(.12,.075,'July 2012-October 2026 | victims with valid recorded age only in bars; not age-specific risk.',fontsize=9,color=INK_SECONDARY); fig.text(.12,.04,SOURCE,fontsize=9,color=INK_SECONDARY)
    save(fig,'V8_victim_age'); print('V8 generated. Highest known-age share:',shares.idxmax().to_dict()); return out
if __name__=='__main__': v4(); v8()

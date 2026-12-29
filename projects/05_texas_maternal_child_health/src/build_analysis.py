from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data/raw/dshs_maternal_child_health_published_aggregates.csv'
OUT=ROOT/'outputs'; OUT.mkdir(exist_ok=True)
(ROOT/'excel').mkdir(exist_ok=True); (ROOT/'reports').mkdir(exist_ok=True)
df=pd.read_csv(DATA)
key=['year','indicator_code','population_group']
bad=(df.value.lt(0)|(df.unit.str.startswith('percent')&df.value.gt(100)))
checks=[
 {'check':'Expected row count','result':len(df),'status':'PASS' if len(df)==350 else 'FAIL'},
 {'check':'Duplicate business keys','result':int(df.duplicated(key).sum()),'status':'PASS' if not df.duplicated(key).any() else 'FAIL'},
 {'check':'Missing cells','result':int(df.isna().sum().sum()),'status':'PASS' if not df.isna().any().any() else 'REVIEW'},
 {'check':'Out-of-range values','result':int(bad.sum()),'status':'PASS' if not bad.any() else 'FAIL'},
 {'check':'Provisional observations','result':int(df.provisional_flag.astype(str).str.lower().isin(['true','1']).sum()),'status':'REVIEW'}]
pd.DataFrame(checks).to_csv(OUT/'data_quality_checks.csv',index=False)
state=df[df.population_group.eq('Texas')]
summary=state.pivot(index='indicator_code',columns='year',values='value').reset_index()
meta=df[['indicator_code','indicator_name','unit','source_table']].drop_duplicates()
summary=meta.merge(summary,on='indicator_code')
summary['absolute_change']=summary[2021]-summary[2012]
summary['relative_change_pct']=summary.absolute_change/summary[2012]*100
summary.to_csv(OUT/'trend_summary.csv',index=False)
latest=df[df.year.eq(2021)].copy()
latest.to_csv(OUT/'group_comparison_2021.csv',index=False)
gaps=[]
for code,g in latest[latest.population_group.ne('Texas')].groupby('indicator_code'):
 hi=g.loc[g.value.idxmax()]; lo=g.loc[g.value.idxmin()]
 gaps.append({'indicator_code':code,'indicator_name':hi.indicator_name,'highest_group':hi.population_group,'highest_value':hi.value,'lowest_group':lo.population_group,'lowest_value':lo.value,'absolute_gap':hi.value-lo.value,'unit':hi.unit})
pd.DataFrame(gaps).to_csv(OUT/'group_gaps_2021.csv',index=False)
with sqlite3.connect(OUT/'maternal_child_health.sqlite') as con:
 df.to_sql('health_indicators',con,if_exists='replace',index=False)
for code,g in state.groupby('indicator_code'):
 g=g.sort_values('year')
 plt.figure(figsize=(8,4)); plt.plot(g.year,g.value,marker='o')
 plt.title(g.indicator_name.iloc[0]+' — Texas, 2012–2021')
 plt.xlabel('Year'); plt.ylabel(g.unit.iloc[0]); plt.tight_layout()
 plt.savefig(OUT/(code+'.png'),dpi=150); plt.close()
fig=px.line(df,x='year',y='value',color='population_group',facet_col='indicator_name',facet_col_wrap=2,markers=True)
fig.write_html(ROOT/'dashboard/dashboard.html',include_plotlyjs='cdn')
with pd.ExcelWriter(ROOT/'excel/texas_maternal_child_health_analysis.xlsx',engine='openpyxl') as w:
 df.to_excel(w,sheet_name='Raw Data',index=False)
 summary.to_excel(w,sheet_name='Trend Summary',index=False)
 latest.to_excel(w,sheet_name='2021 Comparison',index=False)
 pd.DataFrame(checks).to_excel(w,sheet_name='Data Quality',index=False)
 pd.DataFrame(gaps).to_excel(w,sheet_name='Group Gaps',index=False)
rows=[['Indicator','2012','2021','Change']]
for _,r in summary.iterrows(): rows.append([r.indicator_name,str(r[2012]),str(r[2021]),f"{r.absolute_change:+.1f}"])
styles=getSampleStyleSheet()
story=[Paragraph('Texas Maternal & Child Health: Executive Brief',styles['Title']),
 Paragraph('Independent analysis of published Texas DSHS aggregate indicators, 2012–2021. Not an HHSC product.',styles['BodyText']),
 Spacer(1,12),Table(rows,repeatRows=1),Spacer(1,12),
 Paragraph('Statewide teen birth rate and maternal smoking declined; first-trimester prenatal care improved modestly. Maternal hypertension, maternal diabetes, and low-birth-weight prevalence increased. Group differences are descriptive and unadjusted.',styles['BodyText']),
 Spacer(1,8),Paragraph('Limitations: 2021 source values are provisional. Birth-certificate data may underreport some maternal conditions. Aggregate data cannot validate individual records or establish causality.',styles['BodyText'])]
story[3].setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#17324D')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),.4,colors.grey)]))
SimpleDocTemplate(str(ROOT/'reports/executive_brief.pdf'),pagesize=letter).build(story)
print(f'Built outputs from {len(df)} published aggregate observations.')

from model import *
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from pptx import Presentation
from pptx.util import Inches,Pt
w=Workbook(); ws=w.active;ws.title='Reconstruction';ws.append(header)
for i,r in enumerate(rows,2):
 ws.append(r);ws.cell(i,4,f'=B{i}+C{i}');ws.cell(i,10,f'=SUM(C{i},E{i}:I{i})')
 if i>=4:ws.cell(i,11,f'=SUM(J{i-2}:J{i})')
ws.append(['Total', '=SUM(B2:B10)','=SUM(C2:C10)','=SUM(D2:D10)','=SUM(E2:E10)','=SUM(F2:F10)','=SUM(G2:G10)','=SUM(H2:H10)','=SUM(I2:I10)','=SUM(J2:J10)'])
for title,heads,data in [('PSR',['Season','Limit','Restated loss','Breach','FMV breach'],psr),('UEFA',['Season','Breach EUR','FMV breach EUR'],uefa),('Peers',['Club','2017/18 EUR revenue'],peers)]:
 sh=w.create_sheet(title);sh.append(heads)
 for i,r in enumerate(data,2):
  sh.append(r)
  if title=='PSR':sh.cell(i,4,f'=C{i}-B{i}')
sh=w.create_sheet('Stress assumptions');sh.append(['Scenario','Matchday factor','UEFA factor','Domestic factor','Commercial factor','Fine GBP m','Sales cash assumption GBP m'])
for k,v in scenarios.items():sh.append([k,*v])
sh.append(['FY2025 baseline',75.084,70.651,207.976,340.383,620.685,'Cost proxy in F6']);sh.append(['Cost response coefficient',.45])
out=w.create_sheet('Stress calculation');out.append(['Scenario','Year','Revenue','Cost proxy','Net proxy','Cumulative','Funding gap'])
for j,k in enumerate(scenarios,2):
 for year in range(1,5):
  i=out.max_row+1; a="'Stress assumptions'!";out.append([k,year,f'=SUMPRODUCT({a}B{j}:E{j},{a}$B$6:$E$6)',f'={a}$F$6*(1-(1-{a}B{j})*{a}$B$7)^B{i}',f'=C{i}-D{i}+IF(B{i}=1,{a}G{j}-{a}F{j},0)',f'=E{i}'+(f'+F{i-1}' if year>1 else ''),f'=MAX(0,-F{i})'])
for name in ['sources']:
 sh=w.create_sheet('Sources')
 with (P/'data'/f'{name}.csv').open() as f:
  for r in csv.reader(f):sh.append(r)
sh=w.create_sheet('Checks');sh.append(['Test','Result']);sh.append(['Tagged total','=ABS(Reconstruction!C11-830.69)<0.000001']);sh.append(['Base total','=ABS(Reconstruction!B11-119.25)<0.000001']);sh.append(['Fordham expense','=ABS(Reconstruction!I11-49.414)<0.000001'])
for sh in w:
 sh.freeze_panes='B2';sh.auto_filter.ref=sh.dimensions
 for c in sh[1]:c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='163458')
 for col in sh.columns:
  letter=col[0].column_letter;sh.column_dimensions[letter].width=min(65,max(15,max(len(str(c.value or '')) for c in col)+2))
w.save(P/'outputs/model.xlsx')
topics=[
('Executive decision','The primary decision is whether the regulatory capital picture survives a change in sponsorship accounting. Maintain a separate contingency funding plan. City denies wrongdoing and appeals; no sanction has been set.'),
('Evidence hierarchy','Commission factual findings are not final appellate findings. Use the official publication, club financial report and comparable revenue table. Record source locators; keep assumptions outside factual tables.'),
('Funding mechanics','The commission differentiates sponsor base fees from owner tagged sums. Equity can fund cash outlays but does not automatically count as qualifying revenue.'),
('Nine-year bridge','Appendix 24 and main paragraph 72 support the annual corrections. Owner tagged total is £830.69m; genuine base fees total £119.25m.'),
('Remuneration','Appendix 24 paragraph 37 identifies Mancini and Touré payments and Cook severance. Add omitted expenses to the counterfactual.'),
('Fordham','Remove £24.5m income in 2012/13, reverse £1.5m and £5.625m in later years; add £49.414m expenses. Net versus gross matters.'),
('PSR','Three-year windows overlap. Compare £205.8m, £186.3m and £282.1m breaches against the £105m limit. Do not sum overlapping windows.'),
('Alternative valuation','Appendix 30 provides high FMV case excesses of £109.4m, £74.5m and £141.3m. All remain above the cap.'),
('UEFA','Appendix 29 provides five monitoring-period excesses, in euros, reflecting settlement adjustments; do not combine with domestic pounds.'),
('Peer benchmark','Deloitte comparable 2017/18 total revenue provides scale, not fair value or causal inference. Wages and transfers are not verified in this version.'),
('Counterfactual','Hold activity fixed and remove the identified reporting advantage. The rolling adjustment is a mechanical accounting sensitivity, not literal transfer budget.'),
('Current baseline','FY2025 reported £694.094m revenue, £620.685m operating expenses excluding player trading. These are not historical corrected accounts.'),
('Scenario design','Hypothetical multipliers for four revenue sources; cost response is a sensitivity. No event probabilities. Fine and disposal cash are assumptions.'),
('No Europe','Set UEFA revenue to zero while other categories respond to event-specific multipliers. This isolates revenue concentration, not automatic contractual losses.'),
('Relegation','Domestic broadcasting and commercial drivers contract; modeled costs adjust gradually. Contract-specific clauses require diligence.'),
('Expulsion','Illustrates an extreme revenue interruption only. Admission to another league and timing are uncertain.'),
('Liquidity proxy','Cumulative net proxy excludes capex, tax, working capital, debt and transfer instalments. It is not cash flow or a financing commitment.'),
('Governance','Independent verification of beneficial payer and contractual terms, signed side-letter register, related-party disclosures and auditor escalation.'),
('Regulatory incentives','Information asymmetry weakens deterrence. Sanctions should reflect proven misconduct, proportionality and procedural rights rather than arithmetic alone.'),
('Action plan','Board: verify agreements and liquidity. Regulator: reconcile filings and independent confirmations. Sporting director: gate commitments on downside funding.'),
('Limitations and update','Full historical statements, panel wages and transfer data are missing. Update when appeal and sanction determinations are published. Avoid trophy causation.')]
styles=getSampleStyleSheet();story=[]
for i,(title,body) in enumerate(topics):
 story.extend([Paragraph('FOOTBALL FINANCE | INDEPENDENT RESEARCH | 06 DEC 2026',styles['Normal']),Spacer(1,24),Paragraph(title,styles['Title']),Paragraph(body,styles['BodyText']),Spacer(1,18)])
 if i in (3,6,8,9):
  data={3:[['Season','Base','Tagged','Net correction']]+[[r[0],round(r[1],2),round(r[2],2),round(r[-2],2)] for r in rows],6:[['Season','Limit','Loss','Excess','FMV']]+psr,8:[['Season','EUR excess','FMV excess']]+uefa,9:[['Club','EUR m']]+peers}[i]
  t=Table(data);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#163458')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.whitesmoke,colors.white]) ]));story.append(t)
 if i in (13,14,15):
  k=list(scenarios)[i-12]; t=Table([['Year','Revenue','Cost','Net','Cumulative','Gap']]+[[r[0],*[round(v,1) for v in r[1:]]] for r in stress(scenarios[k])]);story.append(t)
 story.append(Spacer(1,20));story.append(Paragraph('Source: see data/sources.csv; decision Appendix 24, 29 and 30; FY2025 official financial report; Deloitte revenue benchmark. Figures in GBP m unless marked EUR.',styles['Normal']))
 if i<len(topics)-1:story.append(PageBreak())
SimpleDocTemplate(str(P/'outputs/report.pdf')).build(story)
prs=Presentation()
for title,body in [topics[i] for i in [0,1,2,3,5,6,7,8,9,10,12,15,17,20]]:
 slide=prs.slides.add_slide(prs.slide_layouts[1]);slide.shapes.title.text=title;slide.placeholders[1].text=body
prs.save(P/'outputs/briefing.pptx')

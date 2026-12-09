import json,pathlib
p=pathlib.Path(__file__).parent;d=json.loads((p/'deals.json').read_text())
common=[['R1','US merger guidelines, section 2.1','2023-12','Guidance','https://www.justice.gov/atr/herfindahl-hirschman-index'],['R2','S&P corporate methodology overview','2024','Methodology','https://www.spglobal.com/content/dam/spglobal/ratings/en/documents/pdfs/041019_howweratenonfinancialcorporateentities.pdf']]
markets={'circuit':[
['WESCO',12.35,'WCC','Acquirer; electrical distribution and data infrastructure','https://stockanalysis.com/stocks/wcc/financials/ratios/'],
['Grainger',17.07,'GWW','Broad MRO distributor; higher margin','https://stockanalysis.com/stocks/gww/financials/ratios/'],
['Fastenal',25.23,'FAST','Industrial distribution; high margin, outlier','https://stockanalysis.com/stocks/fast/financials/ratios/'],
['Rexel',12.21,'RXL','Target reference; excluded from peer range','https://stockanalysis.com/quote/epa/RXL/financials/ratios/']],
'glacier':[
['Nestlé',15.79,'NESN','Acquirer; diversified food/beverages','https://stockanalysis.com/quote/swx/NESN/financials/ratios/'],
['Unilever',13.78,'UL','Consumer products; home/personal care exposure','https://stockanalysis.com/stocks/ul/financials/ratios/'],
['Mondelez',17.63,'MDLZ','Branded snacks; different category mix','https://stockanalysis.com/stocks/mdlz/financials/ratios/?p=quarterly'],
['Kimberly-Clark',12.61,'KMB','Staples distribution; paper/hygiene, boundary peer','https://stockanalysis.com/stocks/kmb/financials/ratios/'],
['Danone',13.07,'BN','Target reference; excluded from peer range','https://stockanalysis.com/quote/epa/BN/financials/ratios/']]}
for k,x in d.items():
 x['sources']=[s for s in x['sources'] if s[0] not in ['R1','R2'] and not s[0].startswith('MKT') and not s[0].startswith('FIN')]+common
 if k in markets:
  x['valuation_peers']=[dict(zip(['name','multiple','ticker','rationale','url'],row)) for row in markets[k]]
  for i,z in enumerate(markets[k]):
   x['sources'].append([f'MKT{i+1}',z[0]+' year-end valuation ratios','retrieved 2026-12-09','FY2025; vendor basis',z[-1]])
  x['market_target_ev']={'circuit':14224,'glacier':58403}[k]
  x['market_target_cap']={'circuit':9825,'glacier':49156}[k]
x=d['atlas'];x['debt_disclosures']=[['Herc combined',2026,26,'USD','Nominal debt principal','FIN1'],['Herc combined',2027,21,'USD','Nominal debt principal','FIN1'],['Herc combined',2028,497,'USD','Nominal debt principal','FIN1'],['Herc combined',2029,819,'USD','Nominal debt principal','FIN1'],['Herc combined',2030,3713,'USD','Nominal debt principal','FIN1'],['Herc combined','2031+',3027,'USD','Nominal debt principal','FIN1']]
x['sources']+=[['FIN1','Herc FY2025 10-K, Note 8 debt','2026-02','2025-12-31','https://s25.q4cdn.com/161720633/files/doc_financials/2025/q4/Herc-2025-Form-10-K-Final.pdf#page=67'],['FIN2','Herc FY25 earnings deck: ratings and debt','2026-02','FY2025','https://www.sec.gov/Archives/edgar/data/1364479/000136447926000049/herc2025q4-earningsprese.htm']]
x['rating_evidence']=[['Herc','S&P BB; Moody’s CFR Ba2','FY2025 deck (Feb 2026)','FIN2','Issuer disclosed; not an updated agency action']]
x=d['circuit'];x['debt_disclosures']=[['WESCO',period,amount,'USD','Debt principal excluding discount/fees','C2'] for period,amount in [('2026',25),('2027–28',2655.1),('2029–30',1497.2),('2031+',1652.1)]]+[['Rexel',period,amount,'EUR',typ,'FIN1'] for period,amount,typ in [(2026,483,'Securitization'),(2027,80,'Bonds / Schuldschein'),(2028,856,'Securitization'),(2028,1000,'Bonds / Schuldschein'),(2029,140,'Securitization'),(2029,220,'Bonds / Schuldschein'),(2030,800,'Bonds / Schuldschein')]]
x['sources']+=[['FIN1','Rexel FY2025 debt maturity deck p.23','2026-02','FY2025','https://www.rexel.com/app/uploads/2026/02/Rexel-Fourth-quarter-sales-FY-2025-results.pdf#page=23'],['FIN2','Rexel S&P report','2025-07-21','As of report date','https://www.rexel.com/app/uploads/2026/02/SP-Rating-250721.pdf#page=6']]
x['rating_evidence']=[['Rexel','S&P BB+ / Stable / B','2025-07-21','FIN2','Historical issuer credit rating; not a new rating']]
x=d['glacier'];x['debt_disclosures']=[['Danone',period,amount,'EUR',typ,'G7'] for period,amount,typ in [(2026,1701,'Bond'),(2026,1357,'Short-term instruments'),(2026,323,'Put option liabilities'),(2027,1600,'Bond'),(2028,1600,'Bond'),(2029,1600,'Bond'),(2029,49,'Put option liabilities'),(2030,1400,'Bond'),(2031,1569,'Bond'),(2032,600,'Bond'),(2033,800,'Bond'),('Undated',1000,'Hybrid financing')]]
x['sources']+=[['FIN1','Nestlé debt issuance prospectus','2025-05','Prospectus date','https://www.nestle.com/sites/default/files/2025-05/nestle-dip-prospectus-may-2025.pdf#page=50']]
x['rating_evidence']=[['Nestlé guaranteed senior long-term obligations','S&P AA−; Moody’s Aa3','2025-05','FIN1','Historical debt ratings; not post-deal or current issuer ratings']]
(p/'deals.json').write_text(json.dumps(d,indent=2))

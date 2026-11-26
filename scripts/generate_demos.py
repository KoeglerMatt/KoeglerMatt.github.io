"""Deterministic fictional inputs and spreadsheet specifications. No employer data."""
from pathlib import Path
import csv, io, json, random, zipfile, calendar
from decimal import Decimal, ROUND_HALF_UP
def money(value, digits=0):
    result=(Decimal(str(value))+Decimal("0.000000001")).quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP)
    return float(result) if digits else int(result)
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs'; random.seed(261126)
MONTHS=[f'{2024+(10+i)//12}-{(10+i)%12+1:02}' for i in range(24)]
LABEL='Illustrative data — independent demonstration. All entities, pricing, and figures are fictional.'
MONEY='$#,##0.00;($#,##0.00);"–"'
def col(n):
    s=''
    while n: n,k=divmod(n-1,26);s=chr(65+k)+s
    return s
def sheet(name,headers,rows,note='',formats=None):
    return dict(name=name,headers=headers,rows=rows,note=note or LABEL,formats=formats or {})
def sumif(sh,c,key,kcol='A',n=288): return f'SUMIFS(\'{sh}\'!${c}$6:${c}${n+5},\'{sh}\'!${kcol}$6:${kcol}${n+5},{key})'
def writecsv(path,headers,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='') as f: w=csv.writer(f,lineterminator="\n");w.writerow(headers);w.writerows(rows)

raw=[]; monthly=[]; billing=[]; computed=[]
segments=['Retail','Professional services','E-commerce']
for t,month in enumerate(MONTHS):
    for i in range(12):
        live=t>=i%4 and not(i in [3,10] and t>=21)
        trend=(1+.018*t) if i%3 else max(.25,1-.027*t)
        count=money((350+i*86)*trend*(1+.08*__import__('math').sin(t/2+i))) if live else 0
        if t==23 and i in [6,9]:count=money(count*(.65 if i==6 else .72))
        volume=money(count*(46+i*7.5),2); rate=.0025+(i%3)*.0003;fee=29+(i%3)*20 if live else 0
        support=money(12+(i%4)*7+(8 if i%3==0 else 0),2) if live else 0
        refund=10 if live and (i+t)%13==0 else 0; credit=5 if live and (i+t)%17==0 else 0
        cost=money(volume*.0011+count*.025,2); share=[.18,.24,.30,.22][i%4]
        adoption=min(4,1+(t+i)//9) if live else 0;days=3+(i%4)*9 if live else (35+30*(t-21) if t>=21 else 0)
        tickets=1+(i%3) if live else 0
        r=[month,f'Account {i+1:02}',segments[i%3],f'Partner {i%4+1:02}',volume,count,fee,rate,.08,cost,support,share,refund,credit,adoption,days,tickets]
        raw.append(r)
        row=len(raw)+5
        formulas=[f'=ROUND(G{row}+E{row}*H{row}+F{row}*I{row}-M{row}-N{row}+0.00000001,2)',f'=ROUND(MAX(0,R{row}-J{row})*L{row}+0.00000001,2)',f'=ROUND(R{row}-J{row}-S{row}-K{row},2)',f'=IF(F{row}=0,"n.a.",E{row}/F{row})',f'=IF(E{row}=0,"Inactive","Active")']
        new_account=int(live and t==i%4)
        commission=12 if new_account else 0
        formulas[2]=f'=ROUND(R{row}-J{row}-Z{row}-K{row},2)'
        monthly.append(r+formulas+[new_account,12,f'=W{row}*X{row}',f'=S{row}+Y{row}'])
        revenue=money(fee+volume*rate+count*.08-refund-credit,2);payout=money(max(0,revenue-cost)*share,2)+commission;profit=money(revenue-cost-payout-support,2)
        computed.append(dict(month=month,account=r[1],segment=r[2],partner=r[3],volume=volume,transactions=count,revenue=revenue,cost=cost,payout=payout,contribution=profit,adoption=adoption,days=days,tickets=tickets,active=bool(count)))
        gross=money(fee+volume*rate+count*.08,2);delta=-15 if live and ((t+i)%19==0 or (t==23 and i in [4,8])) else (8 if live and (t+i)%31==0 else 0)
        billed=money(gross+delta,2);failed=live and (t+i)%23==0
        cash=0 if failed else money(billed-refund-credit,2)
        b=[month,r[1],r[2],fee,volume,count,rate,.08,billed,refund,credit,'Failed' if failed else 'Paid',cash,cost,payout,support]
        b+= [f'=ROUND(D{row}+E{row}*G{row}+F{row}*H{row}+0.00000001,2)',f'=ROUND(I{row}-Q{row},2)',f'=MAX(0,-R{row})',f'=MAX(0,R{row})',f'=Q{row}-J{row}-K{row}',f'=I{row}-J{row}-K{row}-M{row}',f'=U{row}-N{row}-O{row}-P{row}']
        billing.append(b)
mh=['Month','Account','Segment','Partner','Volume','Transactions','Monthly fee','Volume rate','Per transaction','Processor cost','Support cost','Partner share','Refunds','Credits','Products used','Days inactive','Tickets','Revenue','Partner earned','Contribution','Avg transaction','Activity','New activation','Activation commission rate','Commission earned','Total compensation']
monthlySheet=lambda:sheet('Monthly',mh,monthly,'Fictional account inputs A:Q and W:X. R:V and Y:Z are Excel formulas. New activation earns a fictional $12 commission. Revenue is service fees, not processed payment volume.',{**{c:MONEY for c in ['E','G','I','J','K','M','N','R','S','T','U','X','Y','Z']},'H':'0.00%','L':'0.0%'})

projects=[]
def add(slug,title,summary,problem,categories,sheets,kpis,method,limits,recommendations,detail):
    p=dict(slug=slug,title=title,summary=summary,problem=problem,competencies=categories,type='Independent demonstration',sheets=sheets,kpis=kpis,methodology=method,limitations=limits,recommendations=recommendations,detail=detail)
    projects.append(p);return p

perfRows=[]
for t,m in enumerate(MONTHS):
    r=t+6
    perfRows.append([m,f'={sumif("Monthly","E",f"A{r}")}',f'={sumif("Monthly","F",f"A{r}")}',f'=IF(C{r}=0,"n.a.",B{r}/C{r})',f'={sumif("Monthly","R",f"A{r}")}',f'={sumif("Monthly","T",f"A{r}")}',f'=COUNTIFS(\'Monthly\'!$A$6:$A$293,A{r},\'Monthly\'!$V$6:$V$293,"Active")',f'=IF(E{r-1}=0,"n.a.",E{r}/E{r-1}-1)' if t else 'n.a.',f'=IF(E{r-12}=0,"n.a.",E{r}/E{r-12}-1)' if t>=12 else 'n.a.'])
accounts=[]
for i in range(12):
    r=i+6; ar=23*12+i+6; pr=ar-12; yr=ar-144
    accounts.append([f'Account {i+1:02}',f"='Monthly'!C{ar}",f"='Monthly'!D{ar}",f"='Monthly'!R{ar}",f"='Monthly'!R{pr}",f"='Monthly'!R{yr}",f'=IF(E{r}=0,"n.a.",D{r}/E{r}-1)',f'=IF(F{r}=0,"n.a.",D{r}/F{r}-1)',f"='Monthly'!T{ar}",f"='Monthly'!V{ar}",f'=IF(J{r}="Inactive","Review inactivity",IF(G{r}<-0.1,"Investigate decline",IF(I{r}<0,"Review service cost","Review growth options")))'])
add('customer-merchant-performance','Customer & Merchant Performance Analytics','Find growing accounts, declining activity, and margin gaps across a fictional merchant portfolio.','Revenue growth can conceal account attrition and service costs. Compare consistent account cohorts and separate payment volume from company revenue.',[5,6,2,7],[sheet('Dashboard',['Month','Volume','Transactions','Avg transaction','Revenue','Contribution','Active accounts','Revenue MoM','Revenue YoY'],perfRows,formats={'B':MONEY,'D':MONEY,'E':MONEY,'F':MONEY,'H':'0.0%','I':'0.0%'}),sheet('Accounts',['Account','Segment','Partner','Revenue current','Revenue prior','Revenue year ago','MoM','YoY','Contribution','Activity','Action'],accounts,formats={'D':MONEY,'E':MONEY,'F':MONEY,'G':'0.0%','H':'0.0%','I':MONEY}),monthlySheet()],['Company revenue = monthly fee + volume × service rate + transactions × fee − refunds − credits.','Contribution = revenue − processor cost − partner earned − support cost.','MoM and YoY compare the same period length. A zero prior denominator is n.a., not zero growth.','Retention = accounts active in both periods ÷ accounts active in the prior period. New accounts are excluded from the denominator.'],['24 months, November 2024–October 2026; 12 fictional accounts and four partners.','SUMIFS aggregates monthly account records. Account detail compares current, prior, and prior-year revenue.','Aggregate average transaction value uses total volume ÷ total transactions; it is not an average of account averages.'],['Contribution is a modeled operating measure before fixed overhead, taxes, and financing.','Small synthetic population demonstrates method and does not establish market behavior.'],['Investigate falling volume before offering discounts.','Compare service effort and margin before expanding low-contribution accounts.','Use inactivity and adoption signals to prioritize account outreach.'], 'Account, segment, partner and month filters recalculate the live dashboard.')

bh=['Month','Account','Segment','Monthly fee','Volume','Transactions','Volume rate','Per transaction','Invoice gross','Refunds','Credits','Payment state','Cash received','Processor cost','Partner earned','Support cost','Expected gross','Invoice variance','Underbilling','Overbilling','Expected net','Receivable','Contribution']
br=[]
for t,m in enumerate(MONTHS):
    r=t+6
    br.append([m]+[f'={sumif("Invoices",c,f"A{r}")}' for c in ['Q','I','J','K','S','T','M','V','U']])
bForecast=[]
for i,m in enumerate(['2026-11','2026-12','2027-01']):
    rr=i+6
    bForecast.append([m,f'=AVERAGE(\'Dashboard\'!J27:J29)*(1+$B$3)' if i==0 else f'=B{rr-1}*(1+$B$3)', 'Assumption-driven forecast, not recognized revenue'])
add('subscription-revenue-assurance','Subscription Billing & Revenue Assurance','Validate pricing and invoices, distinguish underbilling from unpaid receivables, and forecast service revenue.','Contracted monthly and transaction pricing must reconcile to invoices, refunds, cash, and outstanding receivables.',[0,1,3,2,7],[sheet('Dashboard',['Month','Expected gross','Invoiced gross','Refunds','Credits','Underbilling','Overbilling','Cash received','Receivable','Expected net'],br,formats={c:MONEY for c in 'BCDEFGHIJ'}),sheet('Forecast',['Month','Expected net forecast','Basis'],bForecast,'Edit B3: monthly growth assumption. Forecast starts from the latest three-month average.',{'B':MONEY}),sheet('Invoices',bh,billing,'Illustrative contractual prices only. Input A:P, formulas Q:W. Failed payments create receivables; underbilling is a distinct pricing difference.',{**{c:MONEY for c in ['D','E','H','I','J','K','M','N','O','P','Q','R','S','T','U','V','W']},'G':'0.00%'})],['Expected gross = monthly fee + volume × contracted rate + transactions × contracted fee.','Invoice variance = invoiced gross − expected gross. Underbilling and overbilling are reported separately.','Receivable = invoiced gross − refunds − credits − cash received.','Expected net revenue = expected gross − refunds − credits. Refunds and valid credits are not automatically revenue leakage.'],['288 account-month invoices use the same fictional activity as the performance model.','Compare expected pricing to actual invoiced charges; reconcile cash separately.','Three forecast months apply an editable growth assumption to recent expected net revenue.'],['Simple monthly service delivery is assumed. This is billing validation, not an ASC 606 compliance conclusion.','Underbilling is potential recoverable revenue subject to contract review. Failed payments may still be collected.'],['Correct recurring rate configuration before the next invoice run.','Route failed payments to collections and customer communication.','Validate refunds and credits before treating differences as leakage.'], 'The live view shows pricing variance, underbilling, overbilling, and receivables by month and segment.')

partnerRows=[]
for t,m in enumerate(MONTHS):
    for i in range(4):
        r=len(partnerRows)+6; key=f'Partner {i+1:02}'
        def ps(c):return f'SUMIFS(\'Monthly\'!${c}$6:${c}$293,\'Monthly\'!$A$6:$A$293,A{r},\'Monthly\'!$D$6:$D$293,B{r})'
        # Paid is independent mock payment-file input, with deliberately planted differences.
        earned=money(sum(x['payout'] for x in computed if x['month']==m and x['partner']==key),2)
        paid=money(earned-(45 if i==1 and t==23 else 0)+(20 if i==3 and t==22 else 0),2)
        reported=money(sum(x['revenue'] for x in computed if x['month']==m and x['partner']==key)-(70 if i==2 and t==23 else 0),2)
        partnerRows.append([m,key,f'={ps("E")}',f'={ps("R")}',f'={ps("J")}',f'={ps("Z")}',paid,reported,f'=F{r}-G{r}',f'=D{r}-H{r}',f'=D{r}-E{r}-F{r}',f'=IF(D{r}=0,"n.a.",K{r}/D{r})',f'={ps("S")}',f'={ps("Y")}'])
partnerSummary=[]
for i in range(4):
    r=i+6
    partnerSummary.append([f'Partner {i+1:02}']+[f'={sumif("Partner detail",c,f"A{r}","B",96)}' for c in ['C','D','F','G','I','J','K']])
add('partner-reseller-performance','Partner & Reseller Performance Analytics','Compare partner portfolios, calculate residual compensation, and reconcile paid amounts to earned amounts.','Partner-generated revenue, residual entitlements and payment activity need a common period and merchant mapping.',[4,5,2,3,6],[sheet('Dashboard',['Partner','Volume','Revenue','Earned compensation','Paid','Under/(over)payment','Missing reported revenue','Retained margin'],partnerSummary,formats={c:MONEY for c in 'BCDEFGH'}),sheet('Partner detail',['Month','Partner','Volume','Revenue','Processor cost','Earned compensation','Paid input','Reported revenue input','Payout gap','Revenue report gap','Retained margin','Margin %','Residual earned','Activation commissions'],partnerRows,'Paid and reported revenue are separate fictional imports. Positive payout gap means earned but unpaid; negative means overpaid.',{**{c:MONEY for c in 'CDEFGHIJK'},'L':'0.0%'}),monthlySheet()],['Residual earned = MAX(0, service revenue − processor cost) × fictional partner share.','Payout gap = earned − paid. Positive is unpaid; negative is overpaid.','Revenue report gap = internally calculated revenue − independently supplied reported revenue.','Retained margin = revenue − processor cost − partner compensation; account support cost is excluded from this measure.'],['Aggregate the same account-month inputs to four partner portfolios.','Keep a mock payment-file amount independent of the entitlement formula.','Use a three-month average and editable growth rate for the live next-month forecast.'],['Earned compensation includes residuals plus $12 per new activation. Fictional share agreements do not represent any employer or partner terms.','A report gap is an investigation item, not proof of missing cash or a realized loss.'],['Review each payout gap against payment dates and approvals before adjusting payments.','Request missing processor detail and trace reporting gaps to account records.','Compare partner growth with retained margin before changing commercial terms.'], 'Filter partner and month to inspect compensation, report gaps, margin and a scenario forecast.')

# Transaction-level reconciliation with source-only orphan keys and explicit adjustments.
activity=[];processor=[];invoice=[];bank=[];ledger=[];payments=[];adjustments=[]
for i in range(1,61):
    key=f'TX-{i:03}';gross=money(105+i*13.23,2);fee=money(gross*.026+.2,2);service=money(25+gross*.01,2);earned=money(service*.22,2)
    activity.append([key,f'Account {(i-1)%12+1:02}',gross,fee,service,earned])
    if i!=4:processor.append([key,gross,fee+(1 if i==26 else 0)])
    if i==8:processor.append([key,gross,fee+(1 if i==26 else 0)])
    if i!=12:invoice.append([key,service-(4 if i==15 else 0)+(3 if i==16 else 0)])
    if i!=20:bank.append([key,money(gross-fee-(10 if i==21 else 0),2)])
    ledger.append([key,service-(5 if i==25 else 0)])
    payments.append([key,money(earned-(2 if i==30 else 0)+(1 if i==31 else 0),2)])
processor.append(['TX-ORPHAN',123,3.4])
adjustments=[['ADJ-001','TX-015','Billing',4,'Approved','Correct invoice pricing','Billing owner','2026-11-02','CR-001'],['ADJ-002','TX-025','Ledger',5,'Approved','Post missing service revenue','Finance owner','2026-11-02','JE-001'],['ADJ-003','TX-021','Bank',10,'Proposed','Request processor settlement evidence','Reconciliation owner','2026-11-04','Pending']]
sources=[sheet('Activity',['Key','Account','Gross payment','Expected fee','Expected service revenue','Partner earned'],activity),sheet('Processor',['Key','Gross reported','Fee reported'],processor),sheet('Invoices',['Key','Service billed'],invoice),sheet('Bank',['Key','Net settled'],bank),sheet('Ledger',['Key','Service revenue posted'],ledger),sheet('Partner payments',['Key','Paid'],payments),sheet('Adjustments',['Adjustment ID','Key','Target','Amount','Approval','Action','Owner','Date','Evidence'],adjustments,'Approved adjustments are separate from original sources. Proposed adjustments do not clear differences.')]
recon=[]
keys=[x[0] for x in activity]+['TX-ORPHAN']
for i,key in enumerate(keys):
    r=i+6
    def su(sh,c):return sumif(sh,c,f'A{r}','A',next(len(s['rows']) for s in sources if s['name']==sh))
    def ct(sh):return f'COUNTIFS(\'{sh}\'!$A$6:$A${next(len(s["rows"]) for s in sources if s["name"]==sh)+5},A{r})'
    def adj(target):return f'SUMIFS(\'Adjustments\'!$D$6:$D$8,\'Adjustments\'!$B$6:$B$8,A{r},\'Adjustments\'!$C$6:$C$8,"{target}",\'Adjustments\'!$E$6:$E$8,"Approved")'
    recon.append([key,f'={ct("Activity")}',f'={ct("Processor")}',f'={ct("Invoices")}',f'={ct("Bank")}',f'={su("Activity","C")}',f'={su("Processor","B")}-F{r}',f'={su("Bank","B")}-({su("Activity","C")}-{su("Activity","D")})',f'={su("Invoices","B")}-{su("Activity","E")}',f'={su("Ledger","B")}-{su("Activity","E")}',f'={su("Partner payments","B")}-{su("Activity","F")}',f'=I{r}+{adj("Billing")}',f'=J{r}+{adj("Ledger")}',f'=H{r}+{adj("Bank")}',f'=ABS(G{r})+ABS(N{r})+ABS(L{r})+ABS(M{r})+ABS(K{r})+ABS(T{r})',f'=IF(B{r}<>1,"Unmatched activity",IF(C{r}<>1,"Processor count",IF(D{r}<>1,"Invoice count",IF(E{r}<>1,"Settlement timing",IF(U{r}<>1,"Ledger count",IF(V{r}<>1,"Partner payment count",IF(O{r}>0.01,"Amount variance","Matched")))))))','Finance operations', '2026-11-05',f'=IF(P{r}="Matched","Closed","Investigate")',f'={su("Processor","C")}-{su("Activity","D")}',f'={ct("Ledger")}',f'={ct("Partner payments")}'])
recDash=[['Records in reconciliation',len(keys)],['Unmatched or duplicate key exceptions','=COUNTIFS(\'Reconciliation\'!$P$6:$P$66,"Unmatched activity")+COUNTIFS(\'Reconciliation\'!$P$6:$P$66,"Processor count")'],['Missing invoice keys','=COUNTIFS(\'Reconciliation\'!$D$6:$D$66,0)'],['Open records','=COUNTIFS(\'Reconciliation\'!$S$6:$S$66,"Investigate")'],['Residual absolute differences','=SUM(\'Reconciliation\'!O6:O66)'],['Approved adjustment amount','=SUMIFS(\'Adjustments\'!D6:D8,\'Adjustments\'!E6:E8,"Approved")']]
add('financial-reconciliation','Financial Reconciliation & Exception Management','Trace independent payment, processor, invoice, settlement, ledger, and partner-payment sources through a complete exception lifecycle.','A matching total can hide duplicates, missing records and offsetting errors. Test key completeness and individual differences before closing the period.',[1,0,3,4,8],[sheet('Dashboard',['Measure','Value'],recDash,'A source-only orphan is included in the union of all source keys. Absolute differences are review exposure across checks, not an additive financial loss.',{'B':MONEY}),sheet('Reconciliation',['Key','Activity count','Processor count','Invoice count','Bank count','Gross activity','Processor delta','Bank delta original','Invoice delta original','Ledger delta original','Partner paid delta','Invoice delta adjusted','Ledger delta adjusted','Bank delta adjusted','Absolute differences','Exception reason','Owner','Due','Status','Processor fee delta','Ledger count','Partner payment count'],recon,'Dollar tolerance: $0.01. One synthetic settlement per transaction simplifies a production batch/deposit bridge. Approved adjustments clear only their target.',{c:MONEY for c in 'FGHIJKLMNOT'}),*sources],['Expected net settlement = gross activity − expected processing fee.','Each key must exist exactly once in activity and processor reporting. The key union includes source-only orphans.','Approved corrections are added to the relevant source comparison; proposed corrections remain excluded.','Closure requires source completeness and all residual monetary differences within $0.01.','Service revenue posted is compared to the monthly service schedule; transaction payment principal is not company revenue.'],['60 canonical payments plus one processor-only orphan; source tables deliberately include duplicates, omissions, and amount variances.','Reconcile each source independently, then assign an owner, due date, evidence reference and next action.','Use the adjustments log to preserve original values and demonstrate investigation, approval, correction, recheck and closure.'],['One settlement per payment is a teaching simplification. Real settlement batches require a separate many-to-one bridge and cutoff calendar.','Timing differences require statement evidence. Aggregate absolute differences can overlap and are not a loss estimate.','Monthly service recognition comparison illustrates completeness only, not a technical accounting opinion.'],['Recover the missing processor record and reverse the duplicate only after source verification.','Separate the unsettled payment from confirmed settlement shortages.','Recheck corrected invoices and ledger entries; retain approval and evidence references.'], 'Switch between original and approved-adjusted comparisons. Proposed corrections never clear an exception.')

health=[]
for i in range(12):
    r=i+6; ar=23*12+i+6; prior=ar-12;three=ar-36
    health.append([f'Account {i+1:02}',f"='Monthly'!C{ar}",f"='Monthly'!R{ar}",f"='Monthly'!R{prior}",f'=IF(D{r}=0,"n.a.",C{r}/D{r}-1)',f"='Monthly'!O{ar}",f"='Monthly'!P{ar}",f"='Monthly'!Q{ar}",f"='Monthly'!T{ar}",f'=IF(C{r}=0,0,MIN(100,MAX(0,100-MAX(0,-E{r})*\'Settings\'!$B$6-G{r}*\'Settings\'!$B$7-MAX(0,\'Settings\'!$B$8-F{r})*\'Settings\'!$B$9-H{r}*\'Settings\'!$B$10)))',f'=IF(C{r}=0,"Inactive",IF(J{r}<\'Settings\'!$B$11,"Review", "Monitor"))',f'=MAX(0,I{r})*\'Settings\'!$B$12',f'=IF(K{r}="Inactive","Confirm closure or paused activity",IF(K{r}="Review","Investigate account changes","Review adoption opportunity"))'])
settings=[['Revenue decline penalty',120],['Inactivity penalty per day',.8],['Target products',4],['Missing-product penalty',6],['Ticket penalty',3],['Review score below',60],['Contribution horizon months',12]]
healthDash=[['Accounts evaluated',12],['Review accounts','=COUNTIFS(\'Health\'!K6:K17,"Review")'],['Inactive accounts','=COUNTIFS(\'Health\'!K6:K17,"Inactive")'],['Average heuristic health score','=AVERAGE(\'Health\'!J6:J17)'],['12-month contribution estimate','=SUM(\'Health\'!L6:L17)']]
add('customer-health-lifecycle','Customer Health, Retention & Lifecycle Analytics','Combine activity, adoption, service effort and contribution into an explainable account-review workflow.','An account can continue generating revenue while activity declines. Review multiple signals before deciding where customer outreach can help.',[5,6,7],[sheet('Dashboard',['Measure','Value'],healthDash,'Independent demonstration extending beyond documented customer-health modeling experience. Scores are explainable heuristics, not churn probabilities.'),sheet('Settings',['Assumption','Value'],settings,'Editable demonstration assumptions. No statistical calibration or predictive accuracy is claimed.'),sheet('Health',['Account','Segment','Revenue current','Revenue prior','MoM','Products used','Days inactive','Tickets','Contribution','Health score','Review band','Contribution horizon value','Action'],health,'Tickets and adoption are synthetic signals. Zero revenue is explicitly inactive. Score thresholds do not prove that an account will churn.',{'C':MONEY,'D':MONEY,'E':'0.0%','I':MONEY,'L':MONEY}),monthlySheet()],['Health score starts at 100, subtracts revenue-decline, inactivity, adoption-gap and ticket penalties, then is capped at 0–100.','The review band uses editable thresholds; zero-revenue accounts are inactive.','Contribution horizon value = MAX(0, latest monthly contribution) × assumed horizon months. This is a simple CLV proxy, not a lifetime prediction.','Account retention compares the latest and previous month active cohorts.'],['Use latest account-month signals and compare revenue with the preceding month.','Expose every score driver and threshold in Settings.','Review account context before proposing retention, adoption or service actions.'],['Independent demonstration, not a claim of production customer-success scoring work.','No causal or predictive churn model, survival analysis, discounting, or empirical lifetime estimate.','Product count is an adoption indicator, not login telemetry.'],['Validate whether inactive accounts are seasonal, paused or closed before outreach.','Prioritize declining accounts with meaningful contribution at risk.','Offer targeted adoption help only after understanding the account context.'], 'Change the threshold and contribution horizon to see how review counts and the CLV proxy respond.')

def main():
    (OUT/'data').mkdir(exist_ok=True)
    (ROOT/'projects').mkdir(exist_ok=True)
    # CSVs contain original inputs, never executable formulas.
    datasets={'monthly_activity':(mh[:17]+mh[22:24],[r[:17]+m[22:24] for r,m in zip(raw,monthly)]),'subscription_invoices':(bh[:16],[x[:16] for x in billing])}
    for s in sources: datasets['recon_'+s['name'].lower().replace(' ','_')]=(s['headers'],s['rows'])
    for name,(headers,rows) in datasets.items():writecsv(OUT/'assets/data'/f'{name}.csv',headers,rows)
    for p in projects:
        directory=ROOT/'projects'/p['slug'];directory.mkdir(exist_ok=True)
        docs=[f'# {p["title"]}',LABEL,'## Executive summary',p['summary'],'## Business problem',p['problem'],'## Methodology',*['- '+x for x in p['methodology']],'## KPI definitions',*['- '+x for x in p['kpis']],'## Recommendations',*['- '+x for x in p['recommendations']],'## Limitations',*['- '+x for x in p['limitations']],'## Reproduce and inspect','Run `python3 scripts/generate_demos.py` for deterministic synthetic inputs. `scripts/build_workbooks.mjs` authors the Excel files with the artifact-tool runtime. Website code and data-generation scripts are assisted implementation; the portfolio demonstrates spreadsheet and business-analysis methods.','Each workbook retains editable inputs and formulas. The browser dashboard calculates from the same synthetic inputs. The static written recommendations describe the initial dataset; re-evaluate them after changing workbook inputs.','## Files',f'- [Interactive project](https://koeglermatt.github.io/projects/{p["slug"]}/)',f'- [Excel model](../../docs/assets/models/{p["slug"]}.xlsx)',f'- [CSV package](../../docs/assets/data/{p["slug"]}.zip)','- [Data dictionary](../../docs/assets/documentation/data-dictionary.csv)']
        text='\n\n'.join(docs)+'\n';(directory/'README.md').write_text(text)
        (OUT/'assets/documentation').mkdir(exist_ok=True)
        (OUT/'assets/documentation'/f'{p["slug"]}.md').write_text(text.replace('../../docs/','/'))
        files=['monthly_activity']
        if p['slug']=='subscription-revenue-assurance':files=['subscription_invoices']
        if p['slug']=='financial-reconciliation':files=['recon_'+s['name'].lower().replace(' ','_') for s in sources]
        if p['slug']=='partner-reseller-performance':
            writecsv(OUT/'assets/data/partner_payments.csv',['Month','Partner','Paid','Reported revenue'],[[r[0],r[1],r[6],r[7]] for r in partnerRows]);files+=['partner_payments']
        with zipfile.ZipFile(OUT/'assets/data'/f'{p["slug"]}.zip','w',zipfile.ZIP_DEFLATED) as z:
            for f in files:z.write(OUT/'assets/data'/f'{f}.csv',f'{f}.csv')
            z.writestr('README.txt',text)
    dictionary=[]
    definitions={
      'Month':'Calendar month key, YYYY-MM; one record per account-month in activity and invoices.',
      'Account':'Fictional account identifier. Join to monthly activity using Account and Month.',
      'Partner':'Fictional referral/reseller portfolio identifier.',
      'Segment':'Fictional business segment used to filter like-for-like account comparisons.',
      'Volume':'Processed customer payment principal in USD. Not company revenue.',
      'Transactions':'Count of processed transactions in the account-month.',
      'Monthly fee':'Contracted recurring service fee in USD; zero before activation and after inactivity.',
      'Volume rate':'Contracted service fee per dollar processed, stored as a decimal rate.',
      'Per transaction':'Contracted service fee per processed transaction in USD.',
      'Processor cost':'Modeled variable processor expense in USD.',
      'Support cost':'Modeled account servicing expense in USD; excludes fixed overhead.',
      'Partner share':'Fictional decimal share of positive service revenue less processor cost.',
      'Refunds':'Valid service-fee refunds in USD, reducing revenue and invoices.',
      'Credits':'Valid service-fee credits in USD, reducing revenue and invoices.',
      'Products used':'Synthetic adopted product count from zero to four, not login telemetry.',
      'Days inactive':'Synthetic days since account engagement at the month end. Distinct from transaction activity.',
      'Tickets':'Synthetic support ticket count in the account-month.',
      'Invoice gross':'Actual mock invoice charge before refunds and credits in USD.',
      'Payment state':'Paid or Failed on the mock invoice collection attempt.',
      'Cash received':'Mock invoice cash collection in USD; zero on a failed collection.',
      'Partner earned':'Mock total residual plus activation commission expense in USD.',
      'New activation':'One for the first active account-month; otherwise zero.',
      'Activation commission rate':'Fictional USD bounty per new account activation.',
      'Key':'Synthetic transaction or allocation key. Union across all source files detects source-only orphans.',
      'Gross payment':'Canonical customer payment principal in USD.',
      'Expected fee':'Expected processor fee withheld from settlement in USD.',
      'Expected service revenue':'Monthly service amount in USD; separate from customer payment principal.',
      'Gross reported':'Gross payment principal independently reported by the mock processor in USD.',
      'Fee reported':'Processing fee reported by the mock processor in USD.',
      'Service billed':'Independent mock invoice service charge in USD.',
      'Net settled':'Independent mock bank cash deposit in USD, after withheld processing fees.',
      'Service revenue posted':'Independent internal ledger service revenue in USD for the period.',
      'Paid':'Independent partner payment-file amount in USD.',
      'Adjustment ID':'Unique mock correction record identifier.',
      'Target':'Billing, Ledger or Bank comparison affected by the correction.',
      'Amount':'Signed USD correction added only to its target when approved.',
      'Approval':'Approved or Proposed. Proposed entries never affect closure.',
      'Action':'Investigation or correction step recorded in the mock workflow.',
      'Owner':'Fictional responsible role for follow-up and approval.',
      'Date':'Recorded correction/review date in ISO YYYY-MM-DD.',
      'Evidence':'Mock approval or source-document reference. Pending means no approved evidence.'
    }
    for name,(heads,_) in datasets.items():
        for h in heads:
            unit='decimal rate' if h in ['Volume rate','Partner share'] else 'calendar month (YYYY-MM)' if h=='Month' else 'count' if h in ['Transactions','Products used','Days inactive','Tickets','New activation'] else 'USD' if h=='Volume' else 'USD' if any(k in h.lower() for k in ['revenue','fee','gross','cost','billed','settled','paid','amount','earned','refund','credit']) else 'identifier/category or count'
            dictionary.append([name,h,unit,definitions.get(h,'Fictional input. See project methodology.')])
    dictionary += [['partner_payments','Month','calendar month (YYYY-MM)',definitions['Month']],['partner_payments','Partner','identifier',definitions['Partner']],['partner_payments','Paid','USD',definitions['Paid']],['partner_payments','Reported revenue','USD','Independent fictional partner revenue report. Compare to account-level service revenue for the same month and partner.']]
    writecsv(OUT/'assets/documentation/data-dictionary.csv',['Dataset','Field','Unit / type','Definition'],dictionary)
    spec={'projects':projects,'months':MONTHS,'records':computed,'invoices':[dict(zip(bh[:16],r[:16])) for r in billing], 'partners':[dict(month=r[0],partner=r[1],paid=r[6],reported=r[7]) for r in partnerRows],'reconciliation':{'sources':{s['name']:dict(headers=s['headers'],rows=s['rows']) for s in sources}},'label':LABEL}
    (OUT/'data/demos.json').write_text(json.dumps({k:v for k,v in spec.items() if k!='projects'},separators=(',',':')))
    (ROOT/'projects/model-specs.json').write_text(json.dumps(projects,indent=2))
    (ROOT/'projects/catalog.json').write_text(json.dumps([{k:v for k,v in p.items() if k!='sheets'} for p in projects],indent=2))
    print(f'Generated {len(projects)} specifications; {len(raw)} account-month records; {len(keys)} reconciliation keys.')
if __name__=='__main__':main()

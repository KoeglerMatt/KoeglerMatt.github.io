import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
import { analyze, sum } from '../analytics-core.js';
const root=new URL('../',import.meta.url),out=new URL('../../outputs/portfolio-20261126/',import.meta.url);
const data=JSON.parse(await fs.readFile(new URL('docs/data/demos.json',root)));
const specs=JSON.parse(await fs.readFile(new URL('projects/catalog.json',root)));
const near=(actual,expected,label,tol=.001)=>assert.ok(Number.isFinite(actual)&&Math.abs(actual-expected)<tol,`${label}: ${actual} vs ${expected}`);
const checks=[];
for(const p of specs){
 const wb=JSON.parse(await fs.readFile(new URL(p.slug+'-values.json',out)));
 const result=analyze(data,p.slug),latest=data.records.filter(r=>r.month===data.months.at(-1));
 if(wb.Monthly){
   wb.Monthly.forEach((r,i)=>{near(r[17],data.records[i].revenue,`${p.slug} revenue ${i}`);near(r[25],data.records[i].payout,`${p.slug} compensation ${i}`);near(r[19],data.records[i].contribution,`${p.slug} contribution ${i}`);});
 }
 if(p.slug==='customer-merchant-performance'){
   near(wb.Dashboard.at(-1)[4],sum(latest,'revenue'),'Performance revenue total');
   result.rows.forEach((r,i)=>near(wb.Accounts[i][3],r.revenue,'Account revenue'));
   assert.equal(analyze(data,p.slug,{month:data.months[0]}).metrics.find(x=>x.label==='Revenue YoY').value,null);
   assert.equal(analyze(data,p.slug,{segment:'Retail'}).rows.length,4);
 }
 if(p.slug==='subscription-revenue-assurance'){
   const columns=['expected','billed','refunds','credits','under','over','cash','receivable','net'];
   columns.forEach((k,i)=>near(wb.Dashboard.at(-1)[i+1],sum(result.rows,k),'Billing '+k));
   near(sum(result.rows,'net'),sum(latest,'revenue'),'Billing expected net vs service revenue');
   const base=result.metrics.at(-1).value,changed=analyze(data,p.slug,{growth:.03}).metrics.at(-1).value;assert.ok(changed>base);
 }
 if(p.slug==='partner-reseller-performance'){
   const period=wb['Partner detail'].slice(-4);
   result.rows.forEach((r,i)=>{near(period[i][5],r.earned,'Partner total compensation');near(period[i][8],r.gap,'Partner payout gap');near(period[i][9],r.reportGap,'Partner report gap');});
   assert.equal(result.metrics.find(x=>x.label==='Earned less paid').value,45);
 }
 if(p.slug==='financial-reconciliation'){
   result.rows.forEach((r,i)=>{near(wb.Reconciliation[i][14],r.abs,'Reconciliation residual '+r.key);assert.equal(wb.Reconciliation[i][18],r.status);});
   assert.equal(result.rows.length,61);assert.ok(result.rows.some(r=>r.key==='TX-ORPHAN'&&r.status==='Investigate'));
   assert.equal(result.rows.find(r=>r.key==='TX-015').status,'Closed');
   assert.equal(result.rows.find(r=>r.key==='TX-021').status,'Investigate');
   assert.equal(result.rows.find(r=>r.key==='TX-008').processorCount,2);
   assert.equal(result.rows.find(r=>r.key==='TX-026').fee,1);
   assert.ok(analyze(data,p.slug,{adjusted:'Original'}).rows.filter(r=>r.status==='Investigate').length>result.rows.filter(r=>r.status==='Investigate').length);
 }
 if(p.slug==='customer-health-lifecycle'){
   result.rows.forEach((r,i)=>{near(wb.Health[i][9],r.score,'Health score');near(wb.Health[i][11],r.clv,'Contribution horizon value');});
   const v=analyze(data,p.slug,{threshold:80,horizon:6});assert.ok(v.metrics[1].value>=result.metrics[1].value);near(v.metrics.at(-1).value,result.metrics.at(-1).value/2,'Horizon sensitivity');
 }
 checks.push({project:p.slug,rows:result.rows.length,independentComparison:'passed',boundariesAndControls:'passed'});
}
await fs.writeFile(new URL('validation-results.json',out),JSON.stringify(checks,null,2));console.log(JSON.stringify(checks,null,2));

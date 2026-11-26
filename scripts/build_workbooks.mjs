// Assisted spreadsheet publishing scaffold. Requires the Codex artifact-tool runtime.
import fs from 'node:fs/promises';
import path from 'node:path';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';
const root=process.argv[2];
if(!root) throw new Error('Usage: build_workbooks.mjs /absolute/repository/path');
const outputDir=path.join(root,'..','outputs','portfolio-20261126');
await fs.mkdir(outputDir,{recursive:true});
const specs=JSON.parse(await fs.readFile(path.join(root,'projects/model-specs.json'),'utf8'));
const col=n=>{let s='';while(n){n--;s=String.fromCharCode(65+n%26)+s;n=Math.floor(n/26);}return s;};
const report=[];
for(const p of specs){
  const wb=Workbook.create();
  for(const s of p.sheets)wb.worksheets.add(s.name);
  for(const [idx,s] of p.sheets.entries()){
    const sh=wb.worksheets.getItem(s.name),n=s.headers.length,last=s.rows.length+5,end=col(n);
    sh.showGridLines=false;sh.freezePanes.freezeRows(5);sh.freezePanes.freezeColumns(1);
    sh.getRange(`A1:${end}${last}`).format.font={name:'Arial',size:11,color:'#172C33'};
    sh.getRange(`A1:${end}${last}`).format.rowHeight=23;
    sh.getRange(`A1:${end}${last}`).format.columnWidth=20;
    sh.getRange(`A2:F2`).merge();sh.getRange('A2').values=[[s.name==='Dashboard'?p.title:s.name]];
    sh.getRange('A2').format.font={name:'Arial',size:17,bold:true,color:'#172C33'};
    sh.getRange('A2').format.rowHeight=30;
    sh.getRange(`A3:F3`).merge();sh.getRange('A3').values=[[s.note]];
    sh.getRange('A3').format={font:{size:10,color:'#5F706F'},wrapText:true,rowHeight:42};
    sh.getRange(`A5:${end}5`).values=[s.headers];
    sh.getRange(`A5:${end}5`).format={fill:'#172C33',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},wrapText:true,rowHeight:36,verticalAlignment:'center'};
    sh.getRange(`A6:${end}${last}`).values=s.rows.map(r=>r.map(v=>typeof v==='string'&&v.startsWith('=')?null:v));
    for(let c=0;c<n;c++){
      const vals=s.rows.map(r=>r[c]);
      if(vals.some(v=>typeof v==='string'&&v.startsWith('='))){
        // Preserve nonformula cells such as n.a. in the first comparative period.
        let start=0;
        while(start<vals.length){if(!(typeof vals[start]==='string'&&vals[start].startsWith('='))){start++;continue;}
          let endRow=start;while(endRow+1<vals.length&&typeof vals[endRow+1]==='string'&&vals[endRow+1].startsWith('='))endRow++;
          sh.getRange(`${col(c+1)}${start+6}:${col(c+1)}${endRow+6}`).formulas=vals.slice(start,endRow+1).map(x=>[x]);
          if(idx>0)sh.getRange(`${col(c+1)}${start+6}:${col(c+1)}${endRow+6}`).format.font.color=vals[start].includes('!')?'#167141':'#172C33';
          start=endRow+1;
        }
      }else if(idx>0&&vals.some(v=>typeof v==='number'))sh.getRange(`${col(c+1)}6:${col(c+1)}${last}`).format.font.color='#1D4ED8';
    }
    for(const [c,fmt] of Object.entries(s.formats))sh.getRange(`${c}6:${c}${last}`).setNumberFormat(fmt);
    sh.tables.add(`A5:${end}${last}`,true,`PortfolioTable${idx}`).showFilterButton=true;
    for(let c=0;c<n;c++){
      if(/Action|reason|Evidence|Basis/.test(s.headers[c]))sh.getRange(`${col(c+1)}5:${col(c+1)}${last}`).format.columnWidth=42;
    }
    if(n===2){sh.getRange(`A5:A${last}`).format.columnWidth=45;sh.getRange(`B5:B${last}`).format.columnWidth=24;}
    if(s.name==='Dashboard'){
      sh.tabColor='#172C33';
      if(p.slug==='customer-merchant-performance'||p.slug==='subscription-revenue-assurance'){
        const c=sh.charts.add('line',[sh.getRange('A5:A29'),sh.getRange(p.slug==='customer-merchant-performance'?'E5:E29':'J5:J29')]);
        c.title='Illustrative monthly service revenue';c.titleTextStyle.fontSize=13;c.titleTextStyle.typeface='Arial';c.hasLegend=false;
        c.xAxis={axisType:'textAxis',textStyle:{fontSize:10,typeface:'Arial'}};c.yAxis={numberFormatCode:'$#,##0',numberFormatSourceLinked:false};c.setPosition('A33','I48');
      }
    }
    if(s.name==='Settings')sh.tabColor='#9BAA9B';
  }
  if(p.slug==='subscription-revenue-assurance'){
    const sh=wb.worksheets.getItem('Forecast');sh.getRange('A3:C3').unmerge();sh.getRange('A3').values=[['Monthly growth']];sh.getRange('B3').values=[[.015]];sh.getRange('B3').setNumberFormat('0.0%');sh.getRange('B3').format.font.color='#1D4ED8';sh.getRange('C3').values=[['Editable assumption']];
  }
  if(p.slug==='partner-reseller-performance'){
    const sh=wb.worksheets.getItem('Dashboard');sh.getRange('A13:B14').values=[['Forecast monthly growth',.015],['Next-month revenue forecast',null]];sh.getRange('B14').formulas=[['=SUM(\'Monthly\'!R258:R293)/3*(1+B13)']];sh.getRange('B13').setNumberFormat('0.0%');sh.getRange('B14').setNumberFormat('$#,##0.00');sh.getRange('A13:A14').format.columnWidth=30;
  }
  if(p.slug==='customer-merchant-performance'){
    const sh=wb.worksheets.getItem('Accounts');sh.getRange('A21:B21').values=[['Prior-period active',null]];sh.getRange('B21').formulas=[['=COUNTIFS(E6:E17,">0")']];sh.getRange('A22:B22').values=[['Retained accounts',null]];sh.getRange('B22').formulas=[['=COUNTIFS(E6:E17,">0",D6:D17,">0")']];sh.getRange('A23:B23').values=[['Account retention',null]];sh.getRange('B23').formulas=[['=IF(B21=0,"n.a.",B22/B21)']];sh.getRange('B23').setNumberFormat('0.0%');
  }
  if(p.slug==='financial-reconciliation'){const sh=wb.worksheets.getItem('Dashboard');sh.getRange('B6:B9').setNumberFormat('#,##0');}
  if(p.slug==='customer-health-lifecycle'){const sh=wb.worksheets.getItem('Dashboard');sh.getRange('B6:B8').setNumberFormat('#,##0');sh.getRange('B9').setNumberFormat('0.0');sh.getRange('B10').setNumberFormat('$#,##0.00');}
  wb.recalculate();
  const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:20},maxChars:3000});
  await fs.writeFile(path.join(outputDir,p.slug+'-errors.txt'),errors.ndjson);
  if(/#REF!|#DIV\/0!|#VALUE!|#NAME\?|#NUM!/.test(errors.ndjson))throw new Error(p.slug+' formula error: '+errors.ndjson);
  const inspect=await wb.inspect({kind:'table',range:'Dashboard!A5:J12',include:'values,formulas',tableMaxRows:8,tableMaxCols:10,maxChars:4000});
  await fs.writeFile(path.join(outputDir,p.slug+'-inspection.txt'),inspect.ndjson);
  const snapshots={};
  for(const s of p.sheets){
    const sh=wb.worksheets.getItem(s.name);snapshots[s.name]=sh.getRange(`A6:${col(s.headers.length)}${s.rows.length+5}`).values;
    const range=`A1:F${Math.min(s.rows.length+5,13)}`;
    const png=await wb.render({sheetName:s.name,range,scale:1.2,format:'png'});
    await fs.writeFile(path.join(outputDir,p.slug+'-'+s.name.replaceAll(' ','-')+'.png'),new Uint8Array(await png.arrayBuffer()));
  }
  if(p.slug==='customer-merchant-performance'||p.slug==='subscription-revenue-assurance'){
    const png=await wb.render({sheetName:'Dashboard',range:'A32:J49',scale:1,format:'png'});
    await fs.writeFile(path.join(outputDir,p.slug+'-chart.png'),new Uint8Array(await png.arrayBuffer()));
  }
  // Recalculation smoke check: change a shared source, confirm downstream change, restore.
  const input=wb.worksheets.getItem(p.slug==='financial-reconciliation'?'Activity':'Monthly'===p.sheets.at(-1).name?'Monthly':'Invoices');
  const cell=input.getRange(p.slug==='financial-reconciliation'?'C6':p.slug==='subscription-revenue-assurance'?'D6':'G6');
  const before=cell.values[0][0];const target=wb.worksheets.getItem(p.slug==='financial-reconciliation'?'Reconciliation':p.slug==='subscription-revenue-assurance'?'Invoices':'Monthly').getRange(p.slug==='financial-reconciliation'?'H6':p.slug==='subscription-revenue-assurance'?'Q6':'R6');
  const original=target.values[0][0];cell.values=[[before+10]];wb.recalculate();const changed=target.values[0][0];cell.values=[[before]];wb.recalculate();
  if(changed===original)throw new Error(p.slug+' did not recalculate after source edit');
  const file=await SpreadsheetFile.exportXlsx(wb);const targetPath=path.join(outputDir,p.slug+'.xlsx');await file.save(targetPath);
  await fs.copyFile(targetPath,path.join(root,'docs/assets/models',p.slug+'.xlsx'));
  await fs.writeFile(path.join(outputDir,p.slug+'-values.json'),JSON.stringify(snapshots));
  report.push({project:p.slug,worksheets:p.sheets.length,recalculation:true,formulaScan:errors.ndjson});
  console.log('Built '+p.slug);
}
await fs.writeFile(path.join(outputDir,'workbook-validation.json'),JSON.stringify(report,null,2));

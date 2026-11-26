import fs from 'node:fs/promises';
import { analyze } from '../analytics-core.js';
const root=new URL('../',import.meta.url),data=JSON.parse(await fs.readFile(new URL('docs/data/demos.json',root)));
const catalog=JSON.parse(await fs.readFile(new URL('projects/catalog.json',root)));
for(const p of catalog){
 const result=analyze(data,p.slug);p.findings=result.insights;
 const metrics=result.metrics.map(m=>`${m.label}: ${m.value===null?'n.a.':m.type==='percent'?(m.value*100).toFixed(1)+'%':m.type==='money'?'$'+m.value.toFixed(2):m.value.toFixed(1)}`).join('\n\n');
 const block='\n## Initial findings\n\nOctober 2026 synthetic reporting period. Re-evaluate these findings after changing inputs.\n\n'+metrics+'\n\n'+result.insights.join('\n\n')+'\n';
 for(const file of [`projects/${p.slug}/README.md`,`docs/assets/documentation/${p.slug}.md`]){
  const url=new URL(file,root);let content=await fs.readFile(url,'utf8');content=content.split('\n## Initial findings')[0];await fs.writeFile(url,content+block);
 }
}
await fs.writeFile(new URL('projects/catalog.json',root),JSON.stringify(catalog,null,2)+'\n');
console.log('Documented initial findings for five demonstrations.');

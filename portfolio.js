'use strict';
const competency=document.querySelector('#competency'),type=document.querySelector('#project-type');
function filterProjects(){let count=0;document.querySelectorAll('.project-item').forEach(card=>{const visible=(competency.value==='all'||card.dataset.competencies.split(',').includes(competency.value))&&(type.value==='all'||type.value===card.dataset.type);card.hidden=!visible;if(visible)count++;});document.querySelector('#project-count').textContent=`${count} project${count===1?'':'s'} shown`;}
competency.addEventListener('change',filterProjects);type.addEventListener('change',filterProjects);

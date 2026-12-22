// Lay out one planned provision. The words come from the planner and are
// not changed here: callers add links, citations and ground labels.
import {html} from './outputs.mjs';

const open='<div class="provision">', close='</div></div>';

// `i` is the rule's position in doc.relations as published, so that the
// addresses agree with readingIndex. `link` may return nothing to keep a
// phrase as a plain span.
export function layout(planner,p,i,{head,link,cite}) {
  const rule='r'+i;
  let out=html(planner,p,rule)
    // A period after a list belongs to its last item, not on its own line.
    .replace(/((?:<\/li><\/ol>)+)\./g,'.$1')
    .replace(/<span data-node="([^"]+)">([^<]*)<\/span>/g,(span,id,text)=>
      (id===rule+'.head'?head(id,text):link(id,text))??span);
  // The planner marks a ground with its label. The page has its own citations.
  const sections=out.slice(open.length,-close.length).split(/(?:^|<\/div>)<div(?: data-label="[^"]*")?>/).slice(1);
  const guard=p.guard?1:0, many=p.grounds.length>1;
  return '<div class="provision">'+sections.map((text,k)=>{
    if(guard&&k===0)return '<div class="bound" data-coverage>'+text+'</div>';
    const g=many?k-guard-1:k===guard&&p.grounds.length?0:-1;
    if(g<0)return '<div>'+text+'</div>';
    return '<div'+(many?' class="planned-ground"':'')+' data-ground="'+g+'">'+text+cite(g)+'</div>';
  }).join('')+'</div>';
}

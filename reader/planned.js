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
  // The planner says which ground a paragraph states. Counting paragraphs
  // would not do: some rules have an opening line and some have none.
  const sections=out.slice(open.length,-close.length).split(/(?:^|<\/div>)(?=<div(?: data-[a-z]+="[^"]*")*>)/).filter(Boolean).map(s=>{
    const [tag,ground]=s.match(/^<div[^>]*?(?: data-ground="(-?\d+)")?>/);
    return {text:s.slice(tag.length),ground};
  });
  const guard=p.guard?1:0, many=p.grounds.length>1;
  return '<div class="provision">'+sections.map(({text,ground},k)=>{
    if(guard&&k===0)return '<div class="bound" data-coverage>'+text+'</div>';
    // A ground without a condition is stated by the conclusion alone.
    const g=ground!==undefined?Number(ground):!many&&k===guard&&p.grounds.length?0:-1;
    if(g<0)return '<div>'+text+'</div>';
    return '<div'+(many?' class="planned-ground"':'')+' data-ground="'+g+'">'+text+cite(g)+'</div>';
  }).join('')+'</div>';
}

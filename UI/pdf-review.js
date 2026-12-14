'use strict';
(function(root){
 function check(b,m){if(!b)throw new TypeError(m)}
 const field=(v,max)=>typeof v==='string'&&v.trim().length>0&&v.length<=max&&!/[\x00-\x1f\x7f]/.test(v);
 function key(row,cell){return [row.page,row.line,cell.column].join(':')}
 function decimal(v){
  check(typeof v==='string'&&v.length<=64&&/^-?(?:0|[1-9]\d*)(?:\.\d+)?$/.test(v),'Use decimal com ponto, sem separador de milhar, expoente ou símbolo.');
  const [whole,frac]=v.split('.'),f=(frac||'').replace(/0+$/,'');
  return whole==='-0'&&!f?'0':whole+(f?'.'+f:'');
 }
 function create(document){
  check(document&&typeof document.sha256==='string'&&/^[a-f0-9]{64}$/.test(document.sha256)&&document.tables?.schema==='pregao-table-candidates-v1','documento inválido');
  const entries=new Map(),decisions=new Map();
  for(const row of document.tables.rows){
   for(const cell of row.cells){
    const id=key(row,cell);
    check(!entries.has(id),'posição duplicada');
    entries.set(id,{id,page:row.page,line:row.line,column:cell.column,label:row.label,raw_line:row.raw_line,raw:cell.raw,kind:cell.kind,pt:cell.pt,en:cell.en,ambiguous:cell.ambiguous});
   }
  }
  function set(id,input){
   const e=entries.get(id);check(e,'célula inexistente');
   const mode=input.mode;
   check(['pt','en','manual','missing','reject'].includes(mode),'Escolha uma decisão explícita.');
   let value=null,context=null;
   const note=(input.note||'').trim();
   check(typeof input.note==='string'&&input.note.length<=500&&!/[\x00-\x1f\x7f]/.test(input.note),'Observação inválida.');
   if(['manual','reject','missing'].includes(mode))check(field(note,500),'Informe a justificativa.');
   if(mode==='missing')check(e.kind==='missing','Somente marcador de ausência pode ser mantido como ausente; rejeite outra célula se necessário.');
   if(['pt','en','manual'].includes(mode)){
    check(e.kind!=='missing','Marcador de ausência não pode virar valor numérico.');
    value=mode==='manual'?decimal(input.value):e[mode];
    check(value!==null,'Alternativa incompatível com o texto.');
    check(field(input.account,120)&&field(input.period,120)&&field(input.unit,80),'Preencha conta/rótulo, período e unidade.');
    check(typeof input.currency==='string'&&/^(?:[A-Z]{3}|NA)$/.test(input.currency),'Informe código de moeda ou NA.');
    check(['1','1000','1000000','1000000000','NA'].includes(input.scale),'Selecione a escala explicitamente.');
    if(e.kind==='percent')check(input.currency==='NA'&&input.scale==='NA','Percentual não usa moeda nem escala monetária.');
    context={account:input.account.trim(),period:input.period.trim(),unit:input.unit.trim(),currency:input.currency,scale:input.scale};
   }
   const decision={mode,value,context,note,status:'revisado_pelo_usuario',requires_review:true};
   decisions.set(id,decision);return decision;
  }
  function snapshot(){
   const cells=[...entries.values()].map(e=>({...e,decision:decisions.get(e.id)||null}));
   return {schema:'pregao-pdf-review-v1',document_sha256:document.sha256,source_type:'pdf_local_nao_verificado',truncated:document.tables.truncated===true,total_cells:cells.length,reviewed_cells:decisions.size,pending_cells:cells.length-decisions.size,cells,requires_review:true,approved:false,real_money:false};
  }
  return {entries:()=>[...entries.values()].map(e=>({...e})),get:id=>decisions.has(id)?JSON.parse(JSON.stringify(decisions.get(id))):null,set:(id,input)=>JSON.parse(JSON.stringify(set(id,input))),reset:id=>decisions.delete(id),snapshot};
 }
 const api={create,key,decimal};
 if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.PregaoPdfReview=api;
})(typeof globalThis!=='undefined'?globalThis:this);

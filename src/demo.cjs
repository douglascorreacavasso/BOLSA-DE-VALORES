'use strict';
// Dados exclusivamente fictícios, com timestamps fixos e origem declarada.
function fixture(){
 const bars=[];
 for(let d=1;d<=60;d++){
  const p=100+Math.sin(d/4)*8+d*.12,close=p+Math.cos(d/3);
  const iso=h=>new Date(Date.UTC(2026,0,d,h)).toISOString();
  bars.push({instrument:'FICT3',source:'pregao-demo-v1',license:'synthetic',open_at:iso(10),close_at:iso(17),known_at:iso(17),collected_at:iso(17),open:p,high:Math.max(p,close)+1,low:Math.min(p,close)-1,close,volume:1000+d*10,synthetic:true});
 }
 return bars;
}
function config(raw){
 if(!raw||typeof raw!=='object'||Array.isArray(raw)||Object.keys(raw).some(k=>!['period','initial_cash','walk_forward'].includes(k)))throw new TypeError('configuração inválida');
 const {period,initial_cash}=raw;
 if(raw.walk_forward!==undefined&&typeof raw.walk_forward!=='boolean')throw new TypeError('walk_forward inválido');
 if(!Number.isInteger(period)||period<2||period>40||typeof initial_cash!=='number'||!Number.isFinite(initial_cash)||initial_cash<100||initial_cash>10000000)throw new TypeError('período 2–40; patrimônio fictício 100–10000000');
 return {instrument:'FICT3',source:'pregao-demo-v1',as_of:'2026-04-01T00:00:00.000Z',period,initial_cash};
}
async function runDemo(peer,raw){
 const cfg=config(raw),bars=fixture();
 for(const b of bars)await peer('atalaia','/v1/bars/put',b);
 const proof=await peer('plenario','/v1/study',cfg);
 if(proof.approved!==false||proof.real_money!==false||proof.proof?.verdict?.approved!==false)throw Error('resultado incompatível com modo de estudo');
 const validation=raw.walk_forward===true?await peer('plenario','/v1/validate',{instrument:cfg.instrument,source:cfg.source,as_of:cfg.as_of,initial_cash:cfg.initial_cash}):null;
 if(validation&&validation.approved!==false)throw Error('validação incompatível');
 return {study:proof,validation,series:bars.map(b=>({date:b.close_at,close:b.close})),synthetic:true};
}
module.exports={fixture,config,runDemo};

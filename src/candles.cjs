'use strict';
// Agregação própria: semanas UTC segunda-feira, sem calendário oficial de pregões.
function weekly(bars){
 if(!Array.isArray(bars)||bars.length===0||bars.length>2000)throw new TypeError('barras inválidas');
 const groups=new Map();let last='';
 for(const b of bars){
  if(!b.synthetic||typeof b.open_at!=='string'||typeof b.close_at!=='string'||b.open_at<=last||b.close_at<=b.open_at||![b.open,b.high,b.low,b.close].every(x=>typeof x==='number'&&Number.isFinite(x)&&x>0)||b.high<Math.max(b.open,b.close)||b.low>Math.min(b.open,b.close)||typeof b.volume!=='number'||!Number.isFinite(b.volume)||b.volume<0)throw new TypeError('barra inválida ou sobreposta');
  last=b.close_at;
  const dt=new Date(b.open_at);if(!Number.isFinite(dt.getTime()))throw new TypeError('data inválida');
  dt.setUTCHours(0,0,0,0);dt.setUTCDate(dt.getUTCDate()-(dt.getUTCDay()+6)%7);
  const week=dt.toISOString().slice(0,10),g=groups.get(week);
  if(!g)groups.set(week,{week,open:b.open,high:b.high,low:b.low,close:b.close,volume:b.volume,bars:1});
  else{g.high=Math.max(g.high,b.high);g.low=Math.min(g.low,b.low);g.close=b.close;g.volume+=b.volume;g.bars++;if(!Number.isFinite(g.volume))throw new TypeError('volume fora da faixa')}
 }
 return [...groups.values()];
}
module.exports={weekly};

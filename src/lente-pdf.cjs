'use strict';
// Leitura local explícita de PDF digital. O texto é evidência não revisada.
const fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {createHash}=require('node:crypto'),{execFileSync}=require('node:child_process');
const MAX_BYTES=10*1024*1024,MAX_PAGES=30,MAX_TEXT=1024*1024;
function extract(file){
 const stat=fs.statSync(file);if(!stat.isFile()||stat.size<5||stat.size>MAX_BYTES)throw new TypeError('PDF deve ter até 10 MiB');
 const fd=fs.openSync(file,'r');let bytes;
 try{bytes=Buffer.alloc(MAX_BYTES+1);let n=0;while(n<bytes.length){const got=fs.readSync(fd,bytes,n,bytes.length-n,null);if(!got)break;n+=got}bytes=bytes.subarray(0,n)}finally{fs.closeSync(fd)}
 if(bytes.length>MAX_BYTES||bytes.subarray(0,5).toString('ascii')!=='%PDF-')throw new TypeError('PDF inválido ou acima do limite');
 const sha256=createHash('sha256').update(bytes).digest('hex');
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'pregao-lente-'));
 try{
  const input=path.join(dir,'document.pdf');fs.writeFileSync(input,bytes,{mode:0o600});
  function run(exe,args){try{return execFileSync(exe,args,{encoding:'utf8',timeout:15000,maxBuffer:MAX_TEXT,windowsHide:true,stdio:['ignore','pipe','pipe'],env:{...process.env,LC_ALL:'C',LANG:'C'}})}catch(e){if(e.code==='ENOENT')throw Error('Poppler ausente: instale pdfinfo e pdftotext no PATH');throw Error('Não foi possível ler PDF: '+exe+' (arquivo, limite ou tempo de execução)')}}
  const info=run('pdfinfo',[input]);
  const counts=[...info.matchAll(/^Pages:\s*(\d+)\s*$/gm)],encrypted=[...info.matchAll(/^Encrypted:\s*(yes|no)\b/gm)];
  if(counts.length!==1||encrypted.length!==1||encrypted[0][1]!=='no')throw Error('PDF criptografado ou metadados ambíguos');
  const count=Number(counts[0][1]);if(!Number.isInteger(count)||count<1||count>MAX_PAGES)throw Error('PDF deve ter entre 1 e 30 páginas');
  const parts=run('pdftotext',['-layout','-enc','UTF-8','-eol','unix',input,'-']).split('\f');
  if(parts.length===count+1&&parts.at(-1).trim()==='')parts.pop();
  if(parts.length!==count)throw Error('Separação de páginas inconsistente');
  const pages=parts.map((text,i)=>({page:i+1,text:text.trim(),status:text.trim()?'texto_extraido':'sem_texto_extraivel',requires_review:true}));
  return {schema:'pregao-lente-pdf-v1',document_id:'sha256:'+sha256,sha256,page_count:count,pages,source_type:'pdf_local_nao_verificado',requires_review:true,approved:false,real_money:false,ocr_performed:false};
 }finally{fs.rmSync(dir,{recursive:true,force:true})}
}
module.exports={extract};
if(require.main===module){try{if(process.argv.length!==3)throw Error('Uso: node src/lente-pdf.cjs <arquivo.pdf>');console.log(JSON.stringify(extract(process.argv[2]),null,2))}catch(e){console.error(e.message);process.exitCode=1}}

// Fixed comparison metric for isolated strings, never an estimate of billed usage.
const fs=require("node:fs"), crypto=require('node:crypto')
const raw=fs.readFileSync(process.argv[2])
if(crypto.createHash('sha256').update(raw).digest('hex')!=='58dad83d85e9cd57be209172449ebfbc395df2b455c11fe8b7e5b661e6f462ad') throw Error('Unexpected vocabulary')
const tok=JSON.parse(raw)
const ranks=new Map(tok.bpe_ranks.split(' ').slice(2).map((s,i)=>[Buffer.from(s,'base64').toString('latin1'),i+5]))
const pattern=new RegExp(tok.pat_str,'gu'), memo=new Map()
function size(piece) {
 let word=Buffer.from(piece).toString('latin1')
 if(ranks.has(word)) return 1
 if(memo.has(word)) return memo.get(word)
 let parts=word.split('')
 while(parts.length>1) {
   let idx=-1,min=Infinity
   for(let i=0;i+1<parts.length;i++){
     const rank=ranks.get(parts[i]+parts[i+1])
     if(rank<min){idx=i; min=rank}
   }
   if(idx===-1)break
   parts.splice(idx,2,parts[idx]+parts[idx+1])
 }
 memo.set(word,parts.length)
 return parts.length
}
function count(s) {
 const bits=s.normalize('NFKC').split(/(<EOT>|<META>|<META_START>|<META_END>|<SOS>)/)
 return bits.reduce((n,t,i)=>n+(i%2?1:(t.match(pattern)||[]).reduce((a,v)=>a+size(v),0)),0)
}
process.stdout.write(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(count)))

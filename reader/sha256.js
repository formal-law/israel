// The one part of node:crypto that the planner's contract uses, for the
// browser. index.html maps the specifier here; Node uses its own.
const primes=n=>{const out=[];for(let x=2;out.length<n;x++)if(out.every(p=>x%p))out.push(x);return out};
const fraction=x=>(x-Math.floor(x))*2**32>>>0;
const K=primes(64).map(p=>fraction(Math.cbrt(p))), H=primes(8).map(p=>fraction(Math.sqrt(p)));
const turn=(x,n)=>x>>>n|x<<32-n;

function sha256(text){
  const bytes=new TextEncoder().encode(text);
  const data=new DataView(new ArrayBuffer(Math.ceil((bytes.length+9)/64)*64));
  bytes.forEach((b,i)=>data.setUint8(i,b));
  data.setUint8(bytes.length,128);
  data.setBigUint64(data.byteLength-8,BigInt(bytes.length)*8n);
  const h=H.slice(), w=new Uint32Array(64);
  for(let at=0;at<data.byteLength;at+=64){
    for(let i=0;i<64;i++)w[i]=i<16?data.getUint32(at+4*i):
      w[i-16]+(turn(w[i-15],7)^turn(w[i-15],18)^w[i-15]>>>3)+w[i-7]+(turn(w[i-2],17)^turn(w[i-2],19)^w[i-2]>>>10);
    let [a,b,c,d,e,f,g,j]=h;
    for(let i=0;i<64;i++){
      const x=j+(turn(e,6)^turn(e,11)^turn(e,25))+(e&f^~e&g)+K[i]+w[i]>>>0;
      const y=(turn(a,2)^turn(a,13)^turn(a,22))+(a&b^a&c^b&c)>>>0;
      [a,b,c,d,e,f,g,j]=[x+y>>>0,a,b,c,d+x>>>0,e,f,g];
    }
    [a,b,c,d,e,f,g,j].forEach((x,i)=>h[i]=h[i]+x>>>0);
  }
  return h.map(x=>x.toString(16).padStart(8,'0')).join('');
}

export function createHash(algorithm){
  if(algorithm!=='sha256')throw Error('Unsupported digest '+algorithm);
  let text='';
  const hash={update:s=>{text+=s;return hash},digest:()=>sha256(text)};
  return hash;
}

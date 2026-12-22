import re, struct, base64, sys
S=sys.argv[1]
def load(p):
    t=open(p).read()
    v=[float(x) for x in re.findall(r'vertex\s+(\S+)\s+(\S+)\s+(\S+)',t) for x in x]
    return base64.b64encode(struct.pack('<%df'%len(v),*v)).decode(), len(v)//9
bot,nb=load(sys.argv[2])
top,nt=load(sys.argv[3])
html=r'''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>Casing SMD v15 - live 3D</title>
<style>
html,body{margin:0;height:100%;background:#16181d;color:#e8e8e8;font:14px system-ui,sans-serif;overflow:hidden}
canvas{width:100%;height:100%;display:block;touch-action:none}
#ui{position:fixed;left:10px;top:10px;background:#000a;padding:10px 12px;border-radius:12px;line-height:1.8;max-width:calc(100vw - 40px)}
#sw{display:flex;align-items:center;gap:10px;margin:6px 0;cursor:pointer;user-select:none}
#sw i{width:52px;height:28px;border-radius:14px;background:#444;position:relative;transition:.25s}
#sw i:after{content:"";position:absolute;left:3px;top:3px;width:22px;height:22px;border-radius:11px;background:#fff;transition:.25s}
#sw.on i{background:#3b82f6}#sw.on i:after{left:27px}
#more{display:none}#tg{background:none;border:0;color:#9ab;padding:2px 0}
@media(pointer:coarse){button{padding:10px 14px;font-size:15px}input[type=range]{width:34vw;height:28px}#ui{font-size:15px}}
#ui label{display:block;white-space:nowrap}
input[type=range]{width:160px;vertical-align:middle}
#hint{position:fixed;right:12px;bottom:10px;opacity:.6;font-size:12px}
button.on{background:#3b82f6}
button{background:#2b3140;color:#eee;border:0;border-radius:6px;padding:4px 10px;margin:2px 4px 0 0}
</style></head><body>
<canvas id="c"></canvas>
<div id="ui"><b>Casing SMD v15</b>
<div><button id="mP" class="on">PETG hitam + clear</button><button id="mC">Warna cetak</button></div>
<div id="sw"><i></i><span id="swt">Rakit</span></div>
<div id="more"><label>Jarak explode <input type="range" id="open" min="8" max="40" value="24" step="1"></label>
<label>Tutup tembus <input type="range" id="alpha" min="10" max="100" value="100"></label>
<label><input type="checkbox" id="sTop" checked> Tutup</label><label><input type="checkbox" id="sBot" checked> Bawah</label><label><input type="checkbox" id="sPcb" checked> PCB + konektor</label>
<div><button id="vTop">Atas</button><button id="vFront">Depan</button><button id="vIso">Miring</button><button id="vBack">Belakang</button></div></div>
<button id="tg">Pengaturan ▾</button> <button id="png">Simpan PNG</button>
</div>
<div id="hint">1 jari/seret = putar, 2 jari/scroll = zoom, geser 2 jari/klik kanan = geser</div>
<script>
const B64={bot:"__BOT__",top:"__TOP__"};
function dec(b){const s=atob(b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return new Float32Array(u.buffer)}
// kotak untuk PCB dan konektor (z-atas = z-bawah + tinggi)
function box(x0,x1,y0,y1,z0,z1){const v=[x0,y0,z0,x1,y0,z0,x1,y1,z0,x0,y1,z0,x0,y0,z1,x1,y0,z1,x1,y1,z1,x0,y1,z1];
 const f=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],o=[];
 for(const q of f)for(const i of [0,1,2,0,2,3])o.push(v[q[i]*3],v[q[i]*3+1],v[q[i]*3+2]);return new Float32Array(o)}
const gl=document.getElementById('c').getContext('webgl',{antialias:true,preserveDrawingBuffer:true});
const vs='attribute vec3 p;attribute vec3 n;uniform mat4 M;uniform vec3 off;varying vec3 vn;varying vec3 vw;void main(){vec4 w=vec4(p+off,1.);vn=n;vw=w.xyz;gl_Position=M*w;}';
const fs='precision mediump float;varying vec3 vn;varying vec3 vw;uniform vec3 col;uniform float al;uniform vec3 eye;uniform float sp;uniform float fa;uniform float fc;void main(){vec3 n=normalize(vn);if(!gl_FrontFacing)n=-n;vec3 v=normalize(eye-vw);vec3 l1=normalize(vec3(.4,-.5,1.));vec3 l2=normalize(vec3(-.5,-.7,.3));vec3 l3=normalize(vec3(.2,.8,.4));float d=max(dot(n,l1),0.)*.6+max(dot(n,l2),0.)*.25+max(dot(n,l3),0.)*.2;vec3 h1=normalize(l1+v),h3=normalize(l3+v),h2=normalize(l2+v);float s=pow(max(dot(n,h1),0.),70.)+.6*pow(max(dot(n,h3),0.),50.)+.4*pow(max(dot(n,h2),0.),40.);float fr=pow(1.-abs(dot(n,v)),3.);vec3 c=col*(.3+d)+vec3(1.)*s*sp+vec3(.75,.85,1.)*fr*fc;float a=clamp(al+fr*fa+s*sp*.5,0.,1.);gl_FragColor=vec4(c,a);}';
function sh(t,s){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o}
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);gl.useProgram(pr);
function mk(arr,col,grp){ // hitung normal rata per segitiga
 const n=new Float32Array(arr.length);
 for(let i=0;i<arr.length;i+=9){const ax=arr[i+3]-arr[i],ay=arr[i+4]-arr[i+1],az=arr[i+5]-arr[i+2],bx=arr[i+6]-arr[i],by=arr[i+7]-arr[i+1],bz=arr[i+8]-arr[i+2];
  let x=ay*bz-az*by,y=az*bx-ax*bz,z=ax*by-ay*bx;const l=Math.hypot(x,y,z)||1;x/=l;y/=l;z/=l;for(let k=0;k<3;k++){n[i+k*3]=x;n[i+k*3+1]=y;n[i+k*3+2]=z}}
 const pb=gl.createBuffer(),nb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,pb);gl.bufferData(gl.ARRAY_BUFFER,arr,gl.STATIC_DRAW);
 gl.bindBuffer(gl.ARRAY_BUFFER,nb);gl.bufferData(gl.ARRAY_BUFFER,n,gl.STATIC_DRAW);return{pb,nb,c:arr.length/3,col,grp}}
const meshes=[mk(dec(B64.bot),[.29,.44,.65],'bot')];
const topMesh=mk(dec(B64.top),[.45,.62,.85],'top');
const parts=[[0,32.5,-9,9,0,1.6,[.12,.4,.25]],[-12.5,.05,-6,6,1.6,6.1,[.75,.77,.8]],[0,6.4,-6.4,6.4,1.6,6.1,[.75,.77,.8]],
 [18.94,32.41,-6.5,6.5,1.6,8.0,[.75,.77,.8]],[32.41,33.04,-7.3,7.3,1.6,8.0,[.8,.8,.82]],
 [7.55,10.75,.3,1.9,1.6,2.7,[.35,.9,.35]],[8,11.2,-4.4,-2.8,1.6,2.2,[.12,.12,.12]],[14,15.6,.9,4.1,1.6,2.2,[.12,.12,.12]],
 [14,15.6,-4.1,-.9,1.6,2.2,[.12,.12,.12]],[16.4,18,.9,4.1,1.6,2.2,[.12,.12,.12]],[16.4,18,-4.1,-.9,1.6,2.2,[.12,.12,.12]],[7.55,10.75,-2.05,-.45,1.6,2.2,[.12,.12,.12]]];
const pcb=parts.map(p=>mk(box(...p.slice(0,6)),p[6],'pcb'));
let xp=0,tgt=0,mat='p',force=null;const st={yaw:-.9,pitch:.6,dist:80,tx:16,ty:0,tz:3};
const E=id=>document.getElementById(id);
if(innerWidth<innerHeight)st.dist=125;
function mul(a,b){const o=new Float32Array(16);for(let i=0;i<4;i++)for(let j=0;j<4;j++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+j]*b[i*4+k];o[i*4+j]=s}return o}
function draw1(){
 const cv=gl.canvas,w=force?force[0]:cv.clientWidth*devicePixelRatio,h=force?force[1]:cv.clientHeight*devicePixelRatio;if(cv.width!=w||cv.height!=h){cv.width=w;cv.height=h}
 gl.viewport(0,0,w,h);gl.clearColor(.086,.094,.114,1);gl.enable(gl.DEPTH_TEST);
 const cy=Math.cos(st.yaw),sy=Math.sin(st.yaw),cp=Math.cos(st.pitch),sp=Math.sin(st.pitch);
 // kamera mengorbit titik target; sumbu Z ke atas
 const ex=st.tx+st.dist*cp*cy,ey=st.ty+st.dist*cp*sy,ez=st.tz+st.dist*sp;
 let fx=st.tx-ex,fy=st.ty-ey,fz=st.tz-ez,l=Math.hypot(fx,fy,fz);fx/=l;fy/=l;fz/=l;
 let rx=fy*1-fz*0,ry=fz*0-fx*1,rz=0;l=Math.hypot(rx,ry,rz);rx/=l;ry/=l;rz/=l;
 const ux=ry*fz-rz*fy,uy=rz*fx-rx*fz,uz=rx*fy-ry*fx;
 const V=new Float32Array([rx,ux,-fx,0,ry,uy,-fy,0,rz,uz,-fz,0,-(rx*ex+ry*ey+rz*ez),-(ux*ex+uy*ey+uz*ez),(fx*ex+fy*ey+fz*ez),1]);
 const a=w/h,f=1/Math.tan(.4),n=1,fa=500,P=new Float32Array([f/a,0,0,0,0,f,0,0,0,0,(fa+n)/(n-fa),-1,0,0,2*fa*n/(n-fa),0]);
 gl.uniformMatrix4fv(gl.getUniformLocation(pr,'M'),false,mul(P,V));gl.uniform3f(gl.getUniformLocation(pr,'eye'),ex,ey,ez);
 const ap=gl.getAttribLocation(pr,'p'),an=gl.getAttribLocation(pr,'n');
 const U=n=>gl.getUniformLocation(pr,n);
 function one(m,off,al,col,sp,fa,fc){gl.uniform3f(U('col'),...(col||m.col));gl.uniform3f(U('off'),0,0,off);gl.uniform1f(U('al'),al);gl.uniform1f(U('sp'),sp||0);gl.uniform1f(U('fa'),fa||0);gl.uniform1f(U('fc'),fc||0);
  gl.bindBuffer(gl.ARRAY_BUFFER,m.pb);gl.enableVertexAttribArray(ap);gl.vertexAttribPointer(ap,3,gl.FLOAT,false,0,0);
  gl.bindBuffer(gl.ARRAY_BUFFER,m.nb);gl.enableVertexAttribArray(an);gl.vertexAttribPointer(an,3,gl.FLOAT,false,0,0);gl.drawArrays(gl.TRIANGLES,0,m.c)}
 function trans(m,off,al,col,sp,fa,fc){gl.enable(gl.CULL_FACE);gl.cullFace(gl.FRONT);one(m,off,al,col,sp,fa,fc);gl.cullFace(gl.BACK);one(m,off,al,col,sp,fa,fc);gl.disable(gl.CULL_FACE)}
 xp+=(tgt-xp)*.12;const op=+E('open').value*xp;const ua=E('alpha').value/100;
 gl.disable(gl.BLEND);gl.depthMask(true);
 const petg=mat=='p';
 if(petg)gl.clearColor(.24,.26,.31,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 if(E('sPcb').checked)pcb.forEach((m,i)=>one(m,op*.42,1,petg&&i==0?[.045,.045,.055]:null,petg?.5:.1,0,petg?.15:0));
 gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);
 const items=[];
 if(E('sBot').checked)items.push({m:meshes[0],off:0,c:16});
 if(E('sTop').checked)items.push({m:topMesh,off:op,c:16});
 // gambar yang lebih jauh dari kamera dulu
 items.sort((p,q)=>Math.hypot(ex-st.tx,ey-st.ty,ez-(st.tz+p.off+(p.m==topMesh?7:0)))<Math.hypot(ex-st.tx,ey-st.ty,ez-(st.tz+q.off+(q.m==topMesh?7:0)))?1:-1);
 for(const it of items){
  if(petg){if(it.m===topMesh)trans(it.m,it.off,.14*ua,[.82,.9,1],1.1,.55,1.0);else trans(it.m,it.off,.62*ua,[.035,.035,.045],1.0,.35,.8)}
  else{gl.depthMask(ua>=1);one(it.m,it.off,ua,null,.12,0,0);gl.depthMask(false)}
 }
 gl.depthMask(true);gl.disable(gl.BLEND);
 }
function draw(){draw1();requestAnimationFrame(draw)}
const cv=gl.canvas;const ptr=new Map();let pd=0,pc=null;
const clampD=d=>Math.max(15,Math.min(250,d));
cv.addEventListener('pointerdown',e=>{ptr.set(e.pointerId,{x:e.clientX,y:e.clientY,b:e.button});cv.setPointerCapture(e.pointerId);pd=0});
cv.addEventListener('pointerup',e=>{ptr.delete(e.pointerId);pd=0});cv.addEventListener('pointercancel',e=>{ptr.delete(e.pointerId);pd=0});
cv.addEventListener('contextmenu',e=>e.preventDefault());
cv.addEventListener('pointermove',e=>{const q=ptr.get(e.pointerId);if(!q)return;const dx=e.clientX-q.x,dy=e.clientY-q.y;q.x=e.clientX;q.y=e.clientY;
 if(ptr.size==2){const [a,b]=[...ptr.values()];const d=Math.hypot(a.x-b.x,a.y-b.y);if(pd)st.dist=clampD(st.dist*pd/d);pd=d;
  const mx=(a.x+b.x)/2,my=(a.y+b.y)/2;if(pc){const k=st.dist*.0015,ddx=mx-pc.x,ddy=my-pc.y;st.tx+=Math.sin(st.yaw)*ddx*k;st.ty-=Math.cos(st.yaw)*ddx*k;st.tz+=ddy*k}pc={x:mx,y:my};return}
 pc=null;
 if(q.b===2||e.shiftKey){const k=st.dist*.002;st.tx+=Math.sin(st.yaw)*dx*k;st.ty-=Math.cos(st.yaw)*dx*k;st.tz+=dy*k}
 else{st.yaw-=dx*.008;st.pitch=Math.max(-1.5,Math.min(1.5,st.pitch+dy*.008))}});
cv.addEventListener('wheel',e=>{e.preventDefault();st.dist=clampD(st.dist*Math.exp(e.deltaY*.001))},{passive:false});
E('mP').onclick=()=>{mat='p';E('mP').classList.add('on');E('mC').classList.remove('on')};E('mC').onclick=()=>{mat='c';E('mC').classList.add('on');E('mP').classList.remove('on')};
function snap(w,h){force=[w,h];xp=tgt;draw1();const u=gl.canvas.toDataURL('image/png');force=null;return u}
E('png').onclick=()=>{const u=snap(1600,1000);const a=document.createElement('a');a.href=u;a.download='casing_smd_v15.png';a.click()};
E('sw').onclick=()=>{tgt=tgt?0:1;E('sw').classList.toggle('on',!!tgt);E('swt').textContent=tgt?'Explode':'Rakit'};
E('tg').onclick=()=>{const m=E('more'),o=m.style.display=='block';m.style.display=o?'none':'block';E('tg').textContent=o?'Pengaturan ▾':'Pengaturan ▴'};
const view=(y,p)=>()=>{st.yaw=y;st.pitch=p};
E('vTop').onclick=view(-Math.PI/2,1.5);E('vFront').onclick=view(Math.PI,.05);E('vBack').onclick=view(0,.05);E('vIso').onclick=view(-.9,.6);
(function(){const h=new URLSearchParams(location.hash.slice(1));if(h.has('m')&&h.get('m')=='c'){mat='c';E('mC').click()}
if(h.has('x')){tgt=+h.get('x');xp=tgt;E('sw').classList.toggle('on',!!tgt);E('swt').textContent=tgt?'Explode':'Rakit'}
if(h.has('yaw'))st.yaw=+h.get('yaw');if(h.has('pitch'))st.pitch=+h.get('pitch');if(h.has('dist'))st.dist=+h.get('dist');if(h.has('tz'))st.tz=+h.get('tz');if(h.has('clean')){E('ui').style.display='none';E('hint').style.display='none'}})();
draw();
</script></body></html>'''
html=html.replace('__BOT__',bot).replace('__TOP__',top)
open(sys.argv[4],'w',encoding='utf-8').write(html)
print(nb,nt,len(html))

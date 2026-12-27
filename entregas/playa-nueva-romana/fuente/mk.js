const fs=require('fs');const t=require('./geo/tc/package/dist/topojson-client.js');
const w=JSON.parse(fs.readFileSync('geo/package/countries-10m.json'));const F=t.feature(w,w.objects.countries).features;
// lon/lat -> unidades: x=(lon+72)*cos(18.6)*1000, y=(20-lat)*1000
const c=Math.cos(18.6*Math.PI/180),X=l=>((l+72)*c*1000).toFixed(1),Y=l=>((20-l)*1000).toFixed(1);
const path=f=>{const P=f.geometry.type=='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates;return P.map(p=>p.map(r=>'M'+r.map(q=>X(q[0])+' '+Y(q[1])).join('L')+'Z').join('')).join('')};
const box=f=>JSON.stringify(f.geometry.coordinates).match(/-?\d+\.?\d*,-?\d+\.?\d*/g).some(s=>{const[a,b]=s.split(',').map(Number);return a>-80&&a<-63&&b>14&&b<24});
let o={};F.filter(box).forEach(f=>o[f.properties.name]=path(f));console.log(Object.keys(o));
const pt=(a,b)=>[+X(b),+Y(a)];const P={sd:pt(18.4861,-69.9312),spm:pt(18.4616,-69.2972),lr:pt(18.4273,-68.9728),pc:pt(18.5601,-68.3725),pnr:pt(18.412,-69.14)};console.log(P);
fs.writeFileSync('img/mapa.js','const GEO='+JSON.stringify(o)+',PT='+JSON.stringify(P)+';')
// distancia de cada punto a la costa
const rd=F.find(f=>f.properties.name=='Dominican Rep.');const V=rd.geometry.coordinates.flat(3);let near=[];for(let i=0;i<V.length;i+=2)if(V[i]>-69.4&&V[i]<-68.8&&V[i+1]<18.6)near.push([V[i].toFixed(3),V[i+1].toFixed(3)]);console.log(near.join(' | '))

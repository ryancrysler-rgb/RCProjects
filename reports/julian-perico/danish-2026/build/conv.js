const A=f=>require('/home/user/rc-greenlight/automation/'+f);
const DP=A('dpworld-adapter.js'), SC=A('shot-csv.js'), fs=require('fs');
const txt=fs.readFileSync('/home/user/RCProjects/europeantour/SHOT_BY_SHOT_danish-golf-championship-2026131.csv','utf8');
const card=JSON.parse(fs.readFileSync('card.json','utf8'));
for (const R of [1,2,3,4]) {
  const c=card.cards[R].holes;
  const cardPar={}, cardScores={}, holeLengths={};
  for (const [h,p,y] of card.course) { cardPar[h]=c[h][0]; cardScores[h]=c[h][1]; holeLengths[h]=y; }
  const r=DP.readCsv(txt,{player:'Julian Perico',round:R,units:'yd',holeLengths,holeLengthUnits:'yd',cardPar,cardScores});
  fs.writeFileSync(`perico-r${R}.csv`, r.csv);
  const H=SC.parse(r.csv).holes;
  console.log('R'+R, H.length, H.reduce((a,h)=>a+h.score,0), H.reduce((a,h)=>a+h.par,0), (r.notes||[]).slice(0,3), (r.problems||[]).slice(0,3));
}

s=open('../../bm/sablon.html',encoding='utf8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:70]); s=s.replace(o,n)
rep("<title>Selâmet Yolları — Bulûğu'l-Merâm Tercümesi ve Şerhi</title>","<title>Hak Dini Kur'an Dili — Cilt /*CILT*/</title>")
rep("<h1>Selâmet Yolları</h1>","<h1>Hak Dini Kur’an Dili <small>· Cilt /*CILT*/</small></h1>")
rep('placeholder="Kitapta ara (Türkçe veya Arapça)…" aria-label="Kitapta ara"','placeholder="Bu ciltte ara…" aria-label="Bu ciltte ara"')
rep('<input class="inp" id="no" type="number" min="1" placeholder="Hadis no" aria-label="Hadis numarası">','<input class="inp" id="no" type="text" placeholder="Sûre:âyet" aria-label="Sûre ve âyet numarası (örnek 2:255)">')
rep('<button class="btn" id="kucult"','<button class="btn" id="dip" aria-label="Dipnotları göster/gizle">Dipnot</button>\n    <button class="btn" id="kucult"')
rep('<button class="btn on" data-m="h">Hadisler</button>\n      <button class="btn" data-m="k">Konular</button>','<button class="btn on" data-m="h">Sûreler</button>')
rep('placeholder="Listede süz: numara veya kelime"','placeholder="Sûre ara: ad veya numara"')
rep(".top h1{font:700 17px var(--f-body);margin:0 6px 0 0;color:var(--accent);white-space:nowrap}",".top h1{font:700 17px var(--f-body);margin:0 6px 0 0;color:var(--accent);white-space:nowrap}\n.top h1 small{font:500 13px var(--f-ui);color:var(--muted)}")
rep("#ara{width:230px}#no{width:92px}","#ara{width:210px}#no{width:104px}")
rep("aside.dn{","body.dipyok aside.dn,body.dipyok sup.r{display:none}\n.op{font:11.5px var(--f-ui);color:var(--muted);vertical-align:2px;margin:0 2px}\n.ic p.ab{font-weight:700;text-align:start;margin-top:1.1em;color:var(--accent)}\n.oge.dis .t{color:var(--muted)}\n.oge.alt{padding-left:26px;font-size:14px}\n.oge.alt .n{min-width:0;font-weight:500}\naside.dn{")
a=s.index('var U=[],HN={};'); b=s.index("var $=function(i)")
s=s[:a]+'''var SUR=JSON.parse(document.getElementById('sure').textContent),CILT=/*CILT*/;
var U=[],SB={};
V.forEach(function(c){c.u.forEach(function(u){u.c=c.c;u.i=U.length;U.push(u);if(u.k==='s')SB[u.sn]=u.i;});});
function dosya(c){return 'Hak Dini Kur\\'an Dili - Cilt '+c+'.html';}
function guzel(ad){return ad.toLocaleLowerCase('tr').replace(/(^|[\\s\\-])(\\S)/g,function(_,a,b){return a+b.toLocaleUpperCase('tr');});}
'''+s[b:]
rep('<script type="application/json" id="gorsel">','<script type="application/json" id="sure">/*SURE*/</script>\n<script type="application/json" id="gorsel">')
rep("function duz(x){return x.replace(/\\x01[^\\x02]*\\x02/g,' ').replace(/\\x03\\d+\\x04/g,' ').replace(/\\x06\\d+\\x07/g,'');}","function duz(x){return x.replace(/\\x01[^\\x02]*\\x02/g,' ').replace(/\\x03\\d+\\x04/g,' ').replace(/\\x06\\d+\\x07/g,'').replace(/\\x08\\d+\\x09/g,'');}")
a=s.index("function baslik(u){"); b=s.index("var st={")
s=s[:a]+'''function baslik(u){
  if(u.k==='s')return guzel(u.sa)+' Sûresi — giriş';
  if(u.k==='a')return guzel(u.sa||'')+(u.a&&u.a.length?' '+(u.a[0]===u.a[1]?u.a[0]:u.a[0]+'–'+u.a[1]):'');
  return guzel(u.x);
}
'''+s[b:]
rep("function kay(k,v){try{if(v===undefined)return localStorage.getItem('selamet:'+k);localStorage.setItem('selamet:'+k,v);}catch(e){return null;}}","function kay(k,v){try{if(v===undefined)return localStorage.getItem('hdkd'+CILT+':'+k);localStorage.setItem('hdkd'+CILT+':'+k,v);}catch(e){return null;}}")
rep("  h=h.replace(/\\x06(\\d+)\\x07/g,'<sup class=\"r\">$1</sup>');","  h=h.replace(/\\x06(\\d+)\\x07/g,'<sup class=\"r\">$1</sup>');\n  h=h.replace(/\\x08(\\d+)\\x09/g,'<span class=\"op\" title=\"İlk baskıdaki sayfa\">[$1]</span>');")
a=s.index("  var h='<div class=\"bas\"><div class=\"ust\">"); b=s.index("  var sayfa=u.s,ilkG=true;")
s=s[:a]+'''  var h='<div class="bas"><div class="ust"><span>Cilt '+u.c+' · s. '+u.s+'</span>';
  h+='<button class="btn" id="yer" style="padding:3px 9px">'+(st.ys[i]?'★ Yer imi':'☆ Yer imi ekle')+'</button></div>';
  h+='<h2>'+esc(u.k==='a'?guzel(u.sa||'')+' Sûresi':baslik(u).replace(' — giriş',''))+'</h2>';
  if(u.k==='a'&&u.a&&u.a.length)h+='<p class="alt">'+(u.a[0]===u.a[1]?u.a[0]+'. âyet':u.a[0]+'–'+u.a[1]+'. âyetler')+(u.sn?' · '+u.sn+'. sûre':'')+'</p>';
  else if(u.k==='s')h+='<p class="alt">'+u.sn+'. sûre · giriş</p>';
  h+='</div>';
'''+s[b:]
a=s.index("  if(u.at){ilkG=false;"); b=s.index("  u.b.forEach(function(b){")
s=s[:a]+s[b:]
rep("""    if(b[0]==='g'){h+='<figure class="ar'+(u.k==='h'&&ilkG?' had':'')+'" data-s="'+b[1]+'">'+img(b[2],'gb')+'</figure>';ilkG=false;}""","""    if(b[0]==='g'){h+='<figure class="ar'+(u.k==='a'&&ilkG?' had':'')+'" data-s="'+b[1]+'">'+img(b[2],'gb')+'</figure>';}
    else if(b[0]==='h'&&ilkG&&/Meâl/.test(b[2])){ilkG=false;h+='<h3 data-s="'+b[1]+'">'+metin(b[2])+'</h3>';}""")
rep("""    else h+='<p'+(b[3]?' class="meal"':'')+' data-s="'+b[1]+'">'+metin(b[2])+'</p>';""","""    else{var dz=duz(b[2]).trim(),ab=!b[3]&&dz.length<72&&dz.length>2&&!/[.,;:!?”"’)]$/.test(dz)&&b[2].indexOf('\\x01')<0;
      h+='<p'+(b[3]?' class="meal"':(ab?' class="ab"':''))+' data-s="'+b[1]+'">'+metin(b[2])+'</p>';}""")
rep("  try{history.replaceState(null,'',u.k==='h'?'#h'+u.n:'#b'+i);}catch(e){}","  try{history.replaceState(null,'','#u'+i);}catch(e){}")
rep("function kisa(u){return u.k==='h'?'Hadis '+u.n:(u.x.length>26?u.x.slice(0,25)+'…':u.x);}","function kisa(u){var t=baslik(u);return t.length>30?t.slice(0,29)+'…':t;}")
rep("function ogeH(u){return '<div class=\"oge'+(u.k==='b'?' bol':'')+'\" data-i=\"'+u.i+'\"><span class=\"n\">'+(u.k==='h'?u.n:'§')+'</span><span class=\"t\">'+esc(baslik(u))+'</span><span class=\"s\">'+u.s+'</span></div>';}",
    "function ogeH(u,alt){return '<div class=\"oge'+(alt?' alt':' bol')+'\" data-i=\"'+u.i+'\"><span class=\"n\">'+(alt?'':(u.sn||'§'))+'</span><span class=\"t\">'+esc(alt?(u.k==='a'&&u.a&&u.a.length?(u.a[0]===u.a[1]?u.a[0]+'. âyet':u.a[0]+'–'+u.a[1]+'. âyetler'):(u.k==='s'?'Giriş':baslik(u))):baslik(u))+'</span><span class=\"s\">'+u.s+'</span></div>';}")
a=s.index("  if(m==='h'){"); b=s.index("  }else if(m==='y'){")
s=s[:a]+'''  if(m==='h'){
    if(!q)U.forEach(function(u){if(u.k==='o')h+=ogeH(u);});
    SUR.forEach(function(sr){
      var ad=guzel(sr.ad);
      if(q&&!(norm(ad).indexOf(q)>=0||String(sr.n)===q))return;
      if(sr.c!==CILT){h+='<div class="oge dis" data-dis="'+sr.c+'" data-sn="'+sr.n+'"><span class="n">'+sr.n+'</span><span class="t">'+esc(ad)+'</span><span class="s">Cilt '+sr.c+' ↗</span></div>';return;}
      var acik=st.acikS===sr.n;
      h+='<div class="oge bol" data-sure="'+sr.n+'"><span class="n">'+sr.n+'</span><span class="t">'+esc(ad)+'</span><span class="s">'+(acik?'▾':'▸')+'</span></div>';
      if(acik)U.forEach(function(u){if(u.sn===sr.n)h+=ogeH(u,1);});
    });
'''+s[b:]
rep("if(o.dataset.i!==undefined){if(!o.dataset.v)st.vurgu=null;ac(+o.dataset.i);}else sayfayaGit(+o.dataset.c,+o.dataset.s);return;}","if(o.dataset.dis){location.href=encodeURI(dosya(o.dataset.dis))+'#s'+o.dataset.sn;return;}\n    if(o.dataset.sure){var sn=+o.dataset.sure;if(st.acikS===sn){st.acikS=null;listele();return;}st.acikS=sn;st.vurgu=null;ac(SB[sn]);listele();return;}\n    if(o.dataset.i!==undefined){if(!o.dataset.v)st.vurgu=null;ac(+o.dataset.i);}return;}")
a=s.index("function noyaGit(){"); b=s.index("$('git').onclick=noyaGit;")
s=s[:a]+'''function ayeteGit(sn,ay){
  var sr=SUR[sn-1];if(!sr)return false;
  if(sr.c!==CILT){location.href=encodeURI(dosya(sr.c))+'#a'+sn+':'+(ay||1);return true;}
  var en=SB[sn];
  if(ay)U.forEach(function(u){if(u.sn===sn&&u.k==='a'&&u.a&&u.a.length&&u.a[0]<=ay)en=u.i;});
  st.vurgu=null;st.acikS=sn;ac(en);listele();return true;
}
function noyaGit(){var v=$('no').value.trim();if(!v)return;
  var m=/^(\\d{1,3})\\s*[:\\/.\\s]\\s*(\\d{1,3})$/.exec(v)||/^(\\d{1,3})$/.exec(v);
  if(m){if(!ayeteGit(+m[1],m[2]?+m[2]:0))alert('1–114 arasında bir sûre numarası yazın. Örnek: 2:255');return;}
  var m2=/^(.*?)[\\s:]*(\\d{1,3})?$/.exec(v),q=norm(m2[1]),sr=SUR.filter(function(x){return norm(guzel(x.ad)).indexOf(q)>=0;})[0];
  if(sr)ayeteGit(sr.n,m2[2]?+m2[2]:0);else alert('Sûre bulunamadı. Örnek: 2:255 ya da Bakara 255');}
'''+s[b:]
rep("h+='<div class=\"oge\" data-i=\"'+i+'\" data-v=\"1\"><span class=\"n\">'+(U[i].k==='h'?U[i].n:'§')+'</span>","h+='<div class=\"oge\" data-i=\"'+i+'\" data-v=\"1\"><span class=\"n\">'+(U[i].sn||'§')+'</span>")
rep("if(!DZ)DZ=U.map(function(u){return norm((u.at?u.at.map(function(t){return t[1];}).join(' \\n ')+' \\n ':'')+u.b.map(","if(!DZ)DZ=U.map(function(u){return norm(u.b.map(")
rep("$('tema').onclick=","$('dip').onclick=function(){var y=document.body.classList.toggle('dipyok');kay('dip',y?'0':'1');this.classList.toggle('on',!y);};\nif(kay('dip')==='0')document.body.classList.add('dipyok');else $('dip').classList.add('on');\n$('tema').onclick=")
a=s.index("(function(){\n  var h=location.hash"); b=s.index("</script>\n</body>")
s=s[:a]+'''function hashle(){
  var h=location.hash,m;
  if((m=/^#a(\\d+):(\\d+)$/.exec(h))){ayeteGit(+m[1],+m[2]);return true;}
  if((m=/^#s(\\d+)$/.exec(h))&&SB[+m[1]]!==undefined){st.acikS=+m[1];ac(SB[+m[1]]);listele();return true;}
  if((m=/^#u(\\d+)$/.exec(h))&&U[+m[1]]){st.acikS=U[+m[1]].sn||null;ac(+m[1]);listele();return true;}
  return false;
}
(function(){
  if(!hashle()){var s0=kay('son'),i=(s0!==null&&s0!==''&&!isNaN(+s0))?+s0:0;if(!U[i])i=0;st.acikS=U[i].sn||null;ac(i);listele();}
})();
'''+s[b:]
s=s.replace("  }else if(m==='k'){","  }else if(m==='k_yok'){")
open('sablon.html','w',encoding='utf8').write(s)

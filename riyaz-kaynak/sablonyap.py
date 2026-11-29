s=open('../../bm/sablon.html',encoding='utf8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:70]); s=s.replace(o,n)
rep("<title>Selâmet Yolları — Bulûğu'l-Merâm Tercümesi ve Şerhi</title>","<title>Riyâzü's-sâlihîn — Tercüme ve Şerh</title>")
rep("<h1>Selâmet Yolları</h1>","<h1>Riyâzü’s-sâlihîn</h1>")
rep('<button class="btn on" data-m="h">Hadisler</button>\n      <button class="btn" data-m="k">Konular</button>','<button class="btn on" data-m="h">Hadisler</button>\n      <button class="btn" data-m="k">Bölümler</button>')
rep("localStorage.getItem('selamet:'+k);localStorage.setItem('selamet:'+k,v);","localStorage.getItem('riyaz:'+k);localStorage.setItem('riyaz:'+k,v);")
rep("function duz(x){return x.replace(/\\x01[^\\x02]*\\x02/g,' ').replace(/\\x03\\d+\\x04/g,' ').replace(/\\x06\\d+\\x07/g,'');}","function duz(x){return x.replace(/[\\x10-\\x13]/g,'');}")
a=s.index("function baslik(u){"); b=s.index("var st={")
s=s[:a]+'''function guzel(x){return x===x.toLocaleUpperCase('tr')?x.toLocaleLowerCase('tr').replace(/(^|[\\s\\-“(])(\\S)/g,function(_,a,b){return a+b.toLocaleUpperCase('tr');}):x;}
function baslik(u){
  if(u.k==='b')return guzel(u.x);
  if(u._t)return u._t;
  var p=u.b.filter(function(b){return b[0]==='p'&&b[3]==='b';})[0]||u.b.filter(function(b){return b[0]==='p';})[0];
  var t=p?duz(p[2]).replace(/^[«“"\\s–-]+/,''):'';
  return (u._t=t.length>74?t.slice(0,72)+'…':t);
}
'''+s[b:]
a=s.index("function img(id,sinif){"); b=s.index("function vurgula(kok){")
s=s[:a]+'''function img(id){var g=G[id];if(!g)return '';
  return '<img class="g gs" alt="Arapça metin" loading="lazy" src="data:image/'+(g[3]||'jpeg')+';base64,'+g[0]+'" width="'+g[1]+'" height="'+g[2]+'" style="width:calc(var(--k)*'+Math.round(g[1]*1.15)+'px)">';}
function metin(x){
  return esc(x).replace(/\\x10/g,'<b>').replace(/\\x11/g,'</b>').replace(/\\x12/g,'<i>').replace(/\\x13/g,'</i>');
}
'''+s[b:]
a=s.index("function ac(i,ops){"); b=s.index("function kisa(u)")
s=s[:a]+'''function ac(i,ops){
  ops=ops||{};i=Math.max(0,Math.min(U.length-1,i));st.i=i;var u=U[i];
  var h='<div class="bas"><div class="ust"><span>Cilt '+u.c+'</span>';
  h+='<button class="btn" id="yer" style="padding:3px 9px">'+(st.ys[i]?'★ Yer imi':'☆ Yer imi ekle')+'</button></div>';
  h+='<h2>'+(u.k==='h'?'Hadis '+u.n:esc(guzel(u.x)))+'</h2></div>';
  if(u.at)h+='<figure class="ar had"><p class="arm" lang="ar" dir="rtl"><span class="ano">'+u.n.toLocaleString('ar-EG',{useGrouping:false})+' ـ</span> '+esc(u.at)+'</p><figcaption>Riyâzü’s-sâlihîn, thk. Mâhir Yâsîn el-Fahl (el-Mektebetü’ş-Şâmile)'+(u.an&&u.an!==u.n?' · Şâmile’deki no: '+u.an:'')+'</figcaption></figure>';
  var ilk=true;
  u.b.forEach(function(b){
    if(b[0]==='g')h+='<figure class="ar gr">'+b[2].map(img).join('')+'</figure>';
    else if(b[0]==='h'){if(!(b[3]&&u.k==='b'&&ilk))h+='<h3>'+metin(b[2])+'</h3>';}
    else{var c=b[3]==='b'?'meal':(b[3]==='i'?'ita':'');if(b[4])c+=' sag';
      h+='<p'+(c?' class="'+c.trim()+'"':'')+'>'+(u.k==='h'&&ilk&&b[0]==='p'?'':'')+metin(b[2])+'</p>';}
    ilk=false;
  });
  h+='<div class="gez">'+(i>0?'<button class="btn" data-git="'+(i-1)+'">◀ '+esc(kisa(U[i-1]))+'</button>':'<span></span>')+(i<U.length-1?'<button class="btn" data-git="'+(i+1)+'">'+esc(kisa(U[i+1]))+' ▶</button>':'')+'</div>';
  $('ic').innerHTML=h;
  var ilkM=vurgula($('ic'));
  $('ana').scrollTop=0;
  if(ilkM)ilkM.scrollIntoView({block:'center'});
  kay('son',i);
  try{history.replaceState(null,'',u.k==='h'?'#h'+u.n:'#b'+i);}catch(e){}
  sec();
  $('app').classList.remove('acik');
}
'''+s[b:]
rep("function kisa(u){return u.k==='h'?'Hadis '+u.n:(u.x.length>26?u.x.slice(0,25)+'…':u.x);}","function kisa(u){if(u.k==='h')return 'Hadis '+u.n;var x=guzel(u.x);return x.length>26?x.slice(0,25)+'…':x;}")
rep("function ogeH(u){return '<div class=\"oge'+(u.k==='b'?' bol':'')+'\" data-i=\"'+u.i+'\"><span class=\"n\">'+(u.k==='h'?u.n:'§')+'</span><span class=\"t\">'+esc(baslik(u))+'</span><span class=\"s\">'+u.s+'</span></div>';}",
    "function ogeH(u){return '<div class=\"oge'+(u.k==='b'?' bol':'')+'\" data-i=\"'+u.i+'\"><span class=\"n\">'+(u.k==='h'?u.n:'§')+'</span><span class=\"t\">'+esc(baslik(u))+'</span></div>';}")
a=s.index("  }else if(m==='k'){"); b=s.index("  }else if(m==='y'){")
s=s[:a]+'''  }else if(m==='k'){
    V.forEach(function(c){
      var z='';c.u.forEach(function(u){if(u.k!=='b')return;if(q&&norm(baslik(u)).indexOf(q)<0)return;z+=ogeH(u);});
      if(z)h+='<div class="cb">Cilt '+c.c+'</div>'+z;});
'''+s[b:]
rep("if(!DZ)DZ=U.map(function(u){return norm((u.at?u.at.map(function(t){return t[1];}).join(' \\n ')+' \\n ':'')+u.b.map(function(b){return b[0]==='g'?'':duz(b[2]);}).join(' \\n '));});","if(!DZ)DZ=U.map(function(u){return norm((u.at?u.at+' \\n ':'')+u.b.map(function(b){return b[0]==='g'?'':duz(b[2]);}).join(' \\n '));});")
rep("figure.ar figcaption{",".ic p.ita{font-style:italic}\n.ic p.sag{text-align:right;color:var(--muted);font-size:.9em}\nfigure.ar.gr img{display:block;margin:2px auto}\nfigure.ar figcaption{")
rep("var G=JSON.parse(document.getElementById('gorsel').textContent);","var G=JSON.parse(document.getElementById('gorsel').textContent);")
open('sablon.html','w',encoding='utf8').write(s)

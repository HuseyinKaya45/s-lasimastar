s=open('../../es/kod/sablon.html',encoding='utf8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:70]); s=s.replace(o,n)
rep("<title>Hak Dini Kur'an Dili — Cilt /*CILT*/</title>","<title>Keşşâf Tefsiri — Cilt /*CILT*/</title>")
rep("<h1>Hak Dini Kur’an Dili <small>· Cilt /*CILT*/</small></h1>","<h1>Keşşâf Tefsiri <small>· Cilt /*CILT*/</small></h1>")
rep("function dosya(c){return 'Hak Dini Kur\\'an Dili - Cilt '+c+'.html';}","function dosya(c){return 'Keşşâf Tefsiri - Cilt '+c+'.html';}")
rep("localStorage.getItem('hdkd'+CILT+':'+k);localStorage.setItem('hdkd'+CILT+':'+k,v);","localStorage.getItem('kessaf'+CILT+':'+k);localStorage.setItem('kessaf'+CILT+':'+k,v);")
rep('<button class="btn" id="dip"','<button class="btn" id="arb" aria-label="Arapça metni göster/gizle">Arapça</button>\n    <button class="btn" id="dip"')
rep(".ic{max-width:820px;",".ic{max-width:1240px;")
rep("aside.dn{font-size:.82em;","""body.aryok .ic{max-width:820px}
.cift{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.86fr);gap:26px;align-items:start;margin:0 0 .5em;padding-top:.2em}
.cift .arp{position:sticky;top:6px;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px;text-align:right}
.cift .arp img{width:100%;height:auto;display:block;margin:0 0 6px auto}
.pno{font:700 .72em var(--f-ui);color:var(--accent2);margin-inline-end:4px}
body.aryok .cift{display:block}
body.aryok .arp,body.aryok figure.ayar{display:none}
figure.ayar img{width:100%;height:auto}
.tekli{max-width:820px;margin-inline:auto}
@media (max-width:900px){.cift{display:block}.cift .arp{position:static;margin:0 0 1em}}
aside.dn{font-size:.82em;""")
a=s.index("  u.b.forEach(function(b){\n    if(b[1]!==sayfa)"); b=s.index("  h+='<div class=\"gez\">'")
s=s[:a]+'''  var grp=null;
  function kapatG(){if(grp){h+='<div class="cift"><div class="tr">'+grp.t+'</div>'+(grp.a?'<div class="arp">'+grp.a+'</div>':'')+'</div>';grp=null;}}
  function koy(x){if(grp)grp.t+=x;else h+='<div class="tekli">'+x+'</div>';}
  function arImg(e,en){var g=G[e[0]];if(!g)return '';return '<img class="g" alt="Arapça metin" loading="lazy" src="data:image/png;base64,'+g+'" width="'+e[1]+'" height="'+e[2]+'" style="max-width:'+Math.round(e[1]*(en||1.25))+'px">';}
  u.b.forEach(function(b){
    if(b[0]!=='a'&&b[1]!==sayfa){sayfa=b[1];koy('<div class="sayfa" data-s="'+sayfa+'">Cilt '+u.c+' · s. '+sayfa+'</div>');}
    if(b[0]==='a'){kapatG();h+='<figure class="ar had ayar tekli" data-s="'+b[1]+'">'+b[2].map(function(e){return arImg(e,1.3);}).join('')+'</figure>';}
    else if(b[0]==='g'){koy('<figure class="ar" data-s="'+b[1]+'">'+img(b[2],'gb')+'</figure>');}
    else if(b[0]==='h'){kapatG();h+='<h3 class="tekli" data-s="'+b[1]+'">'+metin(b[2])+'</h3>';}
    else if(b[0]==='d')koy('<aside class="dn" data-s="'+b[1]+'">'+(b[3]?'<b>'+b[3]+'</b> ':'')+metin(b[2])+'</aside>');
    else if(b.length>4){kapatG();grp={t:'<p data-s="'+b[1]+'"><span class="pno">['+b[4]+']</span>'+metin(b[2])+'</p>',a:(b[5]||[]).map(function(e){return arImg(e);}).join('')};}
    else{if(b[3])kapatG();var dz=duz(b[2]).trim(),ab=!b[3]&&dz.length<72&&dz.length>2&&!/[.,;:!?”"’)\\]]$/.test(dz)&&b[2].indexOf('\\x01')<0;
      koy('<p'+(b[3]?' class="meal"':(ab?' class="ab"':''))+' data-s="'+b[1]+'">'+metin(b[2])+'</p>');}
  });
  kapatG();
'''+s[b:]
rep("if(!DZ)DZ=U.map(function(u){return norm(u.b.map(function(b){return b[0]==='g'?'':duz(b[2]);}).join(' \\n '));});","if(!DZ)DZ=U.map(function(u){return norm(u.b.map(function(b){return typeof b[2]==='string'&&b[0]!=='g'?duz(b[2]):'';}).join(' \\n '));});")
rep("$('dip').onclick=","$('arb').onclick=function(){var y=document.body.classList.toggle('aryok');kay('arb',y?'0':'1');this.classList.toggle('on',!y);};\nif(kay('arb')==='0')document.body.classList.add('aryok');else $('arb').classList.add('on');\n$('dip').onclick=")
rep("  var p=u.b.filter(function(b){return b[0]==='p';})[0];","",0) if False else None
open('sablon.html','w',encoding='utf8').write(s)

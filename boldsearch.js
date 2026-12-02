/* 🔎 Term search for Study Mate photo decks (made by Claude, Dec 2 2026).
   Adds a "🔎 Search" button to the deck bar. Type any term (or part of one):
   - tap a result  → jumps to that card with the answer showing
   - "📚 Study these" → drills only the matching cards (answers hidden)
   - "🌐 All labs"  → opens the cross-lab search page with the same words
   Links like  deck.html#card=12  open card 12 revealed;  deck.html#find=vagus  opens the search.
   Loaded by swipe.js on gross-anatomy deck pages. */
(function(){
  if(window.__bsearch)return;window.__bsearch=1;
  function ready(f){if(document.readyState!=='loading')f();else document.addEventListener('DOMContentLoaded',f)}
  ready(function(){
    var bar=document.querySelector('.bar'),cards=[].slice.call(document.querySelectorAll('section.card'));
    if(!bar||!cards.length)return;
    function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim()}
    function txt(el){return el?el.textContent.replace(/\s+/g,' ').trim():''}
    var data=cards.map(function(c,i){
      var nm=c.querySelector('.an .nm, .ans .name, .an .name, .nm');
      var name=txt(nm)||txt(c.querySelector('.an'))||txt(c.querySelector('.q'));
      var fx=txt(c.querySelector('.an .fx, .ans .clue, .fx'));
      var img=c.querySelector('.pic img, .an img, .ans img');
      return {i:i,name:name,fx:fx,n:norm(name),f:norm(fx+' '+txt(c.querySelector('.q'))),img:img?img.getAttribute('src'):''};
    });
    var css=document.createElement('style');
    css.textContent='#bsbox{display:none;position:sticky;top:58px;z-index:6;background:#fff;border:2px solid #e4cdf2;border-radius:16px;padding:10px;margin:0 0 10px;box-shadow:0 8px 24px #6b328722}#bsbox.on{display:block}'+
      '#bsin{width:100%;font-size:18px;padding:11px 14px;border:2px solid #d9bfe9;border-radius:999px;outline:none;color:#4b1f70}#bsin:focus{border-color:#e05fa8}'+
      '#bsrow{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0 2px}#bsrow button,#bsrow a{border:0;border-radius:999px;padding:8px 12px;font-weight:800;background:#f3eafb;color:#65328c;font-size:14px;text-decoration:none;cursor:pointer}#bsrow .hot{color:#fff;background:linear-gradient(120deg,#6a3392,#e05fa8)}'+
      '#bsmeta{font-size:13px;font-weight:800;color:#b0679a;margin:4px 2px}#bsres{max-height:52vh;overflow:auto;display:grid;gap:6px}'+
      '.bsr{display:flex;gap:10px;align-items:center;padding:7px;border-radius:12px;background:#faf4fd;cursor:pointer;border:1px solid #efe2f7}.bsr:hover{background:#f3e6fb}'+
      '.bsr img{width:64px;height:48px;object-fit:cover;border-radius:8px;flex:none;background:#eee}.bsr b{display:block;color:#5d2d82;font-size:15px}.bsr small{display:block;color:#8a6b99;font-size:12px;line-height:1.3;max-height:2.6em;overflow:hidden}.bsr .no{width:64px;height:48px;border-radius:8px;flex:none;background:#efe2f7;display:flex;align-items:center;justify-content:center}'+
      '.bsr mark{background:#ffe0f0;color:inherit;border-radius:3px}';
    document.head.appendChild(css);
    var btn=document.createElement('button');btn.textContent='🔎 Search';btn.id='bsbtn';
    var cnt=document.getElementById('count');bar.insertBefore(btn,cnt||null);
    var box=document.createElement('div');box.id='bsbox';
    box.innerHTML='<input id="bsin" type="search" placeholder="Search a term in this deck… e.g. facial, vagus, lacrimal" autocomplete="off" autocapitalize="off" spellcheck="false">'+
      '<div id="bsrow"><button id="bsstudy" class="hot">📚 Study these</button><a id="bsall" href="gross-anatomy-p4-search.html">🌐 All labs</a><button id="bsclose">✕ Close</button></div><div id="bsmeta"></div><div id="bsres"></div>';
    bar.parentNode.insertBefore(box,bar.nextSibling);
    if(!/gross-anatomy-lab(2[6-9]|3[0-5])-/.test(location.pathname))box.querySelector('#bsall').style.display='none';
    var inp=box.querySelector('#bsin'),res=box.querySelector('#bsres'),meta=box.querySelector('#bsmeta'),hits=[];
    function esc(s){return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
    function hl(s,toks){var e=esc(s);toks.forEach(function(t){if(t.length<2)return;e=e.replace(new RegExp('('+t.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig'),'<mark>$1</mark>')});return e}
    function search(){
      var q=norm(inp.value),toks=q?q.split(' '):[];
      box.querySelector('#bsall').href='gross-anatomy-p4-search.html'+(q?'#q='+encodeURIComponent(inp.value.trim()):'');
      if(!toks.length){hits=[];res.innerHTML='';meta.textContent=data.length+' cards in this deck · type a term';return}
      var a=[],b=[];
      data.forEach(function(d){
        var inName=toks.every(function(t){return d.n.indexOf(t)>-1}),any=inName||toks.every(function(t){return (d.n+' '+d.f).indexOf(t)>-1});
        if(inName)a.push(d);else if(any)b.push(d);
      });
      a.sort(function(x,y){var sx=x.n.indexOf(toks[0])===0?0:1,sy=y.n.indexOf(toks[0])===0?0:1;return sx-sy||x.i-y.i});
      hits=a.concat(b);
      meta.textContent=hits.length?(a.length+' card'+(a.length==1?'':'s')+' named that'+(b.length?' · '+b.length+' more mention it':'')):'No match in this deck · try 🌐 All labs';
      res.innerHTML=hits.slice(0,60).map(function(d,k){
        var pic=d.img?'<img src="'+esc(d.img)+'" loading="lazy">':'<span class="no">🧠</span>';
        return '<div class="bsr" data-i="'+d.i+'">'+pic+'<div><b>'+hl(d.name||'(card '+(d.i+1)+')',toks)+(k>=a.length?' <span style="font-weight:700;color:#b0679a">· mentioned</span>':'')+'</b><small>Card '+(d.i+1)+(d.fx?' · '+hl(d.fx.slice(0,140),toks):'')+'</small></div></div>'}).join('');
    }
    function click(id){var b=document.getElementById(id);if(b)b.click()}
    function jump(i,reveal){
      var ok=false;
      try{ord=cards.map(function(_,k){return k});p=i;show();ok=true}catch(e){}
      if(!ok){click('reset');for(var k=0;k<i;k++)click('skip')}
      if(reveal){var c=cards[i];if(c.querySelector('.stg'))click('reveal');else c.classList.add('open')}
      var g=document.getElementById('gridov');if(g)g.hidden=true;
      box.classList.remove('on');scrollTo(0,0);
    }
    res.addEventListener('click',function(e){var r=e.target.closest('.bsr');if(r)jump(+r.getAttribute('data-i'),true)});
    box.querySelector('#bsstudy').onclick=function(){
      if(!hits.length)return;var m=hits.map(function(d){return d.i});
      try{ord=m;p=0;show();box.classList.remove('on')}catch(e){jump(m[0],false)}
    };
    box.querySelector('#bsclose').onclick=function(){box.classList.remove('on')};
    inp.addEventListener('input',search);
    inp.addEventListener('keydown',function(e){e.stopPropagation();if(e.key==='Enter'&&hits.length)jump(hits[0].i,true);if(e.key==='Escape')box.classList.remove('on')});
    btn.onclick=function(){box.classList.toggle('on');if(box.classList.contains('on')){search();inp.focus()}};
    /* the "▦ All cards" start grid covers the deck: give it its own 🔎 Search button */
    function gridBtn(){var g=document.getElementById('gridov'),t=g&&g.querySelector('.gtop');if(!t||t.querySelector('.bsg'))return;
      var b=document.createElement('button');b.className='bsg';b.textContent='🔎 Search a term';
      b.onclick=function(){g.hidden=true;box.classList.add('on');search();inp.focus()};t.insertBefore(b,t.children[1]||null)}
    gridBtn();setTimeout(gridBtn,300);setTimeout(gridBtn,1200);
    function fromHash(){
      var h=decodeURIComponent(location.hash.slice(1)),m;
      if((m=h.match(/^card=(\d+)/))){var i=+m[1];if(i>=0&&i<cards.length)setTimeout(function(){jump(i,true)},30)}
      else if((m=h.match(/^find=(.+)/))){var g=document.getElementById('gridov');if(g)g.hidden=true;inp.value=m[1];box.classList.add('on');search()}
    }
    fromHash();window.addEventListener('hashchange',fromHash);
  });
})();

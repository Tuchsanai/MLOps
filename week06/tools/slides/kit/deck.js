(() => {
  'use strict';
  const deck = JSON.parse(document.querySelector('#deck').textContent);
  const stage = document.querySelector('#stage'), hint = document.querySelector('#hint');
  const popup = document.querySelector('#popup'), viewport = document.querySelector('#viewport');
  const mobile = matchMedia('(max-width: 760px) and (orientation: portrait)');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
  const pad = n => String(n).padStart(2, '0');
  const icons = {
    file:'M5 2h9l5 5v15H5zM14 2v6h5M8 13h8M8 17h6',
    external:'M13 4h7v7m0-7L9 15M10 5H4v15h15v-6',
    play:'M6 4l13 8-13 8z', skip:'M5 4l11 8-11 8zM19 4v16',
    left:'M20 12H4m7-7-7 7 7 7', right:'M4 12h16m-7-7 7 7-7 7',
    close:'m6 6 12 12M6 18 18 6', check:'m4 12 5 5L20 6',
    next:'m9 6 6 6-6 6', expand:'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6',
    grid:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
    bulb:'M9 17c0-4-4-4-4-9a7 7 0 1 1 14 0c0 5-4 5-4 9ZM10 21h4',
    zoom:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0ZM15 15l6 6M7 10h6m-3-3v6',
    book:'M2 5q5-2 10 1 5-3 10-1v15q-5-2-10 1-5-3-10-1ZM12 6v15',
    lab:'M8 3h8M10 3v7l-7 10q0 1 2 1h14q2 0 2-1l-7-10V3M7 14h10',
    copy:'M9 9h12v12H9zM5 15H3V3h12v2', prompt:'m4 5 7 7-7 7m9 0h7',
    history:'M3 4v6h6M3 10a9 9 0 1 1 2 8M12 7v6l3 2',
    branch:'M7 3v13m0 0a3 3 0 1 1 0 6 3 3 0 0 1 0-6ZM17 3a3 3 0 1 1 0 6 3 3 0 0 1 0-6Zm0 6q0 6-9 7',
    box:'m12 2 10 5v10l-10 5-10-5V7zM2 7l10 5 10-5m-10 5v10m-5-17.5 10 5',
    folder:'M2 5q0-1 1-1h6l3 3h9q1 0 1 1v11q0 1-1 1H3q-1 0-1-1ZM2 10h20',
    warning:'M11 4q1-2 2 0l9 16H2ZM12 9v5m0 3v.1',
    ticket:'M2 5h20v4a3 3 0 0 0 0 6v4H2v-4a3 3 0 0 0 0-6ZM15 5v2m0 4v2m0 4v2',
    down:'M12 3v18m-7-7 7 7 7-7', up:'M12 21V3m-7 7 7-7 7 7',
    both:'M6 3v18m-4-4 4 4 4-4M18 21V3m-4 4 4-4 4 4', stop:'M3 12a9 9 0 1 1 18 0 9 9 0 1 1-18 0ZM6 6l12 12',
    terminal:'M2 4h20v16H2zM6 9l3 3-3 3m6 0h5',
    pin:'M12 22S4 15 4 10a8 8 0 0 1 16 0c0 5-8 12-8 12ZM12 7a3 3 0 1 1 0 6 3 3 0 0 1 0-6Z'
  };
  const icon = key => `<svg aria-hidden="true" viewBox="0 0 24 24"><path d="${icons[key]}"/></svg>`;
  const button = (act, label, content, cls='', extra='') =>
    `<button class="${cls}" data-act="${act}" aria-label="${esc(label)}" title="${esc(label)}" ${extra}>${content}</button>`;
  const link = (p, s, text, cls='', extra='') => `<a href="#${p}.${s}" class="${cls}" ${extra}>${text}</a>`;
  const jump = (i, label, body, cls) => link(pi+1,i+1,body,cls,`aria-label="${esc(label)}"${i===bi?' aria-current="step"':''}`);
  let pi = 0, bi = 0, page, beat, art;
  const guesses = new Map();
  const pages = deck.pages;
  const isLab = p => !!p.lab || p.part==='lab';
  const week = () => esc(page.week || deck.week);
  function header() {
    const cover = beat.kind === 'cover', lab = isLab(page);
    const where = page.lab ? `LAB ${page.lab}` : lab ? 'LAB' : 'ทฤษฎี';
    const topic = page.lab ? deck.labs[page.lab-deck.firstLab] :
      beat.kind==='figure' ? page.title : deck.theory[page.topic-1];
    const step = beat.step || page.step;
    const labTitle = step ? `${beat.practice?'':'ขั้น '}${esc(step)} · ${esc(topic)}` : esc(topic);
    const section = page.part ? esc(page.section || (lab?'ภาคปฏิบัติการ':'ภาพรวมบทเรียน')) :
      lab ? (beat.kind === 'divider' ? 'ปฏิบัติการ' : labTitle) : `${pad(page.topic)} &nbsp; ${esc(topic)}`;
    return `<header>
      <div class="brand"><span class="stripes" aria-hidden="true"><i></i><i></i><i></i></span>MLOps<b>WEEK ${week()}</b>${cover?'':'<strong>DVC</strong>'}</div>
      ${page.nodes && !['walk','commits'].includes(beat.kind) && (beat.head || page.head)
        ? rail(beat.nodes || page.nodes,beat.head || page.head) : ''}
      ${cover ? button('zoom','ขยายภาพปก',icon('zoom'),'zoom-cover') :
      `<div class="where"><b>${icon(lab?'lab':'book')}${where}</b><span>${section}</span></div>`}
    </header>`;
  }
  function footer() {
    const n = page.beats.length;
    const tool = (act, title, ico, key, show=true, extra='') => button(act,title+' ('+key+')',
      `${icon(ico)}${show?`<span>${title}</span>`:''}<kbd>${key}</kbd>`,'utility',extra);
    return `<footer>
      <div class="tools">${tool('toc','สารบัญ','grid','O')}${tool('hint','คำใบ้','bulb','H',true,`aria-pressed="${!hint.hidden}"`)}${tool('full','เต็มจอ','expand','F',false)}</div>
      ${n>1?`<nav class="beats" aria-label="เลือกจังหวะ"><span>จังหวะ ${bi+1} / ${n}</span>
        <div>${page.beats.map((b,i)=>jump(i,'จังหวะ '+(i+1),'<i></i>',i===bi?'now':i<bi?'past':'')).join('')}</div></nav>`:''}
      <div class="pager"><span>${pad(pi+1)} <small>/ ${pad(pages.length)}</small></span>
      ${button('prev','ย้อนกลับ',icon('left'),'back',!pi&&!bi?'disabled':'')}
      ${button('next','ถัดไป',icon('right'),'forward',pi===pages.length-1&&bi===n-1?'disabled':'')}</div>
    </footer>`;
  }
  function picture(obj=art) {
    return button('zoom','ขยายภาพ',`<img alt="${esc(obj.alt)}" src="${deck.images[obj.image]}"><span class="loupe">${icon('zoom')}</span>`,'picture');
  }
  function cover() {
    return `<img class="photo" src="${deck.images[page.image]}" alt="${esc(page.alt)}">
      <div class="hero"><h1>${esc(page.title)}<i></i></h1>
      <h2>${esc(deck.title)}</h2><p>${esc(page.subtitle)}</p>
      ${button('next','เริ่มบทเรียน','เริ่มบทเรียน '+icon('right'),'primary')}</div>`;
  }
  function divider() {
    const lab = isLab(page), list = art.map || (lab ? deck.labs : deck.theory);
    const here = lab ? page.lab - deck.firstLab : page.topic - 1;
    const media = art.gallery ? `<div class="gallery">${art.gallery.map(picture).join('')}</div>` :
      art.image ? picture() : '';
    return `<div class="map">
      <h2>${icon(lab?'lab':'book')}${lab?'ภาคปฏิบัติการ':'เส้นทางบทเรียน'}</h2>
      <ol>${list.map((text,i)=>`<li class="${here===i?'current':''}" ${here===i?'aria-current="step"':''}>
        <b>${lab?'LAB '+(deck.firstLab+i):pad(i+1)}</b><span>${esc(text)}</span>${here===i?icon('left'):''}</li>`).join('')}</ol>
    </div><div class="chapter ${art.agenda?'with-list':''}"><h1>${esc(art.title)}</h1><p>${esc(art.subtitle)}</p>
      ${media}${art.agenda ? pointList(art.agenda) : ''}${art.snippet ? terminal(art) : ''}
      ${art.catchup?`<div class="catchup"><b>${esc(art.catchup[0])}</b><code>${esc(art.catchup[1])}</code></div>`:''}</div>`;
  }
  function commands() {
    return `<h1>${esc(page.title)}</h1>
      <table class="${page.rows.some(r=>r[0].length>22)?'wide':''}"><colgroup><col><col><col><col></colgroup>
        <thead><tr><th aria-label="ลำดับ"></th><th>รูปแบบคำสั่ง</th><th>หน้าที่</th><th>ผลและเงื่อนไข</th></tr></thead>
        <tbody>${page.rows.map(([syntax,action,effect,tone],i)=>
          `<tr class="${tone==='warning'?'caution':''}"><td><b>${pad(i+1)}</b></td>
          <td><code>${esc(syntax)}</code></td><td>${tone==='warning'?icon('warning'):''}${esc(action)}</td><td>${esc(effect)}</td></tr>`).join('')}
        </tbody></table>`;
  }
  function figure() {
    return `${picture()}
      <div class="captions">${page.captions.map(([cmd,what])=>`<p><code>${esc(cmd)}</code>${esc(what)}</p>`).join('')}</div>`;
  }

  // Each pre preserves the original text, including spaces and tabs.
  function lines(t, highlight, focus, plain) {
    return t.split('\n').map(line => {
      let s = esc(line);
      for (const term of focus) s = s.replace(esc(term), `<mark>${esc(term)}</mark>`);
      if (plain || line.startsWith('$ ')) return `<span class="input">${s}</span>`;
      if (highlight) s = s.replace(new RegExp(`(${page.hash.slice(0,2)})(/?)(${page.hash.slice(2)})`, "g"), '<mark>$1</mark>$2<em>$3</em>');
      return line.startsWith('ERROR:') ? `<span class="error">${s}</span>` : s;
    }).join('\n');
  }
  function terminal(item, history=false, highlight=false) {
    const example = item.practice;
    const source = example || item;
    const text = example && item.asking ? example.prompts : source.code || source.text;
    const rows = [item.before, ...text.split('\n'), item.after].filter(s=>s!=null);
    const cols = Math.max(...rows.map(row=>row.replace(/\t/g,'    ').length));
    const table = /^Path\s{2,}/m.test(text);
    const focus = source.focus || (beat.kind==='resources' ? ['--help','targets [targets ...]'] : []);
    const cut = source.excerpt && !item.asking;
    const extra = s => s ? `<code class="input">$ ${esc(s)}</code>` : '';
    let body;
    if (example) {
      // Exercises alternate prompts and recorded results. Only prompts are copyable commands.
      body = `<div class="sequence exercise" tabindex="0">${rows.map(line=>{
        const tag = line.startsWith('$ ') ? 'kbd' : 'samp';
        return `<${tag}>${lines(line,false,focus,false)}</${tag}>`;
      }).join('\n')}</div>`;
    } else {
      body = `<pre tabindex="0" class="${item.diagramOutput?'dag-output':''}">${lines(text,highlight,focus,item.snippet)}</pre>`;
      if (item.before || item.after) body = `<div class="sequence">${extra(item.before)}${body}${extra(item.after)}</div>`;
    }
    return `<div class="terminal" style="--cols:${cols};--rows:${rows.length}" ${item.snippet?'data-plain':''}><div class="termbar">
      <span>${icon('terminal')}<b>${esc(example?.label || item.path || page.path || 'devtools')}</b>
      ${cut?`<small class="excerpt" title="แสดงเฉพาะบรรทัดสำคัญ">… ${beat.kind==='compare'?'ตัดบางส่วน':'แสดงเฉพาะบรรทัดสำคัญ'}</small>`:''}</span>
      ${history?button('log','คำสั่งถึงจังหวะนี้',icon('history')+'ประวัติ'):''}
      ${button('copy','คัดลอกคำสั่ง',icon('copy')+'คัดลอกคำสั่ง','copy')}
      </div>${table?'<div class="term-table">':''}${body}${table?'</div>':''}</div>`;
  }
  const access = {
    card:['down','อ่านบัตรรับฝาก'], cache:['down','ตรวจไฟล์'], lock:['down','อ่าน dvc.lock'], check:['down','ตรวจบัตรรับฝาก'],
    r:['down','อ่าน'], w:['up','เขียน'], rw:['both','อ่านและเขียน'],
    blocked:['stop','อ่าน · ไม่เขียนทับ'], move:['down','ย้ายออก'], '-':['','']
  };
  function token(key) {
    const [kind,version] = key.split(':');
    const shape = kind==='ticket'
      ? '<path d="M4 10H76V22a8 8 0 0 0 0 16v12H4V38a8 8 0 0 0 0-16Z"/><path class="seam" d="M54 11v38"/>'
      : '<path class="handle" d="M28 15V9q0-5 5-5h14q5 0 5 5v6M20 52v4m40-4v4"/><rect x="8" y="14" width="64" height="38" rx="7"/><path class="seam" d="M18 15v36m42-36v36"/>';
    return `<span class="object ${kind}" data-object="${key}" aria-label="${kind==='ticket'?'บัตรรับฝาก':'ข้อมูล'} รุ่น ${version}">
      <svg viewBox="0 0 80 60" aria-hidden="true">${shape}</svg><b>${version}</b></span>`;
  }
  function place(index) {
    const state = beat.locations[index], io = beat.io[index];
    const [arrow, act] = access[io];
    const {theme, symbol, label, states} = page.panels[index];
    const value = states[state];
    const {file,stat,number,title,items=[]} = Array.isArray(value) ?
      {file:value[0],stat:value[1],number:value[2],title:value[3]} : value;
    const line = (dir) => `<i class="wire ${dir}"></i>`;
    const wires = {down:line('read'),up:line('write'),both:line('read')+line('write'),stop:line('read')};
    return `<div class="loc ${theme} ${act?'active':''} ${state}">
      <div class="loc-head">${icon(symbol)}${esc(title || label)}</div>
      <div class="loc-body ${items.length?'loaded':''}">
        ${items.length?`<div class="objects">${items.map(token).join('')}</div>`:''}
        <div><code>${esc(file)}</code>
        <p>${number!=null?`<strong>${esc(number)}</strong>`:state==='saved'?icon('check'):''}${esc(stat)}</p></div></div>
      <div class="flow">${act?`${wires[arrow]}<b>${icon(arrow)}${act}</b>`:'<span>ไม่เกี่ยวข้อง</span>'}</div>
    </div>`;
  }
  // A move is only a transition into an already complete destination state.
  function positions() {
    for (const el of stage.querySelectorAll(".object")) el.getAnimations().forEach(a=>a.finish());
    const origin = stage.getBoundingClientRect(), scale = origin.width / stage.offsetWidth;
    const rect = el => {
      const r = el.getBoundingClientRect();
      return [(r.x-origin.x+r.width/2)/scale,(r.y-origin.y+r.height/2)/scale];
    };
    return [...stage.querySelectorAll('.loc')].map(loc =>
      new Map([...loc.querySelectorAll('.object')].map(el=>[el.dataset.object,rect(el)])));
  }
  function animateTransfers(before) {
    const after = positions(), arrivals = new Map();
    for (const [src,dst,key] of beat.moves) {
      const el = stage.querySelectorAll('.loc')[dst-1].querySelector(`[data-object="${key}"]`);
      const start = before[src-1].get(key);
      const [x,y] = start || after[src-1].get(key), [u,v] = after[dst-1].get(key);
      const delay = start ? 0 : arrivals.get(src+key);
      arrivals.set(dst+key,delay+780);
      const dx = x-u, dy = y-v;
      el.style.zIndex = 3;
      const flight = el.animate([
        {transform:`translate(${dx}px,${dy}px)`,opacity:delay?0:1},
        {transform:`translate(${dx*.5}px,${dy*.5-44}px) scale(1.2) rotate(-7deg)`,opacity:1},
        {transform:'none'}
      ], {duration:780,delay,fill:'backwards',easing:'cubic-bezier(.3,.05,.22,1)'});
      flight.onfinish = () => el.style.removeProperty('z-index');
    }
  }
  function walk() {
    const group = [...new Set(page.beats.filter(s=>s.kind==='walk').map(s=>s.phase))];
    return `<div class="walk-top"><h1>${esc(beat.title)}</h1>
      <nav class="phases" aria-label="ขั้นตอนตัวอย่าง">${group.map(phase=>{
        const i = page.beats.findIndex(s=>s.phase===phase), current = phase===beat.phase;
        return jump(i,phase,esc(phase),current?'selected':'');
      }).join('')}</nav></div>
      <p class="explain">${esc(beat.note)}</p>
      ${page.nodes?rail(page.nodes,beat.head):''}
      <div class="places" style="--count:${page.panels.length}">${page.panels.map((_,i)=>place(i)).join('')}</div>
      ${terminal(beat,true)}`;
  }
  function predict() {
    const reveal = beat.reveal, chosen = guesses.get(pi);
    const code = reveal?page.text:page.text.split('\n').filter(l=>l.startsWith('$ ')).join('\n');
    const [heading, label, value] = page.stub;
    const info = page.hash && reveal ? `<mark>${value.slice(0,2)}</mark>${value.slice(2)}` : esc(value);
    return `<h1>${esc(page.title)}</h1><div class="experiment">
      <div class="sheet">
        <div class="stub"><div>${icon('ticket')}${esc(heading)} <code>${esc(page.file)}</code></div>
          <p>${esc(label)}</p><code>${info}</code></div>
        <div class="quiz">
        ${reveal?`<h2>${icon('check')}${esc(page.answer)}</h2><p>${esc(page.explanation)}</p>
          ${button('prev','กลับไปลองทาย',icon('left')+'ลองทายอีกครั้ง','retry')}`:
        `<p>${esc(page.question)}</p>
        <div class="choices">${page.choices.map((c,i)=>button('guess',c,`<i></i>${esc(c)}`,'option',`data-value="${i}" aria-pressed="${chosen===i}"`)).join('')}</div>
        ${button('next','เปิดเฉลย','เปิดเฉลย'+icon('right'),'primary')}`}
        </div>
      </div>
      <div class="trial">
        <h2>${icon('prompt')}${reveal?'ผลที่ได้':'ลองทายก่อนรัน'}</h2>
        ${terminal({...page,text:code},false,reveal && !!page.hash)}
        <div class="notes">${(reveal?page.solutionNotes:page.notes).map(([cmd,note])=>`<p><code>${esc(cmd)}</code>${esc(note)}</p>`).join('')}
        </div>
      </div></div>`;
  }

  const pointList = items => `<ol class="points">${items.map(s=>`<li>${esc(s)}</li>`).join('')}</ol>`;
  const heading = () => `<h1>${esc(page.title)}</h1>`;
  const links = items => items.map(([label,url]) =>
    `<a href="${esc(url)}" target="_blank" rel="noopener noreferrer">
      ${esc(label)}<span>${esc(url.replace(/^https?:\/\//,''))}</span>${icon('external')}</a>`).join('');
  function story() {
    const bars = beat.bars, hasPhoto = art.image && !bars;
    let visual = '';
    if (bars) {
      const max = Math.max(...bars.map(row=>row[1]));
      visual = `<div class="bars"><h2>${esc(beat.caption)}</h2>${bars.map(([label,v])=>`<div>
        <p>${esc(label)}<strong>${v} ${esc(beat.unit)}</strong></p><div class="track"><i style="width:${100*v/max}%"></i></div></div>`).join('')}</div>`;
    }
    return heading()+`<div class="story-body ${hasPhoto?'illustrated':''} ${bars?'measured':''}">
      ${hasPhoto?picture():visual}<div class="story-copy">
        ${beat.title?`<h2>${esc(beat.title)}</h2>`:''}
        <p>${esc(beat.note)}</p>${beat.points?pointList(beat.points):''}
        ${beat.run || beat.snippet?terminal(beat):''}</div></div>`;
  }
  function resources() {
    return heading()+`<h2>${esc(beat.title)}</h2>`+
      (beat.run?terminal(beat):`<div class="resources-list">${links(beat.links)}</div>`);
  }
  function years() {
    return heading()+`<div class="years">${page.events.map(([date,title,detail])=>
      `<article><strong>${esc(date)}</strong><div class="lineage"></div><h2>${esc(title)}</h2><p>${esc(detail)}</p></article>`).join('')}</div>
      <div class="references"><b>${esc(page.note)}</b><div>${links(page.links)}</div></div>`;
  }
  function rail(nodes, head) {
    return `<ol class="rail">${nodes.map((node,i)=>
      `<li ${head===i+1?'aria-current="step"':''}><i></i><code>${esc(node.hash||node.message)}</code>
      ${node.tag?`<b>${esc(node.tag)}</b>`:''}${head===i+1?'<strong>HEAD</strong>':''}</li>`).join('')}</ol>`;
  }
  function commits() {
    if (page.tracks) return heading()+page.tracks.map(t=>`<h2>${esc(t.title)}</h2>${rail(t.nodes,t.head)}`).join('')+
      (page.run?terminal(page):'');
    const nodes = beat.nodes || page.nodes;
    return `<h1>${esc(beat.title || page.title)}</h1><div class="timeline">${nodes.map((node,i)=>{
      if (i>=beat.count) return '<div></div>';
      const current = i+1===beat.head;
      return `<article ${current?'aria-current="step"':''}>
        <div class="pointers">${current?'<strong>HEAD</strong>':''}${node.tag?`<code>${esc(node.tag)}</code>`:''}</div>
        <div class="lineage"></div><code>${esc(node.hash||'')}</code><h2>${esc(node.message)}</h2>
        ${node.score?`<div class="score"><b>${esc(node.score)}</b><p>${esc(node.detail||'')}</p></div>`:''}</article>`;
    }).join('')}${page.image && beat.count<=page.nodes.length-2?picture():''}</div><p class="takeaway">${icon('branch')}${esc(beat.note||page.note||page.nodes[beat.head-1].message)}</p>`;
  }
  function matrix() {
    return `<h1>${esc(beat.title)}</h1><table class="matrix-table">
      <thead><tr>${beat.criteria.map(c=>`<th scope="col">${esc(c)}</th>`).join('')}</tr></thead>
      <tbody>${beat.rows.map(([name,...cells])=>`<tr><th scope="row">${esc(name)}</th>
        ${cells.map((ok,i)=>`<td><span>${esc(beat.criteria[i+1])}</span><b class="${ok?'yes':'no'}">
          ${icon(ok?'check':'close')}${ok?'ได้':'ไม่'}</b></td>`).join('')}</tr>`).join('')}</tbody>
      </table><p class="takeaway">${icon('branch')}${esc(beat.note)}</p>`;
  }
  function closing() {
    return `<h1>${esc(beat.title)}</h1><p>${esc(beat.note)}</p>
      <div class="next-week">${icon('right')}<b>${esc(beat.next)}</b><strong>${esc(beat.subject)}</strong></div>`;
  }
  function compare() {
    return heading()+`<div class="options">${page.options.map((o,i)=>`<article class="${o.verdict?'choice':''}">
      <h2><b>${o.verdict?icon(i?'check':'close')+esc(o.verdict):pad(i+1)}</b>${esc(o.title)}</h2>${o.command?`<code>${esc(o.command)}</code>`:''}
      ${pointList(o.points)}${o.run?terminal(o):''}${o.result?`<p>${esc(o.result)}</p>`:''}
      </article>`).join('')}</div>${page.note?`<p class="takeaway">${esc(page.note)}</p>`:''}`;
  }
  function files() {
    function listing(part,side,offset=0) {
      const label = part.caption ? `<p class="file-label">${part.excerpt?'… ':''}${esc(part.caption)}</p>` : '';
      const rows = part.lines.map((line,j)=>{
        const key = [side,offset+j+1].join('-');
        const pair = beat.matches.find(([a,b])=>a.join('-')===key || b.join('-')===key);
        const text = pair ? esc(line).replace(esc(pair[2]),`<mark>${esc(pair[2])}</mark>`) : esc(line);
        return `<div data-point="${key}" class="${offset?'continuation':'source-line'} ${pair?'paired':''}"><code>${text}</code></div>`;
      }).join('');
      return label + rows;
    }
    return heading()+`<div class="listings diagram">${page.files.map((file,i)=>
      `<article><h2>${icon('file')}${esc(file.title)}<span>${esc(file.author)}</span></h2>
      ${listing(file,i+1)}${file.continuation?listing(file.continuation,i+1,file.lines.length):''}</article>`).join('')}<svg class="routes" aria-hidden="true"></svg></div>
      <p class="takeaway">${icon('check')}${esc(beat.note)}</p>`;
  }

  const status = {run:['play','รัน'],skip:['skip','ข้าม'],cached:['history','หยิบผลเดิม'],
    fail:['stop','ล้มเหลว'],blocked:['stop','ไม่ได้รัน'],wait:['prompt','รอ']};
  const jobs = ['prepare','train','evaluate'];
  function edges() {
    const n = beat.status.length;
    const pairs = [['raw.csv','prepare'],['prepare.py','prepare'],['prepare','train.csv'],['prepare','test.csv']];
    if (n>=2) {
      pairs.push(['train.csv','train'],['train.py','train'],['train','model.joblib']);
      if (beat.params!==false) pairs.push(['k','train']);
    }
    if (n===3) pairs.push(['model.joblib','evaluate'],['test.csv','evaluate'],['evaluate.py','evaluate'],['evaluate','metrics.json']);
    return pairs;
  }
  function pipeline() {
    const n = beat.status.length, recorded = beat.run || beat.practice;
    const data = (name,pos) => `<div data-point="${name}" class="datum ${pos} ${beat.cause?.includes(name)?'changed':''}">
      ${icon(name==='k'?'pin':'file')}<code>${esc(name)}</code></div>`;
    const practice = beat.kind==='lab';
    return `<div class="pipe-heading">${practice?
      `<h1>${esc(beat.title)}</h1><span class="role">${icon('lab')}คุณคือ${esc(beat.role)}</span>`:
      heading()+'<b>'+esc(beat.title)+'</b>'}</div>
      <p class="explain">${practice?taskLabel()+' · ':''}${esc(beat.asking?beat.question:beat.answer||beat.note)}
        ${beat.asking?button('next','เปิดผล','เปิดผล'+icon('right'),'primary'):''}</p>
      <div class="diagram dag stages-${n} ${recorded?'with-run':''}">
      ${beat.aside?`<aside><b>${esc(beat.aside[0])}</b><p>${esc(beat.aside[1])}</p></aside>`:''}
      ${data('raw.csv','raw')}${data('train.csv','training')}${data('test.csv','testing')}
      ${n>=2?data('model.joblib','model'):''}${n===3?data('metrics.json','metrics'):''}
      ${beat.status.map((state,i)=>{
        const job=jobs[i], [symbol,label]=status[state];
        return `<div class="dependencies deps-${job}">${data(job+'.py','script')}
          ${job==='train' && beat.params!==false?data('k','param'):''}</div>
          <article class="job ${job} ${state}" data-point="${job}"><h2>${job}</h2><b>${icon(symbol)}${label}</b></article>`;
      }).join('')}<svg class="routes" aria-hidden="true"></svg></div>
      ${recorded?terminal(beat):`<div class="legend"><i></i> เส้นทางปกติ <i></i> ${beat.status.includes('cached')?'ผลที่นำกลับมาใช้':'สาเหตุที่ต้องทำใหม่'}</div>`}
      ${beat.result?`<p class="takeaway">${icon('check')}${esc(beat.result)}</p>`:''}`;
  }

  // Anchor connectors to the rendered cards so the same graph can stack on phones.
  function drawConnections() {
    const box=stage.querySelector('.diagram');
    if (!box) return;
    const svg=box.querySelector('.routes'), bounds=box.getBoundingClientRect();
    const scale=bounds.width/box.offsetWidth;
    function anchor(id) {
      const r=box.querySelector(`[data-point="${id}"]`).getBoundingClientRect();
      const l=(r.left-bounds.left)/scale,t=(r.top-bounds.top)/scale;
      const w=r.width/scale,h=r.height/scale;
      return {l,t,r:l+w,b:t+h,x:l+w/2,y:t+h/2};
    }
    const phone=mobile.matches;
    const path = (d, strong, key, arrow=true) =>
      `<path data-edge="${key}" d="${d}" class="${strong?'cause':''}" marker-end="url(#${arrow?(strong?'hot':'tip'):'dot'})" ${arrow?'':'marker-start="url(#dot)"'}/>`;
    let routes = '';
    if (beat.kind==='files') {
      for (const [first,second] of beat.matches) {
        const [a,b] = first[0]<=second[0] ? [first,second] : [second,first];
        const u=anchor(a.join('-')),v=anchor(b.join('-'));
        const same=a[0]===b[0] || phone;
        const mid=same ? u.r+(phone?10:26) : (u.r+v.l)/2;
        routes += path(`M${u.r},${u.y} H${mid} V${v.y} H${same?v.r:v.l}`,true,`${a}-${b}`,false);
      }
    } else {
      for (const [from,to] of edges()) {
        const a=anchor(from),b=anchor(to),key=jobs.includes(from)?to:from;
        let d;
        if (phone) {
          if (to==='test.csv') d=`M${a.r},${a.y} H${b.x} V${b.t}`;
          else if (from==='test.csv') d=`M${a.x},${a.b} V${b.y} H${b.r}`;
          else if (from.endsWith('.py') || from==='k') d=`M${a.r},${a.y} H${b.l}`;
          else d=`M${a.x},${a.b} V${b.t}`;
        } else if (to==='test.csv') d=`M${a.x},${a.b} V${b.y} H${b.l}`;
        else if (from==='test.csv') d=`M${a.r},${a.y} H${b.x} V${b.b}`;
        else if (from.endsWith('.py') || from==='k') {
          const x = Math.max(b.l+20,Math.min(b.r-20,a.x));
          d=`M${a.x},${a.b} L${x},${b.t}`;
        } else d=`M${a.r},${a.y} H${b.l}`;
        routes += path(d,beat.cause?.includes(key),key);
      }
    }
    svg.innerHTML=`<defs>${['tip','hot','dot'].map((id,i)=>`<marker id="${id}" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" refX="${i===2?7:13}" refY="7" orient="auto">
      ${i===2?'<circle cx="7" cy="7" r="5" fill="#b54c0e"/>':`<path d="M0 0L14 7L0 14Z" fill="${i?'#b54c0e':'#526f80'}"/>`}</marker>`).join('')}</defs>${routes}`;
  }

  const taskLabel = () => beat.asking?'ลองทายก่อนรัน':beat.reveal?'ผลที่ได้':esc(beat.label || 'สิ่งที่ต้องทำ');
  function lab() {
    if (beat.status) return pipeline();
    const q = beat.asking;
    return `<div class="instructions"><h1>${esc(beat.title)}</h1><p class="role">${icon('lab')}คุณคือ${esc(beat.role)}</p>
      <div class="task"><b>${taskLabel()}</b>
        <p>${esc(q?beat.question:beat.answer||beat.note)}</p>
        ${q?button('next','เปิดผล','เปิดผล'+icon('right'),'primary'):beat.reveal?
          button('prev','ลองทายอีกครั้ง',icon('left')+'ลองทายอีกครั้ง','retry'):''}</div></div>
        ${terminal(beat)}`;
  }
  function decision() {
    return heading()+`<div class="decisions">${page.rows.map(([when,cmd],i)=>
      `<div><b>${pad(i+1)}</b><p>${esc(when)}</p>${icon('right')}<code>${esc(cmd)}</code></div>`).join('')}</div>`;
  }
  function quiz() {
    return heading()+`<div class="questions">${page.items.map(({question,answer},i)=>
      `<div class="${i<beat.shown?'answered':''}"><b>${pad(i+1)}</b><p>${esc(question)}</p>
      ${i<beat.shown?`<strong>${icon('check')}${esc(answer)}</strong>`:
        i===beat.shown?button('next','เปิดเฉลยข้อ '+(i+1),'เปิดเฉลย'+icon('right'),'primary'):'<i></i>'}</div>`).join('')}</div>`;
  }
  function labmap() {
    return heading()+`<div class="backlinks">${page.targets.map(([p,s,title],i)=>
      link(p,s,`<b>LAB ${deck.firstLab+i}</b><strong>${esc(deck.labs[i])}</strong>${icon('book')}<span>${esc(title)}</span><small>หน้า ${pad(p)}</small>${icon('right')}`)
      ).join('')}</div>`;
  }

  function fit() {
    if (mobile.matches) {
      stage.style.removeProperty('transform');
      return;
    }
    const scale = Math.min(viewport.clientWidth / 1600, viewport.clientHeight / 900);
    stage.style.transform = `scale(${scale})`;
  }
  function updateHint() {
    hint.innerHTML = `<div>${icon('bulb')}<p>${esc(beat.hint)}</p>
      ${button('hint','ปิดคำใบ้',icon('close'))}</div>`;
    stage.querySelector('[data-act="hint"]').setAttribute('aria-pressed',!hint.hidden);
    fit();
  }
  function render(animate=false) {
    const prev = page, oldStep = bi;
    const [,p,s] = location.hash.match(/^#(\d+)(?:\.(\d+))?$/) || [];
    pi = Math.max(0,Math.min(pages.length-1,(+p||1)-1));
    page = pages[pi];
    bi = Math.max(0,Math.min(page.beats.length-1,(+s||1)-1));
    beat = page.beats[bi];
    if (beat.asking && beat.status) beat = {...beat, status:beat.status.map(()=>'wait'), cause:[]};
    art = beat.image || (beat.kind==='divider' && page.type!=='divider') ? beat : page;
    const address = `#${pi+1}.${bi+1}`;
    if (address!==location.hash) history.replaceState(null,'',address);
    if (popup.open) popup.close();
    const motion = animate && !reduced.matches && !!Element.prototype.animate;
    const before = motion && prev===page && bi===oldStep+1 && beat.moves?.length ? positions() : null;
    stage.className = beat.kind + (isLab(page)?' practical':'') +
      (beat.kind==='lab' && beat.status?' pipeline':'') +
      (beat.kind==='walk' && page.nodes?' has-rail':'') +
      (beat.kind==='lab' && beat.text?.split('\n').length>13?' tall':'');
    const content = {cover,divider,commands,matrix,closing,walk,figure,predict,story,resources,history:years,commits,compare,files,pipeline,lab,decision,quiz,labmap}[beat.kind]();
    stage.innerHTML = header()+`<section>${content}</section>`+footer();
    document.title = `Week ${week()} · ${beat.title || page.title} · ${address}`;
    updateHint();
    window.scrollTo(0,0);
    drawConnections();
    if (before) animateTransfers(before);
    if (motion) {
      const targets = stage.querySelectorAll(beat.kind==='walk'?'.flow b, .input':'h1');
      for (const target of targets) target.animate([{transform:'translateY(5px)'},{transform:'translateY(0)'}],{duration:170,easing:'ease-out'});
    }
  }
  function go(p, s) {
    if (!pages[p] || !pages[p].beats[s]) return;
    const dest = `#${p+1}.${s+1}`;
    if (location.hash!==dest) {
      history.pushState(null,'',dest);
      render(true);
    } else if (popup.open) popup.close();
  }
  function move(dir) {
    if (page.beats[bi+dir]) go(pi,bi+dir);
    else if (dir===1) go(pi+1,0);
    else if (pi) go(pi-1,pages[pi-1].beats.length-1);
  }
  popup.addEventListener('close',()=>{if (!popup.open) popup.replaceChildren();});
  function showDialog(cls, title, body) {
    popup.className = cls;
    popup.innerHTML = `<div class="dialog-head"><h2 id="dialog-title">${esc(title)}</h2>
      ${button('close','ปิด (Esc)',icon('close'))}</div>${body}`;
    popup.showModal();
    popup.scrollTop=0;
  }
  function showToc() {
    let last = '';
    const list = pages.map((p,i)=>{
      const part = isLab(p)?'ปฏิบัติการ':'ทฤษฎี';
      const heading = last!==part?`<h3>${part}</h3>`:'';
      last = part;
      const name = (p.lab?`LAB ${p.lab} · `:'')+p.title;
      return heading+link(i+1,1,`<b>${pad(i+1)}</b>${esc(name)}<span>${p.beats.length} จังหวะ</span>`,i===pi?'current':'');
    }).join('');
    showDialog('toc',`สารบัญ · WEEK ${week()}`,`<nav>${list}</nav>
      <p>คลิก &nbsp; → &nbsp; Space &nbsp; Page Down &nbsp; เดินหน้า<br>
      ← &nbsp; Page Up &nbsp; ย้อนกลับ &nbsp; · &nbsp; Home / End &nbsp; ไปหน้าแรก / สุดท้าย<br>
      O สารบัญ &nbsp; · &nbsp; H คำใบ้ &nbsp; · &nbsp; F เต็มจอ &nbsp; · &nbsp; Esc ปิด</p>`);
  }
  function showLog() {
    const log = page.beats.slice(0,bi+1).map((b,i)=> b.text ?
      `<article>${link(pi+1,i+1,`${pad(i+1)} &nbsp; ${esc(b.title)}`)}${terminal(b)}</article>`:'').join('');
    showDialog('log','คำสั่งถึงจังหวะนี้',log);
    popup.scrollTop=popup.scrollHeight;
  }
  async function copyCommands(btn) {
    const inputs = btn.closest('.terminal').querySelectorAll('.input');
    const text = [...inputs].map(el=>el.textContent.replace(/^\$ /,'')).join('\n');
    let ok = false;
    try { await navigator.clipboard.writeText(text); ok = true; } catch {
      const input = document.createElement('textarea');
      input.value = text;
      input.style.cssText='position:fixed;left:0;top:0;opacity:0';
      (popup.open?popup:document.body).append(input);
      input.select();
      try { ok = document.execCommand('copy'); } catch {}
      input.remove();
      btn.focus({preventScroll:true});
    }
    if (!ok) { window.prompt('คัดลอกคำสั่ง',text); return; }
    btn.innerHTML=icon('check')+'คัดลอกแล้ว';
    setTimeout(()=>{btn.innerHTML=icon('copy')+'คัดลอกคำสั่ง';},1400);
  }
  async function full() {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch {
      showDialog('toc','เปิดเต็มจอไม่ได้','<p>เบราว์เซอร์นี้ไม่อนุญาตให้เปิดเต็มจอ ลองใช้เมนูเต็มจอของเบราว์เซอร์</p>');
    }
  }
  const actions = {
    prev:()=>move(-1), next:()=>move(1), full, toc:showToc, log:showLog,
    hint:()=>{ hint.hidden=!hint.hidden; updateHint(); },
    zoom:btn=>{
      const img = btn?.querySelector('img') || stage.querySelector('.photo');
      showDialog('zoom','ขยายภาพ',img.outerHTML);
    },
    close:()=>popup.close(), copy:copyCommands,
    guess:btn=>{
      guesses.set(pi,+btn.dataset.value);
      for (const opt of stage.querySelectorAll('.option')) opt.setAttribute('aria-pressed',opt===btn);
    }
  };
  document.addEventListener('click',ev=>{
    const target = ev.target;
    const act = target.closest('[data-act]');
    if (act) {actions[act.dataset.act](act);return;}
    const link = target.closest('a[href^="#"]');
    if (link && !ev.ctrlKey && !ev.metaKey && !ev.shiftKey) {
      ev.preventDefault();
      const [p,s] = link.hash.slice(1).split('.').map(Number);
      go(p-1,s-1);
      return;
    }
    if (popup.open) {
      if (target===popup || popup.classList.contains('zoom')) popup.close();
      return;
    }
    if (target.closest('button,a,pre,code,.sequence,footer,nav,#hint,.quiz') || !getSelection().isCollapsed) return;
    if (target.closest('.cover') && !target.closest('.hero,header') &&
      (mobile.matches ? ev.clientY < stage.querySelector('.photo').getBoundingClientRect().bottom :
        ev.clientX > stage.getBoundingClientRect().left+stage.getBoundingClientRect().width*.55)) {
      actions.zoom();return;
    }
    if (stage.contains(target)) move(1);
  });
  document.addEventListener('keydown',ev=>{
    if (ev.altKey||ev.ctrlKey||ev.metaKey) return;
    const key = ev.key.toLowerCase();
    if (popup.open) {
      if (key==='o'&&popup.classList.contains('toc')) popup.close();
      return;
    }

    const fn = {arrowleft:actions.prev, pageup:actions.prev, arrowright:actions.next, pagedown:actions.next,
      ' ':actions.next,home:()=>go(0,0),end:()=>go(pages.length-1,pages.at(-1).beats.length-1),
      h:actions.hint,o:actions.toc,f:full,escape:()=>{if(!hint.hidden)actions.hint();}}[key];
    if (fn) {ev.preventDefault(); if (!ev.repeat || key.startsWith('arrow')) fn();}
  });
  window.addEventListener('hashchange',()=>render());
  window.addEventListener('resize',()=>{fit();drawConnections();});

  new ResizeObserver(fit).observe(viewport);
  render();
  document.fonts.ready.then(drawConnections);
})();

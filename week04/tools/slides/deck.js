'use strict';
(() => {
  const $ = id => document.getElementById(id);
  const slides = JSON.parse($('metadata').textContent);
  const labStart = slides.findIndex(slide => slide.part === 2);
  const frames = [...document.querySelectorAll('.frame')];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let pos = -1, mode = '', touch;
  const clamp = (n, min, max) => Math.min(max, Math.max(min, n));
  const hashOf = frame => '#' + frame.dataset.page + '.' + frame.dataset.step;
  function readLocation() {
    const values = /^#(\d+)(?:\.(\d+))?$/.exec(location.hash);
    const p = clamp(Number(values?.[1] ?? 1), 1, slides.length);
    const s = clamp(Number(values?.[2] ?? 1), 1, slides[p-1].count);
    return frames.findIndex(f => +f.dataset.page === p && +f.dataset.step === s);
  }

  // No animation is needed to reconstruct a step from its URL.
  function transitions(before, after) {
    if (!before || reduced.matches) return;
    const same = before.dataset.page === after.dataset.page;
    const old = new Map([...before.querySelectorAll('[data-part]')].map(e => [e.dataset.part, e]));
    for (const el of after.querySelectorAll('[data-part]')) {
      const {part, effect, delay} = el.dataset;
      if ((!same && effect !== 'reveal') || el.parentElement.closest('[data-part]')) continue;
      const prior = old.get(part);
      if (prior && (effect === 'reveal' || prior.isEqualNode(el))) continue;
      let ms = 225;
      let keys = [{opacity:0}, {opacity:1}];
      let easing = 'cubic-bezier(.2,.7,.25,1)';
      if (effect === 'fly' && prior) {
        // A file is carried along a low arc, slowly enough to follow with the eyes.
        const a = prior.firstElementChild.dataset, b = el.firstElementChild.dataset;
        const dx = a.x-b.x, dy = a.y-b.y, span = Math.hypot(dx,dy);
        if (!span) continue;
        keys = Array.from({length:11}, (_,i) => {
          const t = i/10, lift = Math.min(60,span*.12)*4*t*(1-t);
          return {transform:'translate('+dx*(1-t)+'px,'+(dy*(1-t)-lift)+'px)'};
        });
        ms = clamp(span*1.1,600,950);
        easing = 'ease-in-out';
      } else if (effect === 'type' || effect === 'wipe' || effect === 'wipe-left') {
        // type: a command appears letter by letter. wipe: an arrow or a line is drawn from its start.
        const letters = el.textContent.trim().length;
        const hidden = effect === 'wipe-left' ? 'inset(-20% -2% -20% 100%)' : 'inset(-20% 100% -20% -2%)';
        keys = [{clipPath:hidden},{clipPath:'inset(-20% -2% -20% -2%)'}];
        ms = effect === 'type' ? letters*24 : 420;
        easing = effect === 'type' ? 'steps('+letters+')' : 'ease-in-out';
      } else if (effect === 'move' && prior) {
        const a = prior.firstElementChild.dataset, b = el.firstElementChild.dataset;
        const angle = Number(a.angle||0) - Number(b.angle||0);
        if (a.x===b.x && a.y===b.y && !angle) continue;
        const offset = 'translate('+a.x+'px,'+a.y+'px) rotate('+angle+'deg) translate(-'+b.x+'px,-'+b.y+'px)';
        keys = [{transform:offset},{transform:'none'}];
        ms = 325;
      } else if (effect === 'expression') {
        keys = [{opacity:.76}, {opacity:1}];
        ms = 125;
      } else if (effect === 'reveal') {
        keys[0] = {transform:'translateY(9px)',opacity:0};
        keys[1].transform='none';
        ms = 245;
      } else if (effect === 'pop') {
        keys[0].transform='translateY(-15px)';
        keys[1].transform='none';
      }
      el.animate(keys,{duration:ms,delay:+delay,fill:'backwards',easing});
    }
  }

  function go(index, interactive=true) {
    index=clamp(index,0,frames.length-1);
    const frame=frames[index], before=frames[pos];
    if (location.hash!==hashOf(frame)) {
      history[interactive ? 'pushState':'replaceState'](null,'',hashOf(frame));
    }
    if (index===pos) return;
    if (before) {
      before.getAnimations({subtree:true}).forEach(a => a.cancel());
      before.classList.remove('current');
    }
    frame.classList.add('current');
    pos=index;
    $('canvas').setAttribute('aria-label',frame.getAttribute('aria-label'));
    $('prev').disabled=pos===0;
    $('next').disabled=pos===frames.length-1;
    const {page,step}=frame.dataset;
    $('deck').dataset.coursePart=slides[page-1].part;
    showProgress(+page,+step);
    if(page!==before?.dataset.page) hintText($('about'),slides[page-1].about);
    showGuide(slides[page-1],+step);
    if (interactive && !mode) transitions(before,frame);
    if (mode) updatePanel();
  }
  function hintText(node,text) {
    // Chrome would break the line inside this word.
    text=text.replace(/รูปแบบ/g,'รูป\u2060แบบ');
    node.replaceChildren(...text.split('`').map((piece,i)=>{
      if(i%2===0) return piece;
      const code=document.createElement('code');
      code.textContent=piece;
      return code;
    }));
  }
  function showGuide({count,guide},step) {
    $('hintStep').hidden=count===1;
    $('hintStep').textContent=count===1?'':'ขั้น '+step+'/'+count;
    hintText($('guide'),guide[step-1]);
  }
  function toggleHint() {
    const deck=$('deck'), from=deck.getBoundingClientRect();
    deck.getAnimations().forEach(a=>a.cancel());
    const open=deck.classList.toggle('hinting');
    $('hintButton').setAttribute('aria-expanded',open);
    if(reduced.matches) return;
    // Lay out the SVG only once, then move the entire stage from its previous bounds.
    const to=deck.getBoundingClientRect();
    const start='translateY('+(from.top-to.top)+'px) scale('+from.width/to.width+')';
    deck.animate({transform:[start,'none'],overflow:['visible','visible']},{duration:160,easing:'ease-out'});
  }
  // The bar is full when the last step of the last page is shown. The marks are where a section starts.
  function showProgress(page,step) {
    const bar=$('progress');
    const fraction=(page-1+step/slides[page-1].count)/slides.length;
    bar.style.setProperty('--remaining',(1-fraction)*100+'%');
    bar.setAttribute('aria-valuenow',page);
    bar.setAttribute('aria-valuetext','หน้า '+page+' จาก '+slides.length);
  }
  function buildProgress() {
    const bar=$('progress');
    bar.setAttribute('aria-valuemax',slides.length);
    bar.style.setProperty('--split',labStart/slides.length*100+'%');
    slides.forEach((slide,i)=>{
      if(!i || (!slide.section && i!==labStart)) return;
      const mark=document.createElement('b');
      if(i===labStart) mark.className='boundary';
      mark.style.left=i/slides.length*100+'%';
      bar.append(mark);
    });
  }
  function buildIndex() {
    const columns=[...$('index').querySelectorAll('section')];
    columns.forEach(column=>{
      const start=slides.findIndex(s=>s.part===+column.dataset.coursePart);
      const end=slides.findLastIndex(s=>s.part===+column.dataset.coursePart);
      column.querySelector('h2 span').textContent='หน้า '+(start+1)+'–'+(end+1);
    });
    let first=0;
    slides.forEach((slide,i)=>{
      const list=columns[slide.part===2?1:0].querySelector('.entries');
      if(slide.section) {
        const head=document.createElement('div');
        head.className='section';
        head.textContent=slide.section;
        list.append(head);
      }
      const row=document.createElement('div');
      row.className='entry';
      const label=document.createElement('button');
      const number=document.createElement('b');
      number.textContent=String(i+1).padStart(2,'0');
      label.append(number,slide.title);
      label.dataset.pos=first;
      row.append(label);
      const steps=document.createElement('div');
      steps.className='steps';
      for(let step=1;step<=slide.count;step++) {
        const b=document.createElement('button');
        b.textContent=step;
        b.className='step';
        b.dataset.pos=first++;
        b.setAttribute('aria-label','หน้า '+(i+1)+' ขั้น '+step);
        steps.append(b);
      }
      row.append(steps);
      list.append(row);
    });
  }
  function updatePanel() {
    const page=+frames[pos].dataset.page;
    const slide=slides[page-1];
    const notes=mode==='notes';
    $('notes').hidden=!notes;
    $('index').hidden=notes;
    $('speaker').hidden=notes;
    $('label').textContent=notes ? 'บันทึกผู้สอน · '+String(page).padStart(2,'0') : 'สารบัญ · หน้า '+page+' จาก '+slides.length;
    if (notes) {
      $('subject').textContent=slide.title;
      $('question').textContent=slide.question;
      $('answer').textContent=slide.answer;
      $('notes').scrollTop=0;
    } else {
      [...$('index').querySelectorAll('.entry')].forEach((el,i)=>el.classList.toggle('active',i===page-1));
      for (const b of $('index').querySelectorAll('.step')) {
        if (+b.dataset.pos===pos) b.setAttribute('aria-current','step');
        else b.removeAttribute('aria-current');
      }
      // Only scroll the selected column. The hidden hint extends below #deck.
      const active=$('index').querySelector('.active'), list=active.parentElement;
      const row=active.getBoundingClientRect(), bounds=list.getBoundingClientRect();
      list.scrollTop+=row.top-bounds.top+(row.height-bounds.height)/2;
    }
  }
  function panel(next) {
    mode=mode===next?'':next;
    $('overlay').hidden=!mode;
    $('buttons').inert=!!mode;
    $('canvas').inert=!!mode;
    if(mode) {
      updatePanel();
      $('close').focus({preventScroll:true});
    } else document.activeElement?.blur();
  }
  async function fullscreen() {
    if (document.fullscreenElement) await document.exitFullscreen();
    else await document.documentElement.requestFullscreen();
  }
  $('index').onclick=e=>{
    const node=e.target.closest('[data-pos]');
    if (!node) return;
    go(+node.dataset.pos);
    panel('');
  };
  $('prev').onclick=()=>go(pos-1);
  $('hintButton').onclick=toggleHint;
  $('next').onclick=()=>go(pos+1);
  $('menu').onclick=()=>panel('index');
  $('speaker').onclick=()=>panel('notes');
  $('full').onclick=fullscreen;
  $('close').onclick=()=>panel('');
  $('overlay').onclick=e=>{if(e.target===$('overlay'))panel('')};
  window.addEventListener('hashchange',()=>{panel('');go(readLocation(),false)});
  window.addEventListener('keydown',e=>{
    if(e.altKey||e.ctrlKey||e.metaKey) return;
    // The letter keys also work while the keyboard is set to Thai.
    switch(/^Key/.test(e.code) ? e.code[3].toLowerCase() : e.key.toLowerCase()) {
      case 'h': if(!e.repeat&&!mode)toggleHint(); break;
      case 'o': if(!e.repeat)panel('index'); break;
      case 'n': if(!e.repeat)panel('notes'); break;
      case 'f': if(!e.repeat)fullscreen(); break;
      case 'escape': panel(''); break;
      case 'home': go(0); break;
      case 'end': go(frames.length-1); break;
      // A presentation remote sends Page Up and Page Down.
      case 'arrowleft': case 'pageup': go(pos-1); break;
      case 'arrowright': case 'pagedown': case ' ': go(pos+1); break;
      default: return;
    }
    e.preventDefault();
  });
  // A click on the slide goes on, as in PowerPoint. Links and selecting a command still work.
  $('canvas').addEventListener('click',e=>{
    if(!e.target.closest('a') && !getSelection().toString()) go(pos+1);
  });
  $('canvas').addEventListener('touchstart',e=>{touch=e.touches.length===1?e.touches[0]:null},{passive:true});
  $('canvas').addEventListener('touchend',e=>{
    if(!touch)return;
    const dx=e.changedTouches[0].clientX-touch.clientX,dy=e.changedTouches[0].clientY-touch.clientY;
    if(Math.abs(dx)>45 && Math.abs(dx)>Math.abs(dy)*1.5)go(pos+(dx<0?1:-1));
    touch=null;
  });
  buildProgress();
  buildIndex();
  go(readLocation(),false);
})();

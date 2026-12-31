'use strict';
(() => {
  const $ = id => document.getElementById(id);
  const slides = JSON.parse($('metadata').textContent);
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
      if (effect === 'move' && prior) {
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
      el.animate(keys,{duration:ms,delay:+delay,fill:'backwards',easing:'cubic-bezier(.2,.7,.25,1)'});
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
    showProgress(+frame.dataset.page,+frame.dataset.step);
    if (interactive && !mode) transitions(before,frame);
    if (mode) updatePanel();
  }
  // The bar is full when the last step of the last page is shown. The marks are where a section starts.
  function showProgress(page,step) {
    const bar=$('progress');
    bar.firstElementChild.style.width=(page-1+step/slides[page-1].count)/slides.length*100+'%';
    bar.setAttribute('aria-valuenow',page);
    bar.setAttribute('aria-valuetext','หน้า '+page+' จาก '+slides.length);
  }
  function buildProgress() {
    $('progress').setAttribute('aria-valuemax',slides.length);
    slides.forEach((slide,i)=>{
      if(!slide.section||!i) return;
      const mark=document.createElement('b');
      mark.style.left=i/slides.length*100+'%';
      $('progress').append(mark);
    });
  }
  function buildIndex() {
    let first=0;
    slides.forEach((slide,i)=>{
      if(slide.section) {
        const head=document.createElement('div');
        head.className='section';
        head.textContent=slide.section;
        $('index').append(head);
      }
      const row=document.createElement('div');
      row.className='entry';
      const label=document.createElement('button');
      const number=document.createElement('b');
      number.textContent=String(i+1).padStart(2,'0');
      label.append(number,slide.title);
      label.dataset.pos=first;
      row.append(label);
      for(let step=1;step<=slide.count;step++) {
        const b=document.createElement('button');
        b.textContent=step;
        b.className='step';
        b.dataset.pos=first++;
        b.setAttribute('aria-label','หน้า '+(i+1)+' ขั้น '+step);
        row.append(b);
      }
      $('index').append(row);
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
      $('index').querySelector('.active').scrollIntoView({block:'nearest'});
    }
  }
  function panel(next) {
    mode=mode===next?'':next;
    $('overlay').hidden=!mode;
    $('buttons').inert=!!mode;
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
  $('next').onclick=()=>go(pos+1);
  $('menu').onclick=()=>panel('index');
  $('speaker').onclick=()=>panel('notes');
  $('full').onclick=fullscreen;
  $('close').onclick=()=>panel('');
  $('overlay').onclick=e=>{if(e.target===$('overlay'))panel('')};
  window.addEventListener('hashchange',()=>{panel('');go(readLocation(),false)});
  window.addEventListener('keydown',e=>{
    if(e.altKey||e.ctrlKey||e.metaKey) return;
    switch(e.key.toLowerCase()) {
      case 'o': if(!e.repeat)panel('index'); break;
      case 'n': if(!e.repeat)panel('notes'); break;
      case 'f': if(!e.repeat)fullscreen(); break;
      case 'escape': panel(''); break;
      case 'home': go(0); break;
      case 'end': go(frames.length-1); break;
      case 'arrowleft': go(pos-1); break;
      case 'arrowright': case ' ': go(pos+1); break;
      default: return;
    }
    e.preventDefault();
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

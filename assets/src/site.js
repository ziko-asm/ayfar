(function(){
  var root = document.documentElement, body = document.body;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = matchMedia('(hover:hover) and (pointer:fine)').matches;
  function store(k, v){ try{ if(v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); }catch(e){ return null; } }
  /* thousands with dots, like toLocaleString('az'), without loading Intl (its first call took 45-80 ms on a phone) */
  function money(n){ return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }
  /* Sections and project cards below the first screen use content-visibility, so their real height is known
     only once they come near the screen: a jump to "#about" or to a project lands a little off. After such a
     jump, keep the target at the top for a moment while the page settles; any touch, wheel or key stops it. */
  function settle(el){
    var n = 0, stop = false, off = parseFloat(getComputedStyle(el).scrollMarginTop) || 0;
    var cancel = function(){ stop = true; };
    ['wheel', 'touchstart', 'pointerdown', 'keydown'].forEach(function(ev){ addEventListener(ev, cancel, {passive:true, once:true}); });
    (function tick(){
      if(stop || ++n > 12) return;
      var d = el.getBoundingClientRect().top - off;
      if(Math.abs(d) > 2) scrollBy(0, d);
      setTimeout(tick, 100);
    })();
  }
  /* "Pause animations" in the footer: CSS animations stop through html.still, the canvases and timers check still() */
  function still(){ return root.classList.contains('still'); }
  window.AYFAR = {reduce:reduce, fine:fine, store:store, money:money, settle:settle, still:still};

  /* ---------- links to a section of this page ---------- */
  function hashTarget(hash){ try{ return hash && hash.length > 1 ? document.getElementById(decodeURIComponent(hash.slice(1))) : null; }catch(e){ return null; } }
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a[href*="#"]');
    if(!a || a.pathname !== location.pathname || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    var t = hashTarget(a.hash);
    if(t) setTimeout(function(){ settle(t); }, 0);
  });
  /* a fresh visit to "/#services" (not a reload or Back, where the browser restores the old scroll position) */
  addEventListener('load', function(){
    var nav = performance.getEntriesByType && performance.getEntriesByType('navigation')[0];
    if(nav && nav.type !== 'navigate') return;
    var t = hashTarget(location.hash); if(t) settle(t);
  });

  /* ---------- language ----------
     Every language has its own URL (/, /en/, /ru/), rendered on the server side by build.py,
     so search engines index all three. The switch is a plain link; here we only slide the pill
     to the chosen language while the page changes. */
  /* Back/Forward can restore this page from cache after the pill was moved to another language */
  var pageLang = root.getAttribute('data-lang');
  addEventListener('pageshow', function(e){ if(e.persisted) root.setAttribute('data-lang', pageLang); });
  document.querySelectorAll('.lang a[hreflang]').forEach(function(a){
    a.addEventListener('click', function(e){
      if(e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
      root.setAttribute('data-lang', a.getAttribute('hreflang'));
    });
  });

  /* SMIL animations (the train in the metro scene) ignore the CSS reduced-motion rule */
  function syncStill(){
    var on = still();
    document.querySelectorAll('svg').forEach(function(svg){ if(svg.pauseAnimations){ if(on || reduce) svg.pauseAnimations(); else svg.unpauseAnimations(); } });
    document.querySelectorAll('[data-still]').forEach(function(b){ b.setAttribute('aria-pressed', String(on)); });
  }
  syncStill();
  document.querySelectorAll('[data-still]').forEach(function(b){
    b.addEventListener('click', function(){ root.classList.toggle('still'); store('still', still() ? '1' : '0'); syncStill(); });
  });

  /* ---------- copyright year ---------- */
  document.querySelectorAll('[data-year]').forEach(function(e){ var y = new Date().getFullYear(); if(y > +e.textContent) e.textContent = y; });

  /* ---------- intro: start the hero animations ---------- */
  requestAnimationFrame(function(){ body.classList.add('ready'); });

  /* ---------- page transition curtain ---------- */
  var curtain = document.getElementById('curtain');
  if(curtain && !reduce){
    var arrived = false; try{ arrived = sessionStorage.getItem('curtain') === '1'; sessionStorage.removeItem('curtain'); }catch(e){}
    if(arrived){
      curtain.classList.add('enter');
      requestAnimationFrame(function(){ requestAnimationFrame(function(){ curtain.classList.add('leave'); }); });
      setTimeout(function(){ curtain.className = ''; }, 900);
    }
    document.addEventListener('click', function(e){
      var a = e.target.closest('a[data-nav]');
      if(!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
      // same page + #section: just scroll there, no curtain (the page never reloads, so the curtain would stay shut)
      if(a.hash && a.pathname === location.pathname) return;
      e.preventDefault();
      try{ sessionStorage.setItem('curtain','1'); }catch(err){}
      curtain.className = 'cover';
      setTimeout(function(){ location.href = a.href; }, 560);
    });
    addEventListener('pageshow', function(e){ if(e.persisted) curtain.className = ''; });
  }

  /* ---------- mobile menu ---------- */
  var mbtn = document.querySelector('.menu-btn'), hdrEl = document.getElementById('hdr');
  if(mbtn && hdrEl){
    var setMenu = function(open){
      hdrEl.classList.toggle('open', open); mbtn.setAttribute('aria-expanded', String(open));
    };
    mbtn.addEventListener('click', function(){ setMenu(mbtn.getAttribute('aria-expanded') !== 'true'); });
    document.querySelectorAll('.mnav a').forEach(function(a){ a.addEventListener('click', function(){ setMenu(false); }); });
    addEventListener('keydown', function(e){ if(e.key === 'Escape' && mbtn.getAttribute('aria-expanded') === 'true'){ setMenu(false); mbtn.focus(); } });
    document.addEventListener('click', function(e){ if(!hdrEl.contains(e.target)) setMenu(false); });
    addEventListener('resize', function(){ if(innerWidth > 760) setMenu(false); });
  }

  /* ---------- message dialog (Formspree) + photo zoom ---------- */
  function L3(az, en, ru){ var l = root.getAttribute('data-lang'); return l === 'en' ? en : l === 'ru' ? ru : az; }
  var dlg = document.getElementById('msgDlg'), form = document.getElementById('msgForm');
  if(dlg && form && dlg.showModal){
    var status = form.querySelector('.msg-status'), sendBtn = form.querySelector('button[type=submit]');
    var openDlg = function(){ status.textContent = ''; status.className = 'msg-status'; dlg.showModal(); var n = document.getElementById('msgName'); if(n) n.focus(); };
    document.querySelectorAll('[data-msg-open]').forEach(function(b){ b.addEventListener('click', function(){
      var h = document.getElementById('hdr'); if(h) h.classList.remove('open');
      var mb = document.querySelector('.menu-btn'); if(mb) mb.setAttribute('aria-expanded', 'false');
      openDlg();
    }); });
    dlg.querySelector('[data-msg-close]').addEventListener('click', function(){ dlg.close(); });
    dlg.addEventListener('click', function(e){ if(e.target === dlg) dlg.close(); });
    form.addEventListener('submit', function(e){
      e.preventDefault();
      if(!form.checkValidity()){ form.reportValidity(); return; }
      form.classList.add('busy'); sendBtn.disabled = true; status.textContent = '';
      var ctl = 'AbortController' in window ? new AbortController() : null, to = setTimeout(function(){ ctl && ctl.abort(); }, 20000);
      fetch(form.action, {method:'POST', body:new FormData(form), headers:{'Accept':'application/json'}, signal:ctl ? ctl.signal : undefined})
        .then(function(r){ if(!r.ok) throw new Error(r.status); return r.json(); })
        .then(function(){
          form.reset(); status.className = 'msg-status ok';
          status.textContent = L3('Göndərildi ✓ Tezliklə cavab yazacam.', 'Sent ✓ I will get back to you soon.', 'Отправлено ✓ Скоро отвечу.');
        })
        .catch(function(){
          status.className = 'msg-status err';
          status.textContent = L3('Göndərmək alınmadı. WhatsApp-a yazın: +994 77 217 23 58', 'Could not send. Message me on WhatsApp: +994 77 217 23 58', 'Не удалось отправить. Напишите в WhatsApp: +994 77 217 23 58');
        })
        .then(function(){ clearTimeout(to); form.classList.remove('busy'); sendBtn.disabled = false; });
    });
  } else {
    /* very old browsers without <dialog>: send people to WhatsApp instead */
    document.querySelectorAll('[data-msg-open]').forEach(function(b){ b.addEventListener('click', function(){ location.href = 'https://wa.me/994772172358'; }); });
  }
  var pdlg = document.getElementById('photoDlg');
  document.querySelectorAll('[data-zoom]').forEach(function(b){
    b.addEventListener('click', function(){
      if(!pdlg || !pdlg.showModal) return;
      var im = b.querySelector('img') || b, big = pdlg.querySelector('img');
      big.src = b.dataset.zoom; big.alt = im.alt; pdlg.showModal();
    });
  });
  if(pdlg){
    pdlg.addEventListener('click', function(){ pdlg.close(); });
  }

  /* ---------- deferred images: the hidden screenshots of a hero reel load after the page ---------- */
  addEventListener('load', function(){
    setTimeout(function(){
      document.querySelectorAll('img[data-srcset]').forEach(function(im){
        im.srcset = im.dataset.srcset; im.src = im.dataset.src;
        im.removeAttribute('data-srcset'); im.removeAttribute('data-src');
      });
    }, 300);
  });

  /* ---------- rotating words ---------- */
  document.querySelectorAll('.rot').forEach(function(el){
    var words = el.dataset.words.split('|'), wi = 0;
    if(reduce || words.length < 2) return;
    /* on a phone a long word wraps the line and a short one does not, so the page below jumped up and down with
       every change: give the line the height of its tallest word */
    var line = el.closest('p'), lastW = 0;
    var reserve = function(){
      if(!line || innerWidth === lastW) return;
      lastW = innerWidth;
      var now = el.textContent, h = 0;
      line.style.minHeight = '';
      words.forEach(function(w){ el.textContent = w; h = Math.max(h, line.offsetHeight); });
      el.textContent = now;
      line.style.minHeight = h + 'px';
    };
    if(document.fonts && document.fonts.ready) document.fonts.ready.then(function(){ lastW = 0; reserve(); }); else reserve();
    var rw; addEventListener('resize', function(){ clearTimeout(rw); rw = setTimeout(reserve, 200); });
    setInterval(function(){
      if(document.hidden || still()) return;
      el.classList.add('out');
      setTimeout(function(){
        wi = (wi + 1) % words.length;
        el.textContent = words[wi];
        el.classList.remove('out'); el.classList.add('pre');
        void el.offsetWidth;
        el.classList.remove('pre');
      }, 190);
    }, 2400);
  });

  /* ---------- hero word: one gradient across all letters ---------- */
  var word = document.querySelector('.word');
  if(word){
    /* read every position first, then write (interleaving them forced a layout per letter). A ResizeObserver
       calls this right after the browser's own layout, so the reads cost nothing; it fires again when the
       word changes size, which is also what happens when the web font arrives. */
    var spans = [].slice.call(word.querySelectorAll('span'));
    var measure = function(){
      var left = word.offsetLeft, ww = word.scrollWidth;
      var xs = spans.map(function(s){ return s.offsetLeft - left; });
      word.style.setProperty('--ww', ww + 'px');
      spans.forEach(function(s, i){ s.style.setProperty('--ox', xs[i] + 'px'); });
    };
    if('ResizeObserver' in window) new ResizeObserver(measure).observe(word);
    else { requestAnimationFrame(measure); addEventListener('resize', measure); }
  }

  /* ---------- reveal + counters ---------- */
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if(!e.isIntersecting) return;
      var t = e.target; t.classList.add('in');
      setTimeout(function(){ t.style.transitionDelay = ''; }, 1400);
      t.querySelectorAll('.stat').forEach(function(s, i){ setTimeout(function(){ s.classList.add('in'); }, i * 120); });
      if(!reduce) t.querySelectorAll('[data-count]').forEach(function(c){
        var to = +c.dataset.count, s0 = performance.now();
        (function f(now){ var p = Math.min(1, (now - s0) / 1400); c.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))); if(p < 1) requestAnimationFrame(f); })(s0);
      });
      io.unobserve(t);
    });
  }, {threshold:.12, rootMargin:'0px 0px -6% 0px'});
  /* the HTML carries the real numbers (for crawlers and no-JS); count up from 0 only where the animation runs */
  if(!reduce) document.querySelectorAll('[data-count]').forEach(function(c){ c.textContent = '0'; });
  document.querySelectorAll('.reveal').forEach(function(el){ io.observe(el); });

  /* ---------- header + progress ---------- */
  var hdr = document.getElementById('hdr'), prog = document.getElementById('progress'), lastY = 0;
  addEventListener('scroll', function(){
    var y = scrollY, h = document.documentElement.scrollHeight - innerHeight;
    if(prog) prog.style.transform = 'scaleX(' + (h > 0 ? y / h : 0) + ')';
    if(hdr) hdr.classList.toggle('hide', y > lastY && y > 300 && !hdr.classList.contains('open'));
    lastY = y;
  }, {passive:true});

  /* ---------- cursor, tilt, magnet ---------- */
  if(fine && !reduce){
    body.classList.add('has-cursor');
    var dot = document.querySelector('.cur-dot'), ring = document.querySelector('.cur-ring');
    var mx = -100, my = -100, rx = -100, ry = -100;
    addEventListener('pointermove', function(e){ mx = e.clientX; my = e.clientY; dot.style.transform = 'translate3d(' + mx + 'px,' + my + 'px,0)'; }, {passive:true});
    (function loop(){ rx += (mx - rx) * .18; ry += (my - ry) * .18; ring.style.transform = 'translate3d(' + rx + 'px,' + ry + 'px,0)'; requestAnimationFrame(loop); })();
    document.addEventListener('pointerover', function(e){ ring.classList.toggle('hot', !!e.target.closest('a[href], [data-hot]')); });

    document.querySelectorAll('.tiltable').forEach(function(c){
      c.addEventListener('pointermove', function(e){
        var r = c.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
        var amt = +(c.dataset.tilt || 7);
        c.style.transform = 'perspective(1100px) rotateX(' + ((.5 - py) * amt) + 'deg) rotateY(' + ((px - .5) * amt) + 'deg)';
        c.style.setProperty('--mx', px * 100 + '%'); c.style.setProperty('--my', py * 100 + '%');
      });
      c.addEventListener('pointerleave', function(){ c.style.transform = ''; });
    });

    document.querySelectorAll('.magnet').forEach(function(m){
      m.addEventListener('pointermove', function(e){
        var r = m.getBoundingClientRect();
        m.style.transform = 'translate(' + (e.clientX - r.left - r.width / 2) * .3 + 'px,' + (e.clientY - r.top - r.height / 2) * .4 + 'px)';
      });
      m.addEventListener('pointerleave', function(){ m.style.transform = ''; });
    });
  }

  /* ---------- metro scene HUD ---------- */
  document.querySelectorAll('.metro').forEach(function(scene){
    var cash = scene.querySelector('.cash span'), spd = scene.querySelector('.spd span'), total = 0, on = false;
    new IntersectionObserver(function(es){ on = es[0].isIntersecting; }).observe(scene);
    setInterval(function(){
      if(!on || document.hidden || still()) return;
      var gain = 50 + Math.floor(Math.random() * 450);
      total += gain; cash.textContent = money(total);
      spd.textContent = 40 + Math.floor(Math.random() * 45);
      if(!reduce){
        var p = document.createElement('div'); p.className = 'pop-cash'; p.textContent = '+' + gain + ' ₼';
        p.style.left = (20 + Math.random() * 60) + '%'; p.style.top = (35 + Math.random() * 30) + '%';
        scene.appendChild(p); setTimeout(function(){ p.remove(); }, 1300);
      }
    }, 900);
  });

  /* ---------- background network ---------- */
  var cv = document.getElementById('net');
  if(!cv) return;
  var ctx = cv.getContext('2d');
  var W, H, DPR, nodes = [], edges = [], adj = [], trains = [], pm = {x:-9999, y:-9999};
  var COLORS = ['52,245,176', '255,79,216', '91,140,255', '255,201,77'];
  function newTrain(){ var a = Math.floor(Math.random() * nodes.length); return {a:a, b:adj[a][0], p:Math.random(), s:.004 + Math.random() * .008, c:COLORS[Math.floor(Math.random() * COLORS.length)], trail:[]}; }
  function build(w, h){
    DPR = Math.min(devicePixelRatio || 1, 2); W = w; H = h;
    cv.width = W * DPR; cv.height = H * DPR; ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    var count = Math.round(Math.min(56, Math.max(20, W * H / 32000)));
    nodes = []; edges = []; adj = [];
    for(var i = 0; i < count; i++){ nodes.push({x:Math.random() * W, y:Math.random() * H, vx:(Math.random() - .5) * .12, vy:(Math.random() - .5) * .12}); adj.push([]); }
    nodes.forEach(function(a, i){
      var d = nodes.map(function(b, j){ return {j:j, d:Math.hypot(a.x - b.x, a.y - b.y)}; }).sort(function(p, q){ return p.d - q.d; });
      for(var k = 1; k <= 2; k++){ var j = d[k].j; if(adj[i].indexOf(j) < 0){ adj[i].push(j); adj[j].push(i); edges.push([i, j]); } }
    });
    trains = [];
    for(var t = 0; t < Math.round(count / 5); t++) trains.push(newTrain());
  }
  addEventListener('pointermove', function(e){ pm.x = e.clientX; pm.y = e.clientY; }, {passive:true});
  /* the canvas size comes from a ResizeObserver (after layout, so reading it forces nothing); rebuild on a
     real resize only (phones resize by ~100 px when the address bar shows or hides) */
  /* the scroll position is read in the scroll event, never while drawing: the game updates text every frame,
     and reading scrollY right after that forced a layout per frame */
  var rt, seen = null, started = false, bgY = 0;
  function resized(w, h){
    if(!started){ seen = [w, h]; return; }
    if(w === W && Math.abs(h - H) < 120) return;
    clearTimeout(rt); rt = setTimeout(function(){ build(w, h); if(reduce) draw(); }, 200);
  }
  if('ResizeObserver' in window) new ResizeObserver(function(es){ var r = es[0].contentRect; resized(Math.round(r.width), Math.round(r.height)); }).observe(cv);
  else addEventListener('resize', function(){ resized(innerWidth, innerHeight); });
  function draw(){
    ctx.clearRect(0, 0, W, H);
    var off = (bgY * .08) % H;
    nodes.forEach(function(n){
      n.x += n.vx; n.y += n.vy;
      if(n.x < -20) n.x = W + 20; if(n.x > W + 20) n.x = -20; if(n.y < -20) n.y = H + 20; if(n.y > H + 20) n.y = -20;
    });
    function Y(n){ var y = n.y - off; return y < -40 ? y + H : y; }
    ctx.lineWidth = 1;
    edges.forEach(function(e){
      var a = nodes[e[0]], b = nodes[e[1]], ay = Y(a), by = Y(b);
      if(Math.abs(ay - by) > H / 2 || Math.abs(a.x - b.x) > W / 2) return;
      var near = Math.max(0, 1 - Math.hypot((a.x + b.x) / 2 - pm.x, (ay + by) / 2 - pm.y) / 220);
      ctx.strokeStyle = 'rgba(140,170,200,' + (.07 + near * .35) + ')';
      ctx.beginPath(); ctx.moveTo(a.x, ay); ctx.lineTo(b.x, by); ctx.stroke();
    });
    nodes.forEach(function(n){
      var y = Y(n), near = Math.max(0, 1 - Math.hypot(n.x - pm.x, y - pm.y) / 180);
      ctx.fillStyle = 'rgba(200,220,240,' + (.25 + near * .75) + ')';
      ctx.beginPath(); ctx.arc(n.x, y, 1.6 + near * 2.5, 0, 6.283); ctx.fill();
      if(near > .3){ ctx.strokeStyle = 'rgba(52,245,176,' + (near * .5) + ')'; ctx.beginPath(); ctx.moveTo(n.x, y); ctx.lineTo(pm.x, pm.y); ctx.stroke(); }
    });
    trains.forEach(function(t, i){
      var a = nodes[t.a], b = nodes[t.b];
      if(!b){ trains[i] = newTrain(); return; }
      t.p += t.s;
      if(t.p >= 1){ var nx = adj[t.b].filter(function(k){ return k !== t.a; }); t.a = t.b; t.b = nx.length ? nx[Math.floor(Math.random() * nx.length)] : adj[t.b][0]; t.p = 0; return; }
      var ay = Y(a), by = Y(b);
      if(Math.abs(ay - by) > H / 2 || Math.abs(a.x - b.x) > W / 2){ t.trail = []; return; }
      var x = a.x + (b.x - a.x) * t.p, y = ay + (by - ay) * t.p;
      /* kept without the scroll offset, or a scroll would draw a long vertical streak through the trail */
      t.trail.push([x, y + off]); if(t.trail.length > 18) t.trail.shift();
      ctx.lineWidth = 2;
      for(var k = 1; k < t.trail.length; k++){
        ctx.strokeStyle = 'rgba(' + t.c + ',' + (k / t.trail.length * .8) + ')';
        ctx.beginPath(); ctx.moveTo(t.trail[k - 1][0], t.trail[k - 1][1] - off); ctx.lineTo(t.trail[k][0], t.trail[k][1] - off); ctx.stroke();
      }
      ctx.lineWidth = 1;
      ctx.fillStyle = 'rgba(' + t.c + ',.18)'; ctx.beginPath(); ctx.arc(x, y, 8, 0, 6.283); ctx.fill();
      ctx.fillStyle = 'rgba(' + t.c + ',1)'; ctx.beginPath(); ctx.arc(x, y, 2.6, 0, 6.283); ctx.fill();
    });
  }
  /* the background is decoration, so it starts once the page is idle: measuring the window while the
     page script ran forced the first layout into a long task */
  var scrolling = 0, lastDraw = 0, touched = 0, gap = matchMedia('(pointer:coarse)').matches ? 50 : 32;
    // on a phone the background pauses for a moment while a finger is down, so the tap is answered first
    addEventListener('pointerdown', function(){ touched = performance.now(); }, {passive:true});
  function start(){
    started = true; bgY = scrollY;
    var s = seen || [innerWidth, innerHeight];
    build(s[0], s[1]);
    if(reduce){ draw(); return; }
    /* ~30 fps, paused while the page is being scrolled so scrolling (and the project gallery) gets the frame budget */
    addEventListener('scroll', function(){ scrolling = performance.now(); bgY = scrollY; }, {passive:true});
    (function frame(now){
      requestAnimationFrame(frame);
      if(document.hidden || still() || now - scrolling < 180 || now - touched < 400 || now - lastDraw < gap) return;
      lastDraw = now; draw();
    })(0);
  }
  if('requestIdleCallback' in window) requestIdleCallback(start, {timeout:1500}); else setTimeout(start, 400);
})();

/* Papers: the prototype's behaviour, on static pages. Vanilla JS. Progress lives in localStorage:
 *   a:<path>     {q: {id: {pick: "A".."D"} | {open: 1}}}   a paper's answers (MCQ: the first pick sticks; written: answer revealed)
 *   stat:<path>  {a: answered, n: total}                    read by the course list's Continue row
 *   last         {u: paper path, c: course, p: paper}       the paper to continue
 *   papers-cfg   {theme: "light" | "dark"}                  no theme = follow the system
 */
(function () {
  var R = document.documentElement, M = document.querySelector("main");
  function get(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  var glide = matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";
  function icon(p, z) { return '<svg width="' + z + '" height="' + z + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + p + "</svg>"; }
  var SUN = icon('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>', 22);
  var SUG_ICONS = {
    Courses: icon('<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>', 15),
    Papers: icon('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/>', 15),
    Questions: icon('<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><line x1="12" y1="17" x2="12.01" y2="17"/>', 15),
    Recent: icon('<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>', 15)
  };
  var MOON = icon('<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>', 22);

  /* ---- theme: follows the system until the visitor picks light or dark ---- */
  var cfg = get("papers-cfg", {}), mq = matchMedia("(prefers-color-scheme: dark)");
  if (!cfg.theme) { try { if (localStorage.getItem("theme") === "light" || localStorage.getItem("theme") === "dark") cfg.theme = localStorage.getItem("theme"); } catch (e) {} }
  function dark() { return cfg.theme ? cfg.theme === "dark" : mq.matches; }
  function theme() { R.dataset.mode = dark() ? "dark" : "light"; var t = document.getElementById("tg"); if (t) t.innerHTML = dark() ? SUN : MOON; }
  document.addEventListener("click", function (e) { if (e.target.closest("#tg")) { cfg.theme = dark() ? "light" : "dark"; put("papers-cfg", cfg); theme(); } });
  mq.addEventListener("change", function () { if (!cfg.theme) theme(); });
  theme();

  /* ---- course list: search (words, suggestions, recents), tags, Continue ---- */
  var q = document.getElementById("q");
  if (q) {
    var st = { q: "" }, rows = $$(".row[data-c]"), lst = document.getElementById("lst"), cl = document.getElementById("cl"),
        none = document.getElementById("none"), nav = document.getElementById("nav"), tags = $$(".rail [data-t]"),
        clear = document.getElementById("qc"), sug = document.getElementById("sug"),
        idx = null, sugList = [], sugSel = -1;
    rows.sort(function (a, b) { return a.dataset.n.localeCompare(b.dataset.n); }).forEach(function (r) { lst.appendChild(r); });
    if (matchMedia("(max-width:640px)").matches) q.placeholder = "Search";   // the long one clips on a narrow header

    function toks(s) { return s.toLowerCase().trim().split(/\s+/).filter(Boolean); }
    function escRe(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
    function hitsFor(s) {                                                    // every word must appear somewhere (name or tags)
      var t = toks(s);
      return t.length ? rows.filter(function (r) { return t.every(function (w) { return r.dataset.s.indexOf(w) > -1; }); }) : rows;
    }
    function mark(el, t) {                                                   // underline the typed words where they match
      if (!el) return;
      var raw = el.getAttribute("data-raw") || el.textContent;
      el.setAttribute("data-raw", raw);
      if (!t.length) { el.textContent = raw; return; }
      var re = new RegExp("(" + t.map(escRe).join("|") + ")", "gi"), m, last = 0, frag = document.createDocumentFragment();
      while ((m = re.exec(raw))) {
        frag.appendChild(document.createTextNode(raw.slice(last, m.index)));
        var mk = document.createElement("mark"); mk.textContent = m[0]; frag.appendChild(mk);
        last = m.index + m[0].length;
        if (!m[0].length) re.lastIndex++;
      }
      frag.appendChild(document.createTextNode(raw.slice(last)));
      el.textContent = ""; el.appendChild(frag);
    }

    /* suggestions: courses, papers and questions from the prebuilt index; recents before you type */
    try { (function find(levels) { if (!levels.length) return null; return fetch(levels[0] + "search-index.json").then(function (r) { return r.ok ? r.json() : Promise.reject(); }).then(function (j) { idx = j; }).catch(function () { return find(levels.slice(1)); }); })(["", "../", "../../"]); } catch (e) {}
    function remember(e) {
      var r = get("papers-recents", []).filter(function (x) { return x.u !== e.u; });
      r.unshift({ t: e.t, d: e.d, u: e.u }); put("papers-recents", r.slice(0, 5));
    }
    function sugItems(s) {
      var t = toks(s), out = [];
      if (!t.length || !idx) return out;
      function hit(h) { return t.every(function (w) { return h.indexOf(w) > -1; }); }
      (idx.courses || []).forEach(function (c) { if (hit(c.s)) out.push({ g: "Courses", t: c.t, d: c.g, u: c.u }); });
      (idx.papers || []).forEach(function (p) { if (hit(p.s)) out.push({ g: "Papers", t: p.c + " \u00b7 " + p.t, d: p.r, u: p.u }); });
      (idx.questions || []).forEach(function (x) { if (hit(x.s)) out.push({ g: "Questions", t: x.t, d: x.p + " \u00b7 " + x.c, u: x.u }); });
      return out.slice(0, 12);
    }
    function closeSug() { if (sug) { sug.hidden = true; sug.innerHTML = ""; } sugSel = -1; sugList = []; }
    function drawSug() {
      if (!sug) return;
      var s = q.value.trim();
      sugList = s ? sugItems(s) : get("papers-recents", []).map(function (r) { return { g: "Recent", t: r.t, d: r.d, u: r.u }; });
      if (!sugList.length) {
        sug.hidden = !s;                                                    // empty query with no recents: stay closed
        if (s) { sug.textContent = ""; var d = document.createElement("div"); d.className = "sg"; d.textContent = "No matches"; sug.appendChild(d); }
        sugSel = -1; return;
      }
      sug.textContent = ""; var g = null;
      sugList.forEach(function (it, i) {
        if (it.g !== g) { g = it.g; var h = document.createElement("div"); h.className = "sg"; h.textContent = g; sug.appendChild(h); }
        var a = document.createElement("a"); a.className = "su" + (i === sugSel ? " on" : ""); a.href = it.u;
        var ic = document.createElement("span"); ic.className = "sui"; ic.innerHTML = SUG_ICONS[it.g] || SUG_ICONS.Questions; a.appendChild(ic);
        var sp = document.createElement("span"); sp.textContent = it.t; a.appendChild(sp);
        var sm = document.createElement("small"); sm.textContent = it.d || ""; a.appendChild(sm);
        a.addEventListener("mousedown", function (ev) { ev.preventDefault(); remember(it); location.href = it.u; });
        sug.appendChild(a);
      });
      var f = document.createElement("div"); f.className = "suf";
      f.innerHTML = '<span><kbd>\u21b5</kbd> open</span><span><kbd>esc</kbd> close</span>';
      sug.appendChild(f);
      sug.hidden = false;
    }
    function moveSug(d) {
      if (!sugList.length) return;
      sugSel += d;
      if (sugSel < -1) sugSel = sugList.length - 1;                          // -1 = nothing selected
      if (sugSel >= sugList.length) sugSel = -1;
      $$(".su", sug).forEach(function (a, i) { a.classList.toggle("on", i === sugSel); });
    }
    function qcShow() { if (clear) clear.hidden = !q.value; }

    function filt() {
      var t = toks(st.q), hits = t.length ? rows.filter(function (r) { return t.every(function (w) { return r.dataset.s.indexOf(w) > -1; }); }) : rows,
          last = get("last", null), sc;
      rows.forEach(function (r) {
        var on = hits.indexOf(r) > -1;
        r.hidden = !on;
        if (on) { mark(r.querySelector("b"), t); mark(r.querySelector("small"), t); }
      });
      q.value = st.q;
      cl.textContent = st.q ? "Results \u00b7 " + hits.length + (hits.length === 1 ? " course" : " courses") : "Courses";
      cl.hidden = lst.hidden = !hits.length;
      none.hidden = !st.q || !!hits.length;
      nav.hidden = !!st.q || !(last && last.u && last.c);
      tags.forEach(function (b) { b.classList.toggle("on", st.q === b.dataset.t); });
      if (last && last.u && last.c) {
        sc = get("stat:" + last.u, null);
        nav.querySelector("a").href = last.u;
        nav.querySelector("b").textContent = last.c;
        nav.querySelector("small").textContent = last.p;
        nav.querySelector(".r").textContent = sc ? sc.a + " of " + sc.n + " answered" : "";
      }
      try { history.replaceState(null, "", st.q ? "#tag=" + encodeURIComponent(st.q) : location.pathname); } catch (e) {}
    }
    q.addEventListener("input", function () { st.q = q.value; filt(); qcShow(); sugSel = -1; drawSug(); });
    q.addEventListener("focus", drawSug);
    q.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { e.preventDefault(); moveSug(1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); moveSug(-1); }
      else if (e.key === "Enter" && sugSel > -1 && sugList[sugSel]) { remember(sugList[sugSel]); location.href = sugList[sugSel].u; }
    });
    if (clear) clear.addEventListener("click", function () { st.q = ""; filt(); qcShow(); closeSug(); q.focus(); });
    document.addEventListener("keydown", function (e) {                     // "/" or Ctrl-K focuses search, Esc clears it
      var a = document.activeElement, typing = a && /^(input|textarea|select)$/i.test(a.tagName);
      if ((e.key === "/" || (e.key.toLowerCase() === "k" && (e.ctrlKey || e.metaKey))) && !typing) { e.preventDefault(); q.focus(); q.select(); }
      else if (e.key === "Escape" && a === q) {
        if (q.value) { st.q = ""; filt(); qcShow(); }
        closeSug(); q.blur();
      }
    });
    document.addEventListener("click", function (e) { if (!e.target.closest(".sw")) closeSug(); });
    tags.forEach(function (b) { b.addEventListener("click", function () { st.q = st.q === b.dataset.t ? "" : b.dataset.t; filt(); qcShow(); closeSug(); }); });
    var deep = /^#tag=(.+)$/.exec(location.hash);
    if (deep) { try { st.q = decodeURIComponent(deep[1]); } catch (e) {} }
    filt(); qcShow();
  }

  /* ---- paper: answer in place ---- */
  var qs = $$(".q", M);
  if (qs.length && M.dataset.kind === "paper") {
    var path = location.pathname, A = get("a:" + path, { q: {} });
    A.q = A.q || {};
    var fab = M.querySelector(".fab"), sheet = M.querySelector(".sheet"), reset = M.querySelector(".rs");
    $$(".gr [data-j]").forEach(function (b, i) { b.style.setProperty("--i", i); });   // per-cell delay for the sheet's stagger-in
    qs.forEach(function (x, i) {
      x.id = "q" + i;
      var list = x.querySelector(".opts");
      if (!list) return;
      $$("li", list).forEach(function (li, j) {                                   // list items -> the prototype's buttons
        var b = document.createElement("button");
        b.type = "button"; b.className = "opt"; b.dataset.o = i + "|" + j; b.dataset.k = "ABCD"[j];
        b.innerHTML = "<b>" + "ABCD"[j] + "</b><span>" + li.innerHTML + "</span>";
        list.appendChild(b);
      });
      $$("ul", list).forEach(function (ul) { ul.remove(); });
    });

    function done(i) { var e = A.q[qs[i].dataset.q] || {}; return qs[i].dataset.mcq ? !!e.pick : !!e.open; }
    function sync() {                                                             // highlight the question on screen in the number grid
      var k = 0;
      qs.forEach(function (x, i) { if (x.getBoundingClientRect().top < 140) k = i; });
      $$(".gr [data-j]").forEach(function (b) { var on = +b.dataset.j === k; b.classList.toggle("c", on); if (on) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current"); });
    }
    function draw() {
      var d = 0;
      qs.forEach(function (x) {
        var e = A.q[x.dataset.q] || {}, on, sh = x.querySelector(".show"), an = x.querySelector(".ans");
        if (x.dataset.mcq) {
          on = !!e.pick;
          $$(".opt", x).forEach(function (b) {
            b.classList.toggle("ok", on && b.dataset.k === x.dataset.ans);
            b.classList.toggle("no", on && b.dataset.k === e.pick && b.dataset.k !== x.dataset.ans);
          });
        } else {
          on = !!e.open;
          if (sh) sh.hidden = on;
        }
        if (an) an.hidden = !on;
        if (on) d++;
      });
      var label = "Questions \u00b7 " + d + "/" + qs.length + " answered";
      $$(".rail h3, .panel h3").forEach(function (h) { h.textContent = label; });
      $$(".gr [data-j]").forEach(function (b) {
        var i = +b.dataset.j, x = qs[i], e = A.q[x.dataset.q] || {};
        var wrong = !!(e.pick && x.dataset.mcq && e.pick !== x.dataset.ans);
        b.classList.toggle("d", done(i) && !wrong);
        b.classList.toggle("w", wrong);
        b.setAttribute("aria-label", "Question " + x.querySelector(".nn").textContent + (wrong ? ", wrong" : (done(i) ? ", answered" : "")));
        b.title = b.getAttribute("aria-label");
      });
      var pct = qs.length ? d / qs.length * 100 : 0, full = d > 0 && d === qs.length;
      $$(".pb").forEach(function (b) { b.setAttribute("aria-valuenow", d); b.classList.toggle("full", full); b.querySelector("i").style.width = pct + "%"; });
      var sp = document.getElementById("sp");                              // the cozy line under the header
      if (sp) {
        sp.hidden = false;
        sp.querySelector("i").style.width = pct + "%";
        sp.classList.toggle("started", pct > 0);
        sp.classList.toggle("full", full);
      }
      if (fab) {                                                          // paper pages always have it; sample pages
        fab.querySelector("span").textContent = d + "/" + qs.length;      // built before fab existed may not — degrade
        fab.querySelector(".rf").setAttribute("stroke-dasharray", pct + " 100");
        fab.classList.toggle("full", full);
        fab.setAttribute("aria-label", "Question list, " + d + " of " + qs.length + " answered");
      }
      if (reset) reset.hidden = !d;
      put("a:" + path, A); put("stat:" + path, { a: d, n: qs.length });
      put("last", { u: path, c: M.dataset.course, p: M.dataset.paper });
      sync();
    }
    document.addEventListener("click", function (ev) {                  // on document, not main: the desktop rail (with its
      var t = ev.target, b = t.closest(".opt"), x, jump;                // question grid) is an <aside> outside main, so clicks
      if (b) { x = b.closest(".q"); var e = A.q[x.dataset.q] || (A.q[x.dataset.q] = {}); e.pick = b.dataset.k; draw(); }
      else if (t.closest(".show")) {                                          // two taps: stray clicks don't spoil the answer
        var sb = t.closest(".show");
        if (sb.dataset.arm) { delete sb.dataset.arm; sb.classList.remove("arm"); sb.textContent = "Show answer"; A.q[sb.dataset.s] = { open: 1 }; draw(); }
        else {
          sb.dataset.arm = 1; sb.classList.add("arm");
          sb.textContent = "Tap again to reveal the answer";
          setTimeout(function () {                                            // disarm if the second tap never comes
            if (sb.dataset.arm) { delete sb.dataset.arm; sb.classList.remove("arm"); sb.textContent = "Show answer"; }
          }, 3500);
        }
      }
      else if (t.closest(".rs")) {                                            // two taps: a stray click must not wipe answers
        var rb = t.closest(".rs");
        if (rb.dataset.arm) { delete rb.dataset.arm; rb.classList.remove("arm"); rb.textContent = "Reset this paper"; A.q = {}; draw(); }
        else {
          rb.dataset.arm = 1;
          rb.textContent = "Tap again to erase all answers";
          setTimeout(function () { if (rb.dataset.arm) { delete rb.dataset.arm; rb.textContent = "Reset this paper"; } }, 3500);
        }
      }
      else if (t.closest(".fab")) { sheet.hidden = false; }
      else if (t.closest(".scrim")) { sheet.hidden = true; }
      else if ((jump = t.closest(".gr [data-j]"))) {
        var el = qs[+jump.dataset.j]; sheet.hidden = true;
        el.scrollIntoView({ behavior: glide, block: "start" });
        el.classList.add("flash"); setTimeout(function () { el.classList.remove("flash"); }, 1000);   // show where the jump landed
      }
    });
    addEventListener("scroll", sync, { passive: true });
    var lastY = scrollY, fabT = null;
    function fabIdle() {                                        // reading pause: tuck the button away so it
      if (fabT) clearTimeout(fabT);                             // never sits on option text or explanations
      fabT = setTimeout(function () { if (scrollY > 160) fab.classList.add("hide"); }, 1800);
    }
    addEventListener("scroll", function () {
      var y = scrollY;
      if (y > lastY + 4 && y > 160) fab.classList.add("hide");
      else if (y < lastY - 4 || y <= 160) fab.classList.remove("hide");
      lastY = y;
      fabIdle();
    }, { passive: true });

    /* keyboard: j/k question navigation, letters/1-4 pick, s or Enter reveals */
    function gotoQ(i) {
      i = Math.max(0, Math.min(qs.length - 1, i));
      var el = qs[i];
      el.scrollIntoView({ behavior: glide, block: "start" });
      el.classList.add("flash"); setTimeout(function () { el.classList.remove("flash"); }, 1000);
    }
    document.addEventListener("keydown", function (ev) {
      if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
      var a = document.activeElement, typing = a && (/^(input|textarea|select)$/i.test(a.tagName) || a.isContentEditable);
      if (typing) return;
      var onScreen = 0;
      qs.forEach(function (x, i) { if (x.getBoundingClientRect().top < 140) onScreen = i; });
      if (ev.key === "j") { ev.preventDefault(); gotoQ(onScreen + 1); }
      else if (ev.key === "k") { ev.preventDefault(); gotoQ(onScreen - 1); }
      else {
        var x = qs[onScreen], L = { a: 0, b: 1, c: 2, d: 3, "1": 0, "2": 1, "3": 2, "4": 3 };
        if (L[ev.key.toLowerCase()] !== undefined && x.querySelector(".opts")) {
          var ob = x.querySelectorAll(".opt")[L[ev.key.toLowerCase()]];
          if (ob) { ev.preventDefault(); ob.click(); }
        } else if (ev.key === "s" || ev.key === "Enter") {
          if (a && /^(button|a)$/i.test(a.tagName)) return;
          var sb2 = x.querySelector("button.show");
          if (sb2 && !sb2.hidden) { ev.preventDefault(); sb2.click(); }
        } else if (ev.key === "t") {
          var tb = document.getElementById("tmb");
          if (tb) { ev.preventDefault(); tb.click(); }
        }
      }
    });

    draw();
  }

  /* ---- exam timer: papers and study guides; the duration is typed straight into the frozen top bar ---- */
  var tmb = document.getElementById("tmb"), tsheet = document.getElementById("tsheet");
  if (tmb && tsheet) {
    var TK = "papers-timer:" + location.pathname, HK = "papers-timer-hist", T = get(TK, null), iv = null, E = 0,
        H = get(HK, []),
        tmin = document.getElementById("tmin"), tset = document.getElementById("tset"),
        tmin2 = document.getElementById("tmin2"), tnewrow = document.getElementById("tnewrow"),
        thist = document.getElementById("thist"), thbody = document.getElementById("thistbody");
    function fmt(x) { var m = Math.floor(x / 60), s2 = x % 60; return m + ":" + (s2 < 10 ? "0" : "") + s2; }
    /* ---- history: every finished (or abandoned-with-progress) timer, newest first, grouped by day ---- */
    function hist(dur, ran) {
      if (ran > 0) {
        H.unshift({ d: dur, ran: ran, at: Date.now() });
        H = H.slice(0, 60);                                       // keep the last hour's worth of sessions
        put(HK, H);
      }
      thdraw();
    }
    function fhuman(x) { var h = Math.floor(x / 3600), m = Math.round((x % 3600) / 60); return h ? (h + "h" + (m ? " " + m + "m" : "")) : (m + "m"); }
    function thdraw() {
      var days = {}, order = [];
      H.forEach(function (e) {
        var d = new Date(e.at),
            k = d.getFullYear() + "-" + d.getMonth() + "-" + d.getDate();
        if (!days[k]) { days[k] = { label: d.toLocaleDateString(undefined, { weekday: "short", year: "numeric", month: "short", day: "numeric" }), items: [] }; order.push(k); }
        days[k].items.push(e);
      });
      thist.hidden = !order.length;
      thbody.innerHTML = order.map(function (k) {
        var g = days[k], tot = g.items.reduce(function (a, e) { return a + e.ran; }, 0);
        return '<div class="thd">' + g.label + "<span>" + fhuman(tot) + " total</span></div>"
          + g.items.map(function (e) {
              return '<div class="thi' + (e.ran >= e.d ? " full" : "") + '"><span>' + fhuman(e.ran) + "</span><small>"
                + new Date(e.at).toLocaleTimeString(undefined, { hour: "numeric", minute: "2-digit" }) + "</small></div>";
            }).join("");
      }).join("");
    }
    function tdraw() {
      var s = tmb.querySelector("span");
      tmb.classList.toggle("on", !!T && T.left > 0);
      tmb.classList.toggle("up", !!T && T.left === 0);
      s.hidden = !T;
      if (T) s.textContent = T.left === 0 ? "Time is up" : fmt(T.left) + (T.end ? "" : " |");
      put(TK, T);
    }
    function tstop() { if (iv) { clearInterval(iv); iv = null; } }
    function tAlarm() {                                         // double chime + spoken notice, no assets needed
      try {
        var ac = new (window.AudioContext || window.webkitAudioContext)();
        var beep = function (at, f) {
          var o = ac.createOscillator(), g = ac.createGain();
          o.type = "sine"; o.frequency.value = f;
          o.connect(g); g.connect(ac.destination);
          g.gain.setValueAtTime(0.001, at);
          g.gain.exponentialRampToValueAtTime(0.25, at + 0.03);
          g.gain.exponentialRampToValueAtTime(0.001, at + 0.45);
          o.start(at); o.stop(at + 0.5);
        };
        var now = ac.currentTime + 0.05;
        [0, 0.65, 1.3].forEach(function (d) { beep(now + d, 880); beep(now + d + 0.28, 1174); });
      } catch (e) {}
      try {
        if (window.speechSynthesis) {
          var u = new SpeechSynthesisUtterance("Time's up! Time's up!");
          u.rate = 1; u.volume = 1;
          speechSynthesis.speak(u);
        }
      } catch (e) {}
    }
    function trun() {
      tstop();
      iv = setInterval(function () {
        if (T && T.end) {
          T.left = Math.max(0, Math.round((T.end - Date.now()) / 1000));
          if (T.left === 0) { T.end = null; if (!T.rang) { T.rang = 1; hist(T.dur, T.dur); tAlarm(); } }
          tdraw();
        }
      }, 500);
    }
    function tstart(sec) { T = { left: sec, end: Date.now() + sec * 1000, dur: sec }; E = 0; trun(); tdraw(); tset.hidden = true; tsheet.hidden = true; }
    function tgo(inp) { var v = parseInt(inp.value, 10); if (v > 0 && v <= 480) tstart(v * 60); }
    function tpanel() {
      var q2 = function (id) { return tsheet.querySelector(id); };
      q2("#trunrow").hidden = !T;
      q2("#trunrow").classList.toggle("up", !!T && T.left === 0);
      q2("#tpause").hidden = !T || !T.end || !!E;
      q2("#tresume").hidden = !T || !!T.end || T.left === 0 || !!E;
      q2("#tedit").hidden = !T || T.left === 0 || !!E;
      q2("#treset").hidden = !T || !!E;
      q2("#tstat").textContent = !T ? "" : (E ? "Type the corrected minutes below."
                                             : (T.left === 0 ? "Time is up — ready for another round?"
                                             : (T.end ? fmt(T.left) + " left" : "Paused at " + fmt(T.left))));
      var ck = q2("#tclock");                                     // the big glanceable countdown
      ck.textContent = T ? fmt(T.left) : "0:00";
      ck.classList.toggle("up", !!T && T.left === 0);
      q2("#tbarfill").style.width = (T && T.dur ? Math.round(T.left / T.dur * 100) : 0) + "%";
      q2("#tnewrow").hidden = !!T && T.left > 0 && !E;            // visible when idle, done, or editing
      thdraw();
    }
    function tplace() {                                         // anchor the popover to the clock chip, clamped to
      var r = tmb.getBoundingClientRect(), w = tsheet.offsetWidth, left;   // the viewport — no screen-size guesswork
      left = Math.min(Math.max(r.right - w, 8), window.innerWidth - w - 8);
      tsheet.style.right = "auto";
      tsheet.style.left = Math.round(left) + "px";
      tsheet.style.top = Math.round(Math.max(62, Math.min(r.bottom + 8, window.innerHeight - 90))) + "px";
    }
    window.addEventListener("resize", function () { if (!tsheet.hidden) tplace(); });
    document.addEventListener("click", function (ev) {
      var c = ev.target;
      if (c.closest("#tgo")) { tgo(tmin); }
      else if (c.closest("#tgo2")) { tgo(tmin2); }
      else if (c.closest("#tpchips button")) {                    // one-tap presets; while editing they just fill the input
        var chip = c.closest("button"), m = parseInt(chip.dataset.min, 10);
        if (E) { tmin2.value = m; tmin2.focus(); } else tstart(m * 60);
      }
      else if (c.closest("#tpause")) { if (T && T.end) { T.left = Math.max(0, Math.round((T.end - Date.now()) / 1000)); T.end = null; tstop(); tdraw(); tpanel(); } }
      else if (c.closest("#tresume")) { if (T && !T.end && T.left > 0) { T.end = Date.now() + T.left * 1000; trun(); tdraw(); tpanel(); } }
      else if (c.closest("#tedit")) {                             // wrong duration? pause and let the input be corrected
        if (T && T.left > 0) {
          if (T.end) { T.left = Math.max(0, Math.round((T.end - Date.now()) / 1000)); T.end = null; tstop(); }
          E = 1; tmin2.value = Math.max(1, Math.ceil(T.left / 60)) || "";
          tdraw(); tpanel(); tmin2.focus();
        }
      }
      else if (c.closest("#treset")) {
        if (T) {
          if (T.end) T.left = Math.max(0, Math.round((T.end - Date.now()) / 1000));
          if (!T.rang && T.dur) hist(T.dur, T.dur - T.left);      // abandoned mid-run: keep the time actually spent
        }
        T = null; E = 0; tstop(); tdraw(); tset.hidden = true; tsheet.hidden = true;
      }
      else if (c.closest("#tclose")) { tsheet.hidden = true; }
      else if (c.closest("#tmb")) {
        if (!T) { tset.hidden = !tset.hidden; if (!tset.hidden) tmin.focus(); }   // idle: type the duration in the top bar
        else { tsheet.hidden = !tsheet.hidden; if (!tsheet.hidden) { tplace(); tpanel(); } }    // running: pause/resume/reset in the popover
      }
      else if (!c.closest("#tset") && !c.closest("#tsheet")) { tset.hidden = true; tsheet.hidden = true; }
    });
    tmin.addEventListener("keydown", function (ev) { if (ev.key === "Enter") tgo(tmin); });
    tmin2.addEventListener("keydown", function (ev) { if (ev.key === "Enter") tgo(tmin2); });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape") { tset.hidden = true; tsheet.hidden = true; }
    });
    if (T && T.end) trun();
    tdraw();
  }

  /* ---- keyboard help (?) ---- */
  var kh = document.createElement("div");
  kh.id = "khelp"; kh.hidden = true;
  kh.innerHTML = '<div class="kpanel"><h3>Keyboard</h3><table>'
    + '<tr><td>j / k</td><td>next / previous question or section</td></tr>'
    + '<tr><td>a b c d / 1 2 3 4</td><td>pick an answer (papers)</td></tr>'
    + '<tr><td>s or Enter</td><td>reveal the answer (papers)</td></tr>'
    + '<tr><td>\u2190 / \u2192</td><td>story cards (study guides)</td></tr>'
    + '<tr><td>t</td><td>timer</td></tr>'
    + '<tr><td>? / Esc</td><td>this help</td></tr></table>'
    + '<p class="ks">Click anywhere or press Esc to close.</p></div>';
  document.body.appendChild(kh);
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "?") kh.hidden = !kh.hidden;
    else if (ev.key === "Escape" && !kh.hidden) kh.hidden = true;
  });
  kh.addEventListener("click", function () { kh.hidden = true; });

  /* one-time nudge so the shortcuts are discoverable */
  if (M.dataset.kind === "paper" && !get("papers-kbd-tip", false)) {
    var tip = document.createElement("div");
    tip.className = "ktip";
    tip.innerHTML = 'Tip: press <b>?</b> for keyboard shortcuts';
    document.body.appendChild(tip);
    put("papers-kbd-tip", 1);
    setTimeout(function () { tip.classList.add("show"); }, 500);
    setTimeout(function () { tip.classList.add("bye"); setTimeout(function () { tip.remove(); }, 600); }, 5600);
    tip.addEventListener("click", function () { tip.remove(); });
  }

  /* ---- list pages (home, course): j/k through the rows, Enter opens the selection ---- */
  var rowsAll = $$(".rows .row");
  if (rowsAll.length) {
    var sel = -1;
    function selRow(i) {
      rowsAll.forEach(function (r) { r.classList.remove("kbsel"); });
      var n = rowsAll.length, step = i >= sel ? 1 : -1, j = sel;
      for (var c = 0; c < n; c++) {                                            // land on the next visible row
        j = (j + step + n) % n;
        if (!rowsAll[j].hidden) break;
      }
      sel = j;
      rowsAll[sel].classList.add("kbsel");
      rowsAll[sel].scrollIntoView({ behavior: glide, block: "center" });
    }
    document.addEventListener("keydown", function (ev) {
      if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
      var a = document.activeElement, typing = a && (/^(input|textarea|select)$/i.test(a.tagName) || a.isContentEditable);
      var sug = document.getElementById("sug");
      if (typing || (sug && !sug.hidden)) return;                              // let search + suggestions own the keys
      if (!rowsAll.some(function (r) { return !r.hidden; })) return;
      if (ev.key === "j" || ev.key === "ArrowDown") { ev.preventDefault(); selRow(sel < 0 ? 0 : sel + 1); }
      else if (ev.key === "k" || ev.key === "ArrowUp") { ev.preventDefault(); selRow(sel < 0 ? 0 : sel - 1); }
      else if (ev.key === "Enter" && sel > -1 && !rowsAll[sel].hidden) { location.href = rowsAll[sel].href; }
    });
    document.addEventListener("click", function () { rowsAll.forEach(function (r) { r.classList.remove("kbsel"); }); });
  }

  /* ---- study guide: contents list, its scroll spy and the reading-percentage chip ---- */
  $$(".toc [data-h]").forEach(function (a) {
    a.addEventListener("click", function (ev) {
      ev.preventDefault();
      var el = document.getElementById("h" + a.dataset.h);
      if (el) el.scrollIntoView({ behavior: glide, block: "start" });
    });
  });
  var tocl = $$(".toc [data-h]");
  if (tocl.length) {
    var tocSync = function () {
      var k = -1;
      tocl.forEach(function (a, i) {
        var el = document.getElementById("h" + a.dataset.h);
        if (el && el.getBoundingClientRect().top < 140) k = i;
      });
      tocl.forEach(function (a, i) { a.classList.toggle("on", i === k); });
    };
    addEventListener("scroll", tocSync, { passive: true });
    tocSync();
    document.addEventListener("keydown", function (ev) {
      if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
      var a = document.activeElement, typing = a && (/^(input|textarea|select)$/i.test(a.tagName) || a.isContentEditable);
      if (typing) return;
      var on = -1;
      tocl.forEach(function (x, i) { var el = document.getElementById("h" + x.dataset.h); if (el && el.getBoundingClientRect().top < 140) on = i; });
      function gotoSec(i) {
        i = Math.max(0, Math.min(tocl.length - 1, i));
        var el = document.getElementById("h" + tocl[i].dataset.h);
        if (el) el.scrollIntoView({ behavior: glide, block: "start" });
      }
      if (ev.key === "j") { ev.preventDefault(); gotoSec(on + 1); }
      else if (ev.key === "k") { ev.preventDefault(); gotoSec(on - 1); }
      else if (ev.key === "t") { var tb = document.getElementById("tmb"); if (tb) { ev.preventDefault(); tb.click(); } }
    });
  }
  /* ---- study guide: story mode - one card per sub-topic, story bars up top, swipe or tap sideways ---- */
  var stb = document.getElementById("stb");
  if (stb && M.dataset.kind === "study") {
    var ov = null, cards = [], cur = -1;

    /* slice the rendered article into cards: every h1/h2/h3 starts one, the .nx link gets a closing card */
    function slice() {
      var art = M.querySelector("article.note");
      if (!art) return [];
      var out = [], kick = "";
      function start(k, t, head) { out.push({ k: k, t: t, head: head || null, f: document.createDocumentFragment() }); }
      Array.prototype.slice.call(art.children).forEach(function (el) {
        if (el.tagName === "H2") kick = el.textContent.trim();
        if (el.tagName === "H1" || el.tagName === "H2" || el.tagName === "H3" || el.tagName === "H4") {
          start(el.tagName === "H3" || el.tagName === "H4" ? kick : "", el.textContent.trim(), el);
          return;
        }
        if (el.classList && el.classList.contains("nx")) { start("That's the whole guide", "Up next"); out[out.length - 1].f.appendChild(el.cloneNode(true)); return; }
        if (!out.length) start("", "");
        out[out.length - 1].f.appendChild(el.cloneNode(true));
      });
      return out.filter(function (c) { return c.f.childNodes.length; });   // h2 module titles became kickers; empty divider cards go
    }

    function fill() {                                   // bars: past cards full, future empty, current tracks its scroll
      $$(".stbars i b", ov).forEach(function (b, i) { b.style.width = (i < cur ? 100 : i > cur ? 0 : frac() * 100) + "%"; });
      var c = cards[cur];
      ov.querySelector("#stkick").textContent = c.k || "";
      ov.querySelector("#stn").textContent = (cur + 1) + "/" + cards.length;
      $$(".stcard", ov).forEach(function (s, i) { s.hidden = i !== cur; });
    }
    function frac() {
      var s = $$(".stcard", ov)[cur], m = s.scrollHeight - s.clientHeight;
      return m > 2 ? Math.min(1, Math.max(0, s.scrollTop / m)) : 1;
    }
    function go(d, anim) {
      var n = Math.max(0, Math.min(cards.length - 1, cur + d));
      if (n === cur) return;
      cur = n;
      var s = $$(".stcard", ov)[cur];
      s.classList.remove("in-r", "in-l");
      if (anim && glide !== "auto") {                   // glide is "auto" under prefers-reduced-motion
        void s.offsetWidth;
        s.classList.add(d > 0 ? "in-r" : "in-l");
        setTimeout(function () { s.classList.remove("in-r", "in-l"); }, 300);
      }
      s.scrollTop = 0;
      put("story:" + location.pathname, { i: cur });    // resume here next time
      fill();
    }
    function closeStory() { ov.hidden = true; document.body.style.overflow = ""; }
    function openStory(i) {
      if (!ov) {
        cards = slice();
        if (!cards.length) return;
        ov = document.createElement("div");
        ov.id = "story"; ov.hidden = true;
        ov.innerHTML = '<div class="stbars">' + cards.map(function () { return "<i><b></b></i>"; }).join("") + '</div>'
          + '<div class="sthead"><span class="stkick" id="stkick"></span><span class="stn" id="stn"></span>'
          + '<button class="stx" type="button" aria-label="Close story mode">\u00d7</button></div>'
          + '<div class="stcards">' + cards.map(function (c) {
              var t = c.t.replace(/&/g, "&amp;").replace(/</g, "&lt;");
              return '<section class="stcard"><div class="note stnote">' + (c.t ? "<h3>" + t + "</h3>" : "") + '<div class="stbody"></div></div></section>';
            }).join("") + "</div>";
        document.body.appendChild(ov);
        $$(".stcard", ov).forEach(function (s, i) {
          s.querySelector(".stbody").appendChild(cards[i].f);
          $$("[id]", s).forEach(function (x) { x.removeAttribute("id"); });   // clones of the article's headings: keep ids unique
          s.addEventListener("scroll", function () { if (i === cur) fill(); }, { passive: true });
        });
        ov.addEventListener("click", function (e) {
          if (e.target.closest(".stx")) { closeStory(); return; }
          if (e.target.closest("a,button,summary,input,.katex-display,table,pre")) return;
          var r = ov.getBoundingClientRect(), x = (e.clientX - r.left) / r.width;
          go(x < 0.3 ? -1 : 1, true);
        });
        var tx = 0, ty = 0, tt = null;
        ov.addEventListener("touchstart", function (e) {                 // a swipe must not steal scrolls inside tables/formulas
          if (e.touches.length !== 1) return;
          tt = e.target.closest(".katex-display,table,pre") ? null : e.touches[0];
          tx = e.touches[0].clientX; ty = e.touches[0].clientY;
        }, { passive: true });
        ov.addEventListener("touchend", function (e) {
          if (!tt) { tt = null; return; }
          var dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty;
          tt = null;
          if (Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(dy) * 1.2) go(dx < 0 ? 1 : -1, true);
        }, { passive: true });
        document.addEventListener("keydown", function (e) {
          if (ov.hidden) return;
          if (e.key === "ArrowRight") { e.preventDefault(); go(1, true); }
          else if (e.key === "ArrowLeft") { e.preventDefault(); go(-1, true); }
          else if (e.key === "Escape") closeStory();
        });
      }
      var at = 0;                                         // open on whatever section is on screen right now:
      cards.forEach(function (c, j) {                     // the last heading scrolled past the top wins
        if (c.head && c.head.getBoundingClientRect().top < 160) at = j;
      });
      cur = Math.max(0, Math.min(cards.length - 1, i != null ? i : at));
      fill();
      ov.hidden = false;
      document.body.style.overflow = "hidden";
    }
    stb.addEventListener("click", function () {
      if (ov && !ov.hidden) closeStory();
      else openStory(null);
    });
  }

  var rd = document.getElementById("rd");
  if (rd) {
    var rdSync = function () {
      var max = document.documentElement.scrollHeight - innerHeight;
      var f = Math.min(1, Math.max(0, max > 0 ? scrollY / max : 0));
      rd.textContent = Math.round(f * 100) + "%";
      var sp = document.getElementById("sp");                              // the cozy line under the header
      if (sp) {
        sp.hidden = false;
        sp.querySelector("i").style.width = f * 100 + "%";
        sp.classList.toggle("started", f > 0);
        sp.classList.toggle("full", f >= 1);
      }
    };
    addEventListener("scroll", rdSync, { passive: true });
    rdSync();
  }
})();

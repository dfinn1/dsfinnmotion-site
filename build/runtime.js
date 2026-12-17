/* dsfinnmotion.com: the redesign, as one script. Loaded by a single line in Readymag's code editor.
   It draws each page over Readymag's own page (which stays underneath as a fallback). */
(function () {
'use strict';
var SCRIPT = document.currentScript, BASE = SCRIPT && SCRIPT.src ? SCRIPT.src.replace(/[^\/]*$/, '') : '';
var PAGES = {}, ASSET = __ASSET__, FILM = __FILM__;
var SLUG = { main: 'main', work: 'work', '11': 'bio', project: 'hp', '4': 'omen', '5': 'allstate', '6': 'expedia', '7': 'nike', '9': 'verizon', '8': 'google', '10': 'main' };
var GO = { main: 'main', work: 'work', bio: '11', hp: 'project', omen: '4', allstate: '5', expedia: '6', nike: '7', verizon: '9', google: '8' };
var TITLE = { main: 'Index', work: 'Work', bio: 'Bio', hp: 'HP', omen: 'HP Omen', allstate: 'Allstate', expedia: 'Expedia One Key', nike: 'Nike', verizon: 'Verizon', google: 'Google' };
function route() { var seg = location.pathname.split('/').filter(Boolean), last = seg[seg.length - 1];
  if (last && SLUG[last]) return { page: SLUG[last], base: '/' + seg.slice(0, -1).join('/') + (seg.length > 1 ? '/' : '') };
  return { page: 'main', base: location.pathname.replace(/[^\/]*$/, '') || '/' }; }
function asset(id) { var u = ASSET[id]; return u ? (/^(https?:|data:)/.test(u) ? u : BASE + u) : ''; }
function get(scope, path) { path = path.trim(); if (path === 'true') return true; if (path === 'false') return false; var p = path.split('.'), v = scope; for (var i = 0; i < p.length; i++) { if (v == null) return undefined; v = v[p[i]]; } return v; }
var HOLE = /\{\{\s*([^}]+?)\s*\}\}/g;
function fill(str, scope) { return str.replace(HOLE, function (m, p) { var v = get(scope, p); return v == null ? '' : v; }); }
function DCLogic() { this.props = {}; }
DCLogic.prototype.setState = function (s) { this.state = Object.assign({}, this.state, s); if (this.__r) this.__r(); };
DCLogic.prototype.forceUpdate = function () { if (this.__r) this.__r(); };
// Walk a piece of the template once and note every place a value goes.
function compile(root, binds, fors, evs, refs) {
  var w = document.createTreeWalker(root, 5), n, kill = [], list = [], skip = new WeakSet();
  while ((n = w.nextNode())) list.push(n);
  list.forEach(function (n) {
    if (skip.has(n)) return;
    if (n.nodeType === 3) { if (n.data.indexOf('{{') >= 0) binds.push({ node: n, tpl: n.data, last: null }); return; }
    if (n.tagName === 'SC-FOR') { var a = document.createComment('for'), f = document.createDocumentFragment(), iw = document.createTreeWalker(n, 5), x; while ((x = iw.nextNode())) skip.add(x); while (n.firstChild) f.appendChild(n.firstChild);
      fors.push({ anchor: a, frag: f, list: n.getAttribute('list').replace(/[{}\s]/g, ''), as: n.getAttribute('as'), nodes: [] }); kill.push([n, a]); return; }
    for (var i = n.attributes.length - 1; i >= 0; i--) { var at = n.attributes[i], k = at.name, v = at.value;
      if (k.indexOf('data-ev-') === 0) { evs.push({ el: n, type: k.slice(8), path: v }); }
      else if (k === 'data-ref') { refs.push({ el: n, path: v }); }
      else if (v.indexOf('{{') >= 0) binds.push({ el: n, attr: k, tpl: v, last: null }); }
  });
  kill.forEach(function (p) { p[0].parentNode.replaceChild(p[1], p[0]); });
}
function apply(binds, scope) { for (var i = 0; i < binds.length; i++) { var b = binds[i], v = fill(b.tpl, scope); if (v === b.last) continue; b.last = v;
  if (b.node) b.node.data = v; else if (b.attr === 'style') b.el.style.cssText = v; else if (b.attr === 'class') b.el.className = v; else b.el.setAttribute(b.attr, v); } }
function mount(host, page) {
  var def = PAGES[page.page] || PAGES.main, html = def.html.replace(/(src|poster)="\/_blob\/([0-9a-f]{32})"/g, function (m, a, id) { return a + '="' + asset(id) + '"' + (a === 'src' ? ' data-blob="' + id + '"' : ''); });
  var t = document.createElement('template'); t.innerHTML = html; var frag = t.content;
  // stills that orbit on the Index are shown small: ask Readymag's image host for a small copy
  [].forEach.call(frag.querySelectorAll('a[data-still] img'), function (im) { var u = im.getAttribute('src') || ''; if (u.indexOf('rmcdn') > 0) im.setAttribute('src', u.replace(/\?w=(\d+)/, function (m, w) { return '?w=' + Math.min(+w, 480); })); });
  [].forEach.call(frag.querySelectorAll('a[data-go]'), function (a) { a.setAttribute('href', page.base + GO[a.getAttribute('data-go')] + '/'); });
  var binds = [], fors = [], evs = [], refs = [], Comp = def.make(DCLogic), inst = new Comp(), vals;
  compile(frag, binds, fors, evs, refs);
  function render() { vals = inst.renderVals(); apply(binds, vals);
    fors.forEach(function (f) { f.nodes.forEach(function (x) { if (x.parentNode) x.parentNode.removeChild(x); }); f.nodes = []; var items = get(vals, f.list) || [];
      items.forEach(function (it, ix) { var c = f.frag.cloneNode(true), b2 = [], sc = Object.create(vals); sc[f.as] = it; sc.$index = ix; compile(c, b2, [], [], []); apply(b2, sc);
        [].forEach.call(c.childNodes, function (x) { f.nodes.push(x); }); f.anchor.parentNode.insertBefore(c, f.anchor); }); }); }
  render(); inst.__r = render;
  evs.forEach(function (e) { e.el.addEventListener(e.type, function (ev) { var fn = get(vals, e.path); if (typeof fn === 'function') fn(ev); }); });
  host.appendChild(frag);
  refs.forEach(function (r) { var fn = get(vals, r.path); if (typeof fn === 'function') fn(r.el); });
  films(host);
  if (inst.componentDidMount) inst.componentDidMount();
}
// Films: every still that stands for a film is given the film itself, playing muted and looping. Readymag-hosted films stream; YouTube and Vimeo films are embedded.
function films(host) {
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var used = {}, hls = [];
  [].forEach.call(host.querySelectorAll('.t img[data-blob]'), function (img) { var tile = img.parentNode, id = img.getAttribute('data-blob'), f = FILM[id]; if (!f || !tile.querySelector('.tag')) return;
    if (Array.isArray(f)) { used[id] = used[id] || 0; f = f[Math.min(used[id]++, f.length - 1)]; }
    var css = 'position:absolute;inset:0;width:100%;height:100%;border:0;display:block;object-fit:cover;pointer-events:none';
    if (f.hls) { var v = document.createElement('video'); v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.autoplay = true; v.poster = img.src; v.style.cssText = css; tile.insertBefore(v, img.nextSibling); hls.push([v, f.hls]); }
    else { var fr = document.createElement('iframe'); fr.allow = 'autoplay; encrypted-media; picture-in-picture'; fr.title = img.alt; fr.loading = 'lazy'; fr.style.cssText = css;
      fr.src = f.yt ? 'https://www.youtube-nocookie.com/embed/' + f.yt + '?autoplay=1&mute=1&loop=1&playlist=' + f.yt + '&controls=0&playsinline=1&rel=0&modestbranding=1' : 'https://player.vimeo.com/video/' + f.vimeo + '?autoplay=1&muted=1&loop=1&controls=0&title=0&byline=0&portrait=0';
      tile.insertBefore(fr, img.nextSibling); } });
  if (!hls.length) return;
  var native = document.createElement('video').canPlayType('application/vnd.apple.mpegurl');
  function start() { hls.forEach(function (p) { var v = p[0]; if (native) v.src = p[1]; else if (window.Hls && Hls.isSupported()) { var h = new Hls({ capLevelToPlayerSize: true }); h.loadSource(p[1]); h.attachMedia(v); } var pr = v.play(); if (pr && pr.catch) pr.catch(function () {}); }); }
  if (native || window.Hls) start(); else { var s = document.createElement('script'); s.src = 'https://cdn.jsdelivr.net/npm/hls.js@1/dist/hls.min.js'; s.onload = start; document.head.appendChild(s); }
}
function boot() {
  if (document.getElementById('dsf')) return; var page = route(), def = PAGES[page.page] || PAGES.main;
  var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap'; document.head.appendChild(l);
  var st = document.createElement('style'); st.textContent = '#dsf{position:fixed;inset:0;z-index:2147483000;overflow:auto;-webkit-overflow-scrolling:touch;background:#0a0a0a;color:#fafaf7;text-align:left;font-size:16px;font-weight:400;font-style:normal;line-height:normal;letter-spacing:normal;text-transform:none}#dsf *{box-sizing:content-box}#dsf img,#dsf video,#dsf canvas{max-width:none}' + def.css; document.head.appendChild(st);
  var host = document.createElement('div'); host.id = 'dsf'; document.body.appendChild(host);
  host.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('a[data-go]'); if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey) return; e.preventDefault(); e.stopPropagation(); location.assign(a.href); });
  [].forEach.call(document.querySelectorAll('link[rel~="icon"],link[rel^="apple-touch-icon"]'), function (n) { n.parentNode.removeChild(n); });
  [['icon', 'favicon.ico', '', '32x32'], ['icon', 'favicon.svg', 'image/svg+xml', 'any'], ['apple-touch-icon', 'apple-touch-icon.png', '', '180x180']].forEach(function (i) { var k = document.createElement('link'); k.rel = i[0]; k.href = BASE + 'media/' + i[1]; if (i[2]) k.type = i[2]; k.setAttribute('sizes', i[3]); document.head.appendChild(k); });
  document.title = 'Daniel S. Finn, Motion Director: ' + TITLE[page.page]; mount(host, page);
}
__PAGES__
if (document.body) boot(); else document.addEventListener('DOMContentLoaded', boot);
})();

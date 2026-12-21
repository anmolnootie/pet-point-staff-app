"""Builds the installable app into ./site from app/Index.html + static/.
Run by GitHub on every push (see .github/workflows/deploy-app.yml). You can also run it yourself: python3 tools/build_pwa.py"""
import os, re, shutil, sys, json, datetime
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(root, 'app', 'Index.html'), encoding='utf-8').read()
ver = os.environ.get('GITHUB_SHA', 'local')[:7] + '-' + datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d%H%M')
HEAD = '''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#D7261E">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Pet Point">
<link rel="apple-touch-icon" href="icons/icon-192.png">
'''
SHIM = '''<script src="config.js"></script>
<script>
window.PP_VERSION = '%s';
/* Installable-app transport: same calls as the Apps Script page, sent over HTTPS to the Apps Script web app. */
(function () {
  function chain() {
    var ok = function () {}, bad = function () {};
    var o = { withSuccessHandler: function (f) { ok = f; return o; }, withFailureHandler: function (f) { bad = f; return o; },
      api: function (req) {
        var url = (window.PP_CONFIG || {}).apiUrl;
        if (!url || /PASTE/.test(url)) { ok({ ok: false, error: 'The app is not connected yet. Put the web app address in static/config.js.' }); return; }
        fetch(url, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(req), redirect: 'follow' })
          .then(function (r) { return r.json(); }).then(ok).catch(function () { bad(); });
      } };
    return o;
  }
  window.google = { script: { get run() { return chain(); } } };
  if ('serviceWorker' in navigator) window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () {}); });
  /* "New version" bar: checks version.json when the app opens, when it comes back to the front, and every 30 minutes. */
  var shown = false;
  function bar(v) {
    if (shown) return; shown = true;
    var d = document.createElement('div');
    d.style.cssText = 'position:fixed;left:12px;right:12px;bottom:100px;z-index:99;background:#171A21;color:#fff;border-radius:16px;padding:12px 14px;display:flex;gap:12px;align-items:center;font:600 14px system-ui,sans-serif;box-shadow:0 8px 28px rgba(0,0,0,.3)';
    d.innerHTML = '<span style="flex:1">A new version of the app is ready.</span><button style="border:0;border-radius:999px;padding:9px 16px;font:700 14px system-ui;background:#F15A29;color:#fff">Update</button>';
    d.querySelector('button').onclick = function () {
      var go = function () { location.reload(); };
      (window.caches ? caches.keys().then(function (ks) { return Promise.all(ks.map(function (k) { return caches.delete(k); })); }) : Promise.resolve()).then(go, go);
    };
    document.body.appendChild(d);
  }
  function check() {
    if (/^local|__/.test(window.PP_VERSION)) return;
    fetch('version.json?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.json(); })
      .then(function (v) { if (v && v.version && v.version !== window.PP_VERSION) bar(v); }).catch(function () {});
  }
  window.addEventListener('load', function () { setTimeout(check, 4000); });
  document.addEventListener('visibilitychange', function () { if (!document.hidden) check(); });
  setInterval(check, 30 * 60 * 1000);
})();
</script>
''' % ver
k = '<script>\n(function () {'
assert src.count(k) == 1 and src.count('<title>Pet Point Staff</title>') == 1, 'app/Index.html layout changed: the build markers were not found'
out = src.replace('<title>Pet Point Staff</title>', HEAD + '<title>Pet Point Staff</title>', 1).replace(k, SHIM + k, 1)
site = os.path.join(root, 'site')
shutil.rmtree(site, ignore_errors=True)
shutil.copytree(os.path.join(root, 'static'), site)
open(os.path.join(site, 'index.html'), 'w', encoding='utf-8').write(out)
json.dump({'version': ver}, open(os.path.join(site, 'version.json'), 'w'))
open(os.path.join(site, '.nojekyll'), 'w').write('')
print('built', ver, len(out), 'bytes')

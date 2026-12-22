#!/usr/bin/env python3
"""Build the iPad app from the claude.ai page's files.
Usage: python3 tools/build_app.py <folder with index.html, app.js, data/>
content.json is not touched here: it comes from the teacher's "Xuất nội dung cho ứng dụng iPad" button."""
import sys, shutil, pathlib, re, hashlib
src = pathlib.Path(sys.argv[1]); dst = pathlib.Path(__file__).resolve().parent.parent
shutil.copy(src / 'app.js', dst / 'app.js')
(dst / 'data').mkdir(exist_ok=True)
shutil.copy(src / 'data' / 'dict.json', dst / 'data' / 'dict.json')
h = (src / 'index.html').read_text(encoding='utf-8')
head = '''<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Học từ vựng">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#fbf3e4">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" href="icons/icon-192.png">
'''
h = re.sub(r'<meta name="claude:search"[^>]*>\n', '', h)
h = h.replace('<title>Vào học từ vựng điiiiii</title>', '<title>Học từ vựng</title>\n' + head, 1)
ver = hashlib.sha1((dst / 'app.js').read_bytes()).hexdigest()[:8]
h = h.replace('<script src="app.js"></script>', f'''<script>window.HTT_APP = 1;</script>
<script src="app.js?v={ver}"></script>
<script>if ('serviceWorker' in navigator) addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {{}}));</script>''', 1)
h = re.sub(r'<p class="ownerOnly" hidden><button[^\n]*appExp[^\n]*</p>\n', '', h)
h = h.replace('Từ vựng HSK và giáo trình do giáo viên nhập được lưu dùng chung, chỉ giáo viên sửa được.', 'Từ vựng HSK và giáo trình do giáo viên nhập, cập nhật mỗi khi cô gửi bản mới.')
assert 'HTT_APP' in h
(dst / 'index.html').write_text(h, encoding='utf-8')
sw = (dst / 'sw.js').read_text(encoding='utf-8')
(dst / 'sw.js').write_text(re.sub(r"const V = '[^']*';", f"const V = 'htt-{ver}';", sw), encoding='utf-8')
print('built', ver)

# Regenerează galeriile: inserează <img> din photos/<key>/ în index.html
import re,pathlib
p=pathlib.Path(__file__).parent;h=(p/'index.html').read_text()
for d in (p/'photos').iterdir():
    imgs=sorted(f for f in d.iterdir() if f.suffix.lower() in('.jpg','.jpeg','.png','.webp'))
    if not imgs: continue
    tags=''.join(f'<a data-lb href="photos/{d.name}/{f.name}"><img src="photos/{d.name}/{f.name}" loading="lazy"></a>' for f in imgs)
    h=re.sub(rf'(<div class="photos" id="ph-{d.name}">).*?(</div>)',lambda m:m.group(1)+tags+m.group(2),h,flags=re.S)
(p/'index.html').write_text(h)

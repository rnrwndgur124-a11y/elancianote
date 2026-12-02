#!/bin/bash
# 사용: bash /home/claude/elancia/tools/deploy.sh "커밋 메시지"
# 원본(/home/claude/elancia, 저장소 src 브랜치) → 빌드 → 점검 → main 브랜치(GitHub Pages)에 배포
set -e
MSG="${1:-update}"
cd /home/claude/elancia
python3 -c "import re;s=open('index.html').read();open('assets/site.css','w').write(re.search(r'<style>(.*?)</style>',s,re.S).group(1))"
python3 gen.py | tail -1
(python3 -m http.server 8765 >/dev/null 2>&1 &) ; sleep 1
OUT=$(timeout 280 python3 tools/audit.py 2>&1 | tail -5); echo "$OUT"
echo "$OUT" | grep -q "checked" || { echo "점검 실패 - 배포 중단"; exit 1; }
if [ ! -d /home/claude/elgh/.git ]; then git clone -q https://github.com/rnrwndgur124-a11y/elancianote /home/claude/elgh; fi
cd /home/claude/elgh && git checkout -q main && git pull -q origin main
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name CNAME ! -name .nojekyll -exec rm -rf {} +
cd /home/claude/elancia
DIRS=$(python3 -c "import re;s=open('gen.py').read();import glob,os;print(' '.join(sorted(d for d in os.listdir('.') if os.path.isfile(d+'/index.html') and d not in('_src','tools'))))")
cp -r *.txt index.html 404.html manifest.webmanifest favicon.svg favicon.ico apple-touch-icon.png img assets robots.txt sitemap.xml $DIRS /home/claude/elgh/
cd /home/claude/elgh && git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && timeout 200 git push -q origin main && git log --oneline -1
# 원본도 src 브랜치에 저장
cd /home/claude/elancia && git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "src: $MSG" && timeout 200 git push -q origin src || true
echo "배포 완료"

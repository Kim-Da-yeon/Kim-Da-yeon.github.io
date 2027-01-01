# -*- coding: utf-8 -*-
"""index.html 하나로 직무별 폴더(ml/ ds/ ai/)의 index.html을 재생성합니다.
사용: 저장소 루트에서  python build_roles.py
2026-12-07 직무 3개로 축소: 루트 = AI Engineer(기본), ds/ = Data Scientist, ml/ = ML Researcher.
예전 주소 nlp/ · av/ 는 이미 보낸 링크가 깨지지 않도록 ai/ 로 넘기는(2027-01-01 ai-engineer/ → ai/ 로 주소 변경, 옛 주소도 넘김) 안내 페이지로 만듭니다."""
import os, re, io

ROLES = {
    'ml':  {'name': 'ML Researcher',              'card': 'ML Researcher'},
    'ds':  {'name': 'Data Scientist',             'card': 'Data Scientist · 데이터 분석'},
    'cj':  {'name': 'AI Engineer', 'card': 'AI Engineer · Language AI', 'dir': 'ai'},
}

here = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(here, 'index.html'), encoding='utf-8').read()

for key, r in ROLES.items():
    d = r.get('dir', key)
    s = src
    # 1) 직무 고정 메타 (JS가 이 값을 읽어 ?role= 없이도 해당 직무로 렌더링)
    s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="role" content="%s">' % key, 1)
    # 2) 탭 제목 · OG · 상단 브랜드 · ID카드 부제
    s = s.replace('<title>김다연 · AI Engineer</title>', '<title>김다연 · %s</title>' % r['name'], 1)
    s = s.replace('<meta property="og:title" content="김다연 · AI Engineer">', '<meta property="og:title" content="김다연 · %s">' % r['name'], 1)
    s = s.replace('<meta name="description" content="김다연 · AI Engineer —', '<meta name="description" content="김다연 · %s —' % r['name'], 1)
    s = s.replace('<em>AI Engineer</em></a>', '<em>%s</em></a>' % r['name'], 1)
    s = s.replace('<link rel="canonical" href="https://kim-da-yeon.github.io/">', '<link rel="canonical" href="https://kim-da-yeon.github.io/%s/">' % d, 1)
    s = s.replace('<meta property="og:url" content="https://kim-da-yeon.github.io/">', '<meta property="og:url" content="https://kim-da-yeon.github.io/%s/">' % d, 1)
    # 2.5) 정적 자산(HTML에 직접 쓴 assets/ 경로)은 직무 폴더에서 한 단계 위를 가리키도록.
    #      JS가 그리는 그림 · 상세 이미지는 스크립트의 ROOT/A 상수가 알아서 ../ 를 붙인다.
    s = s.replace('src="assets/', 'src="../assets/').replace('href="assets/', 'href="../assets/')
    # 3) 직무별 페이지에서는 "다른 직무 기준으로 보기" 전환 링크 제거
    s = re.sub(r'\s*<div class="roleview">.*?</nav></div>', '', s, count=1, flags=re.S)
    os.makedirs(os.path.join(here, d), exist_ok=True)
    io.open(os.path.join(here, d, 'index.html'), 'w', encoding='utf-8').write(s)
    print('wrote %s/index.html' % d)

# 4) 합쳐진 예전 직무 주소 → AI Engineer 페이지로 이동
REDIRECT = """<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<title>김다연 · AI Engineer</title>
<link rel="canonical" href="https://kim-da-yeon.github.io/ai/">
<meta http-equiv="refresh" content="0; url=../ai/">
<script>location.replace('../ai/'+location.hash)</script>
</head><body><a href="../ai/">AI Engineer 페이지로 이동</a></body></html>
"""
for d in ('nlp', 'av', 'ai-engineer'):
    os.makedirs(os.path.join(here, d), exist_ok=True)
    io.open(os.path.join(here, d, 'index.html'), 'w', encoding='utf-8').write(REDIRECT)
    print('wrote %s/index.html (redirect)' % d)

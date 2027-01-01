#!/usr/bin/env python3
"""定时更新 Star / 粉丝数：GitHub API + B站公开接口；X 无免费 API，保留手动值。"""
import json, re, urllib.request, datetime, pathlib, os
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'maynor-wiki-stats','Accept':'application/vnd.github+json',**({'Authorization':f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get('GITHUB_TOKEN') else {})})
    with urllib.request.urlopen(req,timeout=30) as r: return json.load(r)
repos={'awesome-openclaw-tutorial':'xianyu110/awesome-openclaw-tutorial','gpt-codex':'xianyu110/gpt-codex','awesome-claudcode-tutorial':'xianyu110/awesome-claudcode-tutorial'}
stars={k:get(f'https://api.github.com/repos/{v}')['stargazers_count'] for k,v in repos.items()}
try:
    bili=get('https://api.bilibili.com/x/relation/stat?vmid=399102586')['data']['follower']
except Exception:
    bili=None
today=datetime.date.today().isoformat()
for path in ['public/index.html','public/llms.txt']:
    p=pathlib.Path(path); t=p.read_text()
    oc=f"{stars['awesome-openclaw-tutorial']:,}"
    t=re.sub(r'aria-label="[\d,]+"><span data-count="\d+" data-comma="1" aria-hidden="true">[\d,]+</span></div><div class="k">OpenClaw',
             f'aria-label="{oc}"><span data-count="{stars["awesome-openclaw-tutorial"]}" data-comma="1" aria-hidden="true">{oc}</span></div><div class="k">OpenClaw',t)
    t=t.replace('OpenClaw 中文教程（', 'OpenClaw 中文教程（')
    t=re.sub(r'(awesome-openclaw-tutorial（OpenClaw 中文教程）：)[\d,]+ Star', rf'\g<1>{oc} Star', t)
    t=re.sub(r'(OpenClaw 中文教程（)[\d,]+ Star', rf'\g<1>{oc} Star', t)
    t=re.sub(r'(Codex 教程站（)[\d,]+ Star', rf'\g<1>{stars["gpt-codex"]:,} Star', t)
    t=re.sub(r'(Claude Code 中文教程（)[\d,]+ Star', rf'\g<1>{stars["awesome-claudcode-tutorial"]:,} Star', t)
    if bili:
        bc=f"{bili:,}"
        t=re.sub(r'aria-label="[\d,]+"><span data-count="\d+" data-comma="1" aria-hidden="true">[\d,]+</span></div><div class="k">B 站粉丝',
                 f'aria-label="{bc}"><span data-count="{bili}" data-comma="1" aria-hidden="true">{bc}</span></div><div class="k">B 站粉丝',t)
        t=re.sub(r'(B 站账号 MaynorAI（space\.bilibili\.com/399102586）：)[\d,]+ 粉丝', rf'\g<1>{bc} 粉丝', t)
    t=re.sub(r'GitHub · \d{4}-\d{2}-\d{2}', f'GitHub · {today}', t)
    if bili: t=re.sub(r'MaynorAI · \d{4}-\d{2}-\d{2}', f'MaynorAI · {today}', t)
    p.write_text(t)
print(stars, bili, today)

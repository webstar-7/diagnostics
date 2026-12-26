# python3 build.py <app> : writes <app>/fr.js from i18n/common.fr.json + i18n/<app>.fr.json + patterns
import json,sys,os
B='/home/claude/i18n-build'
for app in sys.argv[1:]:
    R=f'/home/claude/{app}'
    os.makedirs(R+'/i18n',exist_ok=True)
    common=json.load(open('/home/claude/diagnostics/i18n/common.fr.json',encoding='utf-8'))
    if app!='diagnostics': json.dump(common,open(R+'/i18n/common.fr.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    own={}
    p=f'{R}/i18n/{app}.fr.json'
    if os.path.exists(p): own=json.load(open(p,encoding='utf-8'))
    d={**common,**own}
    out=("/* French for NYANSATEK "+app+" (built from i18n/*.fr.json by the NYANSATEK i18n builder; edit those, not this). */\n"
         "window.NT_FR = "+json.dumps(d,ensure_ascii=False,separators=(',',':'))+";\n"+open(B+'/patterns.fr.js',encoding='utf-8').read())
    mp=f'{R}/i18n/manual.fr.json'
    if os.path.exists(mp): out+="window.NT_MANUAL_FR = "+json.dumps(json.load(open(mp,encoding='utf-8')),ensure_ascii=False,separators=(',',':'))+";\n"
    open(R+'/fr.js','w',encoding='utf-8').write(out)
    print(app,len(d),'strings')

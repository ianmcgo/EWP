import json, os, sys

data = json.load(open('data.min.json'))
if os.path.exists('images.json'):
    imgs = json.load(open('images.json'))
    notes = json.load(open('image_notes.json')) if os.path.exists('image_notes.json') else {}
    n = 0
    for f in data['factions']:
        for u in f['units']:
            url = imgs.get(f['id'], {}).get(u['id'])
            if url and url.startswith(('https://www.manticgames.com/', 'https://vault.manticgames.com/', 'https://assets.myminifactory.com/')):
                u['img'] = url
                note = notes.get(f['id'], {}).get(u['id'])
                if note:
                    u['imgNote'] = note
                n += 1
    print('images attached:', n)
html = open('app.html').read()
html = html.replace('__DATA__', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
rules = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rules.json')))
html = html.replace('__RULES__', json.dumps(rules, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
base_dir = os.path.dirname(os.path.abspath(__file__))
import base64
def embed_maps(rules):
    for ch in rules['c']:
        for sec in ch['s']:
            if sec.get('img'):
                with open(os.path.join(base_dir, 'maps', sec['img']), 'rb') as f:
                    uri = 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode('ascii')
                sec['h'] = '<figure class="dzmap"><img src="' + uri + '" alt="Battlefield map for ' + sec['t'].replace('"', '') + '"></figure>' + sec['h']
                del sec['img']
    return rules
dz_rules = embed_maps(json.load(open(os.path.join(base_dir, 'deadzone_rules.json'))))
html = html.replace('__DZRULES__', json.dumps(dz_rules, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
ff_rules = embed_maps(json.load(open(os.path.join(base_dir, 'firefight_rules.json'), encoding='utf-8')))
ff_units = json.load(open(os.path.join(base_dir, 'ff_units.json'), encoding='utf-8'))
ff_imgs = json.load(open(os.path.join(base_dir, 'ff_images.json'), encoding='utf-8'))
for fid, units in ff_units.items():
    for u in units:
        if ff_imgs.get(fid, {}).get(u['name']):
            u['img'] = ff_imgs[fid][u['name']]
html = html.replace('__FFUNITS__', json.dumps(ff_units, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
html = html.replace('__FFRULES__', json.dumps(ff_rules, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
dz_teams = json.load(open(os.path.join(base_dir, 'dz_teams.json'), encoding='utf-8'))
dz_imgs = json.load(open(os.path.join(base_dir, 'dz_images.json'), encoding='utf-8'))
n_dz = 0
for fid, units in dz_teams.get('catalogue', {}).items():
    for u in units:
        url = dz_imgs.get(fid, {}).get(u['name'].split(' (')[0])
        if url and url.startswith(('https://', 'images/')):
            u['img'] = url
            n_dz += 1
print('deadzone images attached:', n_dz)
dz_dice = json.load(open(os.path.join(base_dir, 'dz_dice.json'), encoding='utf-8'))
def dz_dice_uri(rel):
    with open(os.path.join(base_dir, '..', 'images', 'dice', rel), 'rb') as f:
        return 'data:image/png;base64,' + base64.b64encode(f.read()).decode('ascii')
for fc in dz_dice['faces']:
    fc['img'] = dz_dice_uri(fc['img'])
for fid, fs in dz_dice['factions'].items():
    fs['img'] = {k: dz_dice_uri(v) for k, v in fs.get('img', {}).items()}
html = html.replace('__DZDICE__', json.dumps(dz_dice, ensure_ascii=False, separators=(',', ':')))
html = html.replace('__DZTEAMS__', json.dumps(dz_teams, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
import datetime
ver = json.load(open(os.path.join(base_dir, 'version.json')))
stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%d %b %Y %H:%M UTC')
html = html.replace('__VERSION__', 'v' + ver['v'] + ' · ' + stamp)
out = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
open(out, 'w', encoding='utf-8').write(html)
print(out, len(html), 'bytes')

# One combined wiki page, built from the articles and the army data.
wiki = open(os.path.join(base_dir, 'wiki.tpl.html'), encoding='utf-8').read()
articles = json.load(open(os.path.join(base_dir, 'wiki_articles.json'), encoding='utf-8'))
entities = json.load(open(os.path.join(base_dir, 'wiki_entities.json'), encoding='utf-8'))
articles = articles + entities
missing_src = [x['slug'] for x in articles if not x.get('src')]
if missing_src:
    raise SystemExit('wiki pages without src: ' + ', '.join(missing_src))
def js(v):
    return json.dumps(v, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
wiki = wiki.replace('__DATA__', js(data))
wiki = wiki.replace('__DZTEAMS__', js({'factions': dz_teams['factions'], 'catalogue': dz_teams['catalogue']}))
wiki = wiki.replace('__DZGLOSS__', js(dz_rules['g']))
wiki = wiki.replace('__WIKI_ARTICLES__', js(articles))
wiki_out = os.path.join(os.path.dirname(os.path.abspath(out)), 'wiki.html')
open(wiki_out, 'w', encoding='utf-8').write(wiki)
print(wiki_out, len(wiki), 'bytes')

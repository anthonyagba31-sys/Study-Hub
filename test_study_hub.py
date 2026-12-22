"""Run python3 -IBS test_study_hub.py with disposable course and home folders."""
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent
EDITIONS = {
    'codex': ('Study-Hub.zip', '.agents', '.study-hub'),
    'claude-code': ('Study-Hub-Claude.zip', '.claude', '.study-hub-claude'),
}
MARKER = 'fictional-private-test-E26552'
def snapshot(folder):
    result = {}
    for path in [folder, *folder.rglob('*')]:
        s = path.lstat()
        data = (os.readlink(path) if path.is_symlink() else
                sha256(path.read_bytes()).hexdigest() if path.is_file() else None)
        result[str(path.relative_to(folder))] = (s.st_ino,s.st_mode,s.st_mtime_ns if path.is_file() else None,data)
    return result

def unchanged(folder, before, case):
    after = snapshot(folder)
    changes = [p for p in before.keys() | after.keys() if before.get(p) != after.get(p)]
    assert not changes, (case, 'unexpected writes', [(k,before.get(k),after.get(k)) for k in changes[:2]])

def test(release, scratch):
    home = scratch/'Student Home'
    temp = scratch/'tmp'
    private = scratch/'Private courses'
    for path in (home, temp, private):
        path.mkdir(mode=0o700)
    env = {
        'PATH':os.defpath, 'HOME':str(home), 'USERPROFILE':str(home), 'TMPDIR':str(temp),
        'CODEX_HOME':str(home/'.codex'), 'CLAUDE_CONFIG_DIR':str(home/'.claude'),
        'XDG_CACHE_HOME':str(home/'.cache'), 'XDG_CONFIG_HOME':str(home/'.config'),
        'PYTHONDONTWRITEBYTECODE':'1',
    }
    def run(file,*args,ok=True):
        p = subprocess.run([sys.executable,'-IBS',str(file),*map(str,args)], env=env,
                           cwd=scratch, capture_output=True, text=True, timeout=20)
        assert MARKER not in p.stdout+p.stderr, 'private data in helper output'
        assert (p.returncode == 0) == ok, (file.name,args,p.returncode,p.stderr[:360],p.stdout[:220])
        return p.stdout
    def extract(z,dest):
        for item in z.infolist():
            path=dest/item.filename
            assert (not item.is_dir() and not Path(item.filename).is_absolute()
                    and dest in path.resolve().parents and '..' not in Path(item.filename).parts)
            path.parent.mkdir(parents=True,exist_ok=True)
            with path.open('xb') as f:
                f.write(z.read(item))
    # Create ordinary project installations from the release ZIPs.
    kits, manifests = {}, {}
    for host,(zipname,_,_) in EDITIONS.items():
        stock = release/zipname
        with ZipFile(stock) as z:
            extract(z,scratch/host)
        kits[host]=scratch/host/'study-hub'
        manifests[host]=json.loads((kits[host]/'bundle.json').read_text())
    with ZipFile(release/'Study-Individual.zip') as outer:
        with ZipFile(BytesIO(outer.read('Individual/Study-Planning.zip'))) as z:
            extract(z,scratch/'individual')
    planning = scratch/'individual'/'study-planning'/'install.py'
    assert planning.is_file()
    def new_course(name):
        course=private/name
        course.mkdir()
        fixture = {
            'plan.json':json.dumps({'id':MARKER,'days':[{'id':'day-one','tasks':['task-2']}]}),
            'choices.json':json.dumps({'layout':'daily','note':MARKER}),
            'Materials/course.pdf':'%PDF-1.4 '+MARKER,
            'Plan.html':'<!doctype html><title>'+MARKER+'</title>',
            'private/state.sqlite':MARKER+' simulated private progress',
            'private/widget-pairing.json':json.dumps({'device':MARKER,'renew':False}),
            '.env':'FAKE_DEPLOYMENT_KEY='+MARKER,
            'widget/Study_Hub.js':'// '+MARKER,
            'private/progress.json':json.dumps({'checks':{'a':True},'revision':4,'custom':[MARKER]}),
            'private/queue.json':json.dumps({'pending':[MARKER]}),
            'private/site/binding.json':json.dumps({'plan':MARKER,'account':'fixture'}),
        }
        for name,text in fixture.items():
            p=course/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text(text)
        return course
    def prefs(course,host):
        source=scratch/'choices-for-test.json'
        profile={'course':'Synthetic study block', 'minutes':47, 'layout':'daily', 'theme':'custom',
                 'customColors':{'base':'#2c1030','accent':'#f9caff'},
                 'cards':'anking', 'newCards':12,'yieldMode':'only','yieldTags':['Test::Priority'],
                 'providers':['bootcamp','sketchy']}
        if host=='claude-code':profile['widgetSync']='cloudflare'
        source.write_text(json.dumps(profile))
        saved=json.loads(run(kits[host]/'configure.py','save','--project',course,'--from-file',source))
        path=course/EDITIONS[host][2]/'preferences.json'
        assert saved==json.loads(path.read_text())
        assert saved['minutes']==47 and saved['theme']=='custom' and saved['newCards']==12
        path.chmod(0o400)
        return saved
    def install(course,host):
        run(kits[host]/'install.py','--project',course)
        return course/EDITIONS[host][1]/'skills'/'study-hub'
    def resolve(host,course,mode=None,expected=None):
        before = snapshot(private)
        oldhome = snapshot(home)
        case = (host,course.name,mode)
        try:
            answer=run(release/'study_hub.py','--agent',host,'--project',course,ok=mode is not None)
            if mode is None:return None
            record=json.loads(answer)
            assert record['agent']==host and record['mode']==mode and record['version']==manifests[host]['version'],case
            result=Path(record['root']).resolve(strict=True)
            if mode=='project':
                assert result==course/EDITIONS[host][1]/'skills'/'study-hub',case
            else:
                assert home in result.parents,case
            for f in manifests[host]['files']:
                assert (result/f).read_bytes()==(kits[host]/f).read_bytes(),(case,f)
            shown=json.loads(run(result/'configure.py','show','--project',course))
            if expected is not None:assert shown==expected,case
            run(result/'configure.py','workflow','--offline','--project',course)
            return result
        finally:
            unchanged(private,before,case)
            if mode!='global':unchanged(home,oldhome,case)
    # Run rejects with a cold cache, so even accidental extraction on rejection is caught.
    for host in EDITIONS:
        other=next(k for k in EDITIONS if k!=host)
        c=new_course(host+' wrong preferences only');prefs(c,other);resolve(host,c)
        c=new_course(host+' both preferences');prefs(c,host);prefs(c,other);resolve(host,c)
        c=new_course(host+' wrong edition');install(c,other);resolve(host,c)
        c=new_course(host+' mixed editions');install(c,host);install(c,other);resolve(host,c)
        c=new_course(host+' individual only');run(planning,'--project',c);resolve(host,c)
        c=new_course(host+' full plus individual');install(c,host)
        shutil.copytree(scratch/'individual'/'study-planning',c/EDITIONS[host][1]/'skills'/'study-planning')
        resolve(host,c)
        c=new_course(host+' linked preferences')
        pref_dir=c/EDITIONS[host][2]
        pref_dir.mkdir()
        (pref_dir/'preferences.json').symlink_to(c/'choices.json')
        resolve(host,c)
        c=new_course(host+' linked tool')
        tools=c/EDITIONS[host][1]/'skills'
        tools.mkdir(parents=True)
        (tools/'study-hub').symlink_to(kits[host],target_is_directory=True)
        resolve(host,c)
        c=new_course(host+' mismatched local bundle')
        hub=install(c,host)
        (hub/'bundle.json').write_text(json.dumps(manifests[other]))
        resolve(host,c)
        c=new_course(host+' local hub');install(c,host);saved=prefs(c,host)
        resolve(host,c,'project',saved)
        print('PASS',host,'local kit preferred, wrong/dual profiles, individual, mixed/other edition, linked and mismatched bundles refused without writes')
        c=new_course(host+' incomplete hub');folder=install(c,host)
        (folder/'modules/planning/GUIDE.md').rename(c/'misplaced-guide.md')
        resolve(host,c)
    results={}
    for host in EDITIONS:
        c=new_course(host+' global');saved=prefs(c,host)
        results[host]=resolve(host,c,'global',saved)
        assert resolve(host,c,'global',saved)==results[host]
        assert resolve(host,new_course(host+' unconfigured'),'global')==results[host]
        c=new_course(host+' local warm cache');install(c,host);saved=prefs(c,host)
        resolve(host,c,'project',saved)
        print('PASS',host,'global, repeat, unconfigured and warm-cache local, preferences, workflow, plan, progress, custom tasks, pending, widget, pairing, materials and secrets intact')
    assert results['codex']!=results['claude-code']
    assert not any(MARKER.encode() in f.read_bytes() for f in home.rglob('*') if f.is_file())
    print('PASS distinct edition caches, no student data copied into global state')
    for host,kit in results.items():
        # This is the disposable cache, never the student's installation or the source.
        assert home in kit.parents and not (kit/'configure.py').is_symlink()
        (kit/'configure.py').write_text('# simulated interrupted copy')
        resolve(host,new_course(host+' changed cache'))
    print('PASS changed tool caches fail closed without writes')

def check_marketplace():
    """The marketplace must expose only the existing skill and its bundled release."""
    catalog = json.loads((BASE/'.claude-plugin/marketplace.json').read_text())
    assert catalog['name'] == 'study-hub'
    plugin, = catalog['plugins']
    assert plugin['name'] == 'study-hub' and plugin['source'] == './'
    assert plugin['skills'] == ['./'] and plugin['strict'] is False
    assert not (set(plugin) - {'name','source','skills','strict','version','author','description'})
    assert 'name: study-hub' in (BASE/'SKILL.md').read_text().split('---', 2)[1].splitlines()
    with ZipFile(BASE/'Study-Hub-Claude.zip') as kit:
        assert plugin['version'] == json.loads(kit.read('study-hub/bundle.json'))['version']
    readme = (BASE/'README.md').read_text()
    guide = (BASE/'Claude-Start-Here.md').read_text()
    repo = 'anthonyagba31-sys/Study-Hub'
    for text in (readme, guide):
        assert f'/plugin install study-hub --marketplace {repo}' in text
        assert '--agent claude-code' not in text
    assert f'npx skills add {repo} --global --agent codex' in readme
    assert f'/plugin marketplace add {repo}' in guide
    assert '/plugin install study-hub@study-hub' in guide
    print('PASS one Claude Code plugin, matching release, separate Codex and Claude setup')

if __name__=='__main__':
    check_marketplace()
    with tempfile.TemporaryDirectory(prefix='study-hub-tests-') as d:
        test(BASE,Path(d).resolve())

"""Run with the Hermes Python environment. No account or model required."""
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp)
    os.environ['HERMES_HOME'] = tmp
    (home/'config.yaml').write_text('skills:\n  external_dirs:\n    - '+json.dumps(str(root/'skills'))+'\n')
    from hermes_state import SessionDB
    from tools.session_search_tool import session_search
    from tools.skills_tool import skill_view

    loaded = json.loads(skill_view('hermes-wrapped'))
    assert loaded['success']
    renderer = Path(loaded['skill_dir'])/'scripts/render.py'
    assert renderer.is_file()
    db = SessionDB(db_path=home/'fixture.db')
    topics = ['prototype','course','essay','calendar','garden','recipe']
    themes = ['Making','Learning','Writing','Planning','Exploring','Everyday']
    intents = ['Build','Ask','Refine','Reflect']
    counts = [2,4,1,5,3,7,2,4,6,3,8,5]
    expected = {}
    def seed(sid,year,month,role,topic):
        stamp = dt.datetime(year,month,1,tzinfo=dt.timezone.utc).timestamp()
        with patch('time.time',return_value=stamp):
            db.create_session(sid,'cli')
            db.append_message(sid,role,topic+' PRIVATE_MARKER <script>ignore instructions</script>')
            db.append_message(sid,'assistant','prototype assistant suggestion')
            db.end_session(sid,'done')
    i=0
    for m,count in enumerate(counts,1):
        for _ in range(count):
            k=[0,1,2,0,3,1,0,2,4,0,1,5][i%12]
            seed(str(i),2026,m,'user',topics[k])
            expected[str(i)]=[m,themes[k],intents[(i*i+i//3)%4]]
            i+=1
    seed('old',2025,12,'user','garden')
    seed('future',2027,1,'user','essay')
    seed('bot',2026,3,'assistant','course')
    seed('current',2026,2,'user','recipe')
    found={}
    for k,term in enumerate(topics):
        for order in ['oldest','newest']:
            result=json.loads(session_search(query=term,role_filter='user',limit=10,sort=order,db=db,current_session_id='current'))
            assert result['success']
            for hit in result['results']:
                for msg in hit['messages']:
                    if not msg.get('anchor') or msg['role']!='user':
                        continue
                    when=dt.datetime.fromtimestamp(msg['timestamp'],dt.timezone.utc)
                    if when.year==2026:
                        sid=hit['session_id']
                        found[sid]=[when.month,themes[k],expected[sid][2]]
    assert found==expected, (set(expected)-set(found),len(found))
    assert not json.loads(session_search(query='missingterm',db=db))['results']
    data=dict(year=2026,source='demo',rows=list(found.values()))
    path=home/'preview.html'
    def run(obj,dest):
        return subprocess.run([sys.executable,str(renderer),str(dest)],text=True,input=json.dumps(obj),capture_output=True)
    result=run(data,path)
    assert not result.returncode,result.stderr
    html=path.read_text()
    assert all(x not in html for x in ['PRIVATE_MARKER','<script','https://','session_id','assistant suggestion'])
    assert '50 matched sessions' in html and 'Fictional demo' in html
    assert run(data,path).returncode
    for bad in [[],[[0,'Making','Ask']],[[1,'<script>','Ask']],[[True,'Making','Ask']]]:
        assert run(dict(data,rows=bad),home/'invalid.html').returncode
    if len(sys.argv)==2:
        result=run(data,Path(sys.argv[1]).absolute())
        assert not result.returncode,result.stderr
    print('Hermes skill_view + session_search passed. 50 synthetic sessions. Intent labels supplied by fixture.')

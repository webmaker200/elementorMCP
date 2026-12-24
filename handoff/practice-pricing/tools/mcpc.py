"""Minimal client for the practice site's MCP server. Auth is read from ~/.claude.json, never printed."""
import json,os,subprocess,time,tempfile
C=json.load(open(os.path.expanduser('~/.claude.json')))['mcpServers']['practice-site-elementor']
D=tempfile.mkdtemp(prefix='mcp')
cfg=D+'/c'; open(os.open(cfg,os.O_CREAT|os.O_WRONLY,0o600),'w').write('header = "Authorization: %s"\n'%C['headers']['Authorization'])
import atexit,shutil; atexit.register(lambda:shutil.rmtree(D,True))
sid=None
class Blocked(Exception): pass
def post(body,t=60):
    json.dump(body,open(D+'/b','w'))
    cmd=['curl','-sS','-m',str(t),'-K',cfg,'-D',D+'/h','-H','Content-Type: application/json','-H','Accept: application/json, text/event-stream','--data-binary','@'+D+'/b',C['url']]
    if sid: cmd+=['-H','Mcp-Session-Id: '+sid,'-H','MCP-Protocol-Version: 2025-06-18']
    for i in range(4):   # a few spaced retries only; if the firewall keeps refusing we stop
        r=subprocess.run(cmd,capture_output=True,text=True)
        if 'Imunify360' not in r.stdout: return r.stdout
        time.sleep(4*(i+1))
    raise Blocked('firewall refused 4 times')
def init():
    global sid; sid=None
    post({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"claude-code","version":"1"}}})
    sid=[l.split(':',1)[1].strip() for l in open(D+'/h') if l.lower().startswith('mcp-session-id')][0]
    post({"jsonrpc":"2.0","method":"notifications/initialized"})
def call(name,args,t=60):
    if not sid: init()
    s=post({"jsonrpc":"2.0","id":9,"method":"tools/call","params":{"name":name,"arguments":args}},t)
    d=json.loads(s)
    if 'error' in d: raise RuntimeError(json.dumps(d['error'])[:1500])
    x=''.join(c.get('text','') for c in d['result'].get('content',[]))
    if d['result'].get('isError'): raise RuntimeError(x[:2500])
    try: return json.loads(x)
    except Exception: return x

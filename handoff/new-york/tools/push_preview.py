"""Write build/ny_data.json to the password-protected preview copy (states post 412176) for screenshots."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
POST = int(sys.argv[1]) if len(sys.argv) > 1 else 412176
data = json.load(open(os.path.join(HERE, '..', 'build', 'ny_data.json')))
body = '/tmp/claude-0/_ny_prev.json'
json.dump({'meta': {'_elementor_data': json.dumps(data, ensure_ascii=False)}}, open(body, 'w'), ensure_ascii=False)
r = subprocess.run(['curl', '-sS', '-m', '300', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                    '--data-binary', '@' + body, mcp.API + f'wp/v2/states/{POST}?_fields=id,status'], capture_output=True, text=True)
os.remove(body)
print(r.stdout[:200])
back = json.loads(mcp.rest('GET', f'wp/v2/states/{POST}?context=edit&_fields=meta')['meta']['_elementor_data'])
print('stored ok', back == data)

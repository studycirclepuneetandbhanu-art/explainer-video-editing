import json,re,base64,glob
t=open('pk/x_3sln-donki-lle-voice-multi-0.1.1/package/voice.js').read()
v=json.loads(re.search(r'export default (\{.*\});',t,re.S).group(1))
for n,f in v['files'].items():
    b=b''
    for p in f['parts']:
        m=re.match(r'@3sln/(.+)@0\.1\.1/(.*)',p)
        s=open(f'pk/x_3sln-{m[1]}-0.1.1/package/{m[2]}').read()
        b+=base64.b64decode(s[s.index('"')+1:s.rindex('"')])
    assert len(b)==f['size'],n; open('vm/'+n,'wb').write(b)
print('ok')

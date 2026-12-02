import re,sys,html
f=sys.argv[1]
s=open(f,encoding='utf-8',errors='replace').read()
s=re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>',' ',s)
s=re.sub(r'(?is)<!--.*?-->',' ',s)
s=re.sub(r'(?is)<br[^>]*>','\n',s)
s=re.sub(r'(?is)</(p|div|h1|h2|h3|h4|li|tr|section)>','\n',s)
s=re.sub(r'(?s)<[^>]+>',' ',s)
s=html.unescape(s)
s=re.sub(r'[ \t\xa0]+',' ',s)
s=re.sub(r'\n\s*\n+','\n',s)
print('\n'.join(l.strip() for l in s.split('\n') if l.strip()))

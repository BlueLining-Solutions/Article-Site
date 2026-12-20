from pathlib import Path
from html.parser import HTMLParser
import re, sys
root=Path(__file__).parent
files=sorted(root.glob('*.html'))
assert len(files)==14, f'expected 14 html files, got {len(files)}'
for f in files:
    text=f.read_text(encoding='utf-8')
    assert '<title>' in text and '</title>' in text, f'missing title: {f.name}'
    assert 'name="description"' in text, f'missing description: {f.name}'
    assert 'styles.css' in text, f'missing css: {f.name}'
    for href in re.findall(r'href="([^"]+)"', text):
        if href.startswith(('http://','https://','#','mailto:')): continue
        assert (root/href).exists(), f'broken link {href} in {f.name}'
articles=[f for f in files if f.name!='index.html']
for f in articles:
    text=f.read_text(encoding='utf-8')
    assert text.count('https://bluelinings.gumroad.com/l/muukur')==1, f'CTA count issue: {f.name}'
    assert 'Test yourself' in text, f'missing test-yourself callout: {f.name}'
    assert any(domain in text for domain in ('learn.microsoft.com','haveibeenpwned.com','cyber.gov.au','support.microsoft.com','support.google.com')), f'missing primary source: {f.name}'
sm=(root/'sitemap.xml').read_text(encoding='utf-8')
assert sm.count('<url>')==14, 'sitemap count mismatch'
print(f'Validated {len(files)} HTML files, internal links, titles, descriptions, article CTAs and sitemap entries.')

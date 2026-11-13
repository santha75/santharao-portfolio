# Hero: replace the −25% proof strip with a "Recent clients" logo row (latest launch first),
# drop the duplicate "Shipped for" text line, and mark The Smile Gallery as live (thesmilegalleries.com).
import re
ROOT = 'D:/santharao-portfolio/'
html = open(ROOT + 'index-v3.html', encoding='utf-8', newline='').read()
NL = '\r\n' if '\r\n' in html else '\n'

def sub1(s, pattern, new):
    out, n = re.subn(pattern, lambda m: new, s, count=1, flags=re.S)
    assert n == 1, pattern
    return out

NEWTAB = '<span class="v3-sr"> (opens in a new tab)</span>'
CLIENTS = NL.join([
    '<div class="v3-clients reveal" role="group" aria-labelledby="v3-clients-k">',
    '            <span class="v3-clients-k" id="v3-clients-k">Recent clients</span>',
    '            <ul class="v3-clients-row">',
    f'              <li><a href="https://thesmilegalleries.com/" target="_blank" rel="noopener"><img src="assets/img/v4/logos/smile-galleries.svg" alt="The Smile Gallery" width="117" height="37">{NEWTAB}</a></li>',
    '              <li><a href="case-brightcone.html"><img src="assets/img/v3/logos/brightcone.webp" alt="Brightcone.ai, case study" width="132" height="25"></a></li>',
    '              <li><a href="#w-onlinecompiler"><img src="assets/img/v4/logos/onlinecompiler.svg" alt="OnlineCompiler.io" width="134" height="26"></a></li>',
    '              <li><a href="#w-theskillsite"><img src="assets/img/v4/logos/theskillsite.webp" alt="The Skill Site" width="86" height="30"></a></li>',
    '            </ul>',
    '          </div>'])
html = sub1(html, r'<a class="hero-proof reveal" href="case-brightcone\.html">.*?</a>', CLIENTS)
html = sub1(html, r'\s*<span class="hero-for"><i>Shipped for</i>.*?</span>(</p>)', r'\1' if False else '</p>')

# The Smile Gallery is live: the websites tile links to it instead of "In progress"
a = html.index('id="w-smile"'); b = html.index('</article>', a)
tile = html[a:b]
tile = sub1(tile, r'<span class="v3-status">[^<]*</span>',
            '<a class="wcard-link" href="https://thesmilegalleries.com/" target="_blank" rel="noopener noreferrer" aria-label="Visit website: The Smile Gallery (opens in a new tab)">Visit website <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg></a>')
html = html[:a] + tile + html[b:]
open(ROOT + 'index-v3.html', 'w', encoding='utf-8', newline='').write(html)
print('ok')

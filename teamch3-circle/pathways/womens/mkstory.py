"""Women's pathways Instagram Story, 1080x1920. Keeps text clear of Instagram's top 250px and bottom 340px. Needs brand fonts in ./f/. Then: node story.js"""
import re
s=open('LPGAInstagram.html').read()
head=s[:s.index('<body>')+6]
logo=re.search(r'<div style="position: relative; width: 286\.3px.*?TeamCH3\.com</div>\n</div>',s,re.S).group(0)
rows=[("LPGA","Home base: TeamFLO","Last year, two stages came to Florida."),
("LET","Fall base: CH3 Dubai","Last final qualifier: December, in Marrakech."),
("Asia","Summer base: CH3 Thailand","Korea, China and Thailand qualifiers.")]
h=''.join(f'<div style="display:grid;grid-template-columns:230px 1fr;align-items:center;gap:24px;padding:20px 0;border-top:2px solid #4A5D6C"><div style="font:400 84px/1.1 Anton;color:#F47C67;text-transform:uppercase">{a}</div><div><div style="font:700 52px/1.1 \'Barlow Condensed\'">{b}</div><div style="font-size:34px;line-height:1.3;margin-top:8px">{c}</div></div></div>' for a,b,c in rows)
open('Story.html','w').write(head+f'''<div style="width:1080px;height:1920px;box-sizing:border-box;overflow:hidden;background:#1C2A36;color:#fff;font-family:Barlow;padding:250px 80px 340px;display:flex;flex-direction:column;justify-content:space-between;position:relative">
<div style="position:absolute;left:0;top:0;width:100%;height:16px;background:#E04E39"></div><div style="position:absolute;left:0;bottom:0;width:100%;height:16px;background:#E04E39"></div>
<div style="display:flex;justify-content:space-between;align-items:center"><div style="font:600 42px/1.15 'Barlow Condensed';color:#F47C67">TeamFLO<br>2027 pathways</div>{logo}</div>
<div><h1 style="margin:0;font:400 128px/1.04 Anton;text-transform:uppercase">Women’s<br>pathways</h1>
<p style="margin:14px 0 0;font-size:38px;line-height:1.35">Three routes onto a women’s tour, each with<br>its own home base.</p></div>
<div>{h}<div style="border-top:2px solid #4A5D6C;padding-top:18px;font-size:32px;line-height:1.3">No data yet on most of the next qualifying dates, sites and fees.</div></div>
<div style="background:#E04E39;padding:20px 30px;text-align:center;font:700 48px/1.15 'Barlow Condensed'">See all three in our latest post</div>
</div></body></html>''')

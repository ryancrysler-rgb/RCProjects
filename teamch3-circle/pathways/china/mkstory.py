"""China Pathway Instagram Story, 1080x1920. Keeps text clear of Instagram's top 250px and bottom 340px."""
import re
s=open('ChinaInstagram.html').read()
head=s[:s.index('<body>')+6]
m=re.search(r'<div style="position: relative; width: 286\.3px.*?TeamCH3\.com</div>\n</div>',s,re.S); logo=m.group(0)
steps=[("Jan – May","Build the game at TeamFLO"),("Summer","Train at CH3 Thailand"),("Aug 23 – 29","China Tour at Robinswood"),("Oct – Jan","China Tour Q-School, Hainan"),("2028","Play for a DP World Tour card")]
rows=''.join(f'<div style="display:grid;grid-template-columns:290px 1fr;align-items:center;gap:20px;padding:20px 0;border-top:2px solid #4A5D6C"><div style="font:700 50px/1.1 \'Barlow Condensed\';color:#F47C67">{a}</div><div style="font:700 50px/1.1 \'Barlow Condensed\'">{b}</div></div>' for a,b in steps)
open('Story.html','w').write(head+f'''<div style="width:1080px;height:1920px;box-sizing:border-box;overflow:hidden;background:#1C2A36;color:#fff;font-family:Barlow;padding:250px 80px 340px;display:flex;flex-direction:column;justify-content:space-between;position:relative">
<div style="position:absolute;left:0;top:0;width:100%;height:16px;background:#E04E39"></div><div style="position:absolute;left:0;bottom:0;width:100%;height:16px;background:#E04E39"></div>
<div style="display:flex;justify-content:space-between;align-items:center"><div style="font:600 42px/1.15 'Barlow Condensed';color:#F47C67">TeamFLO<br>2027 pathways</div>{logo}</div>
<div><h1 style="margin:0;font:400 142px/1.04 Anton;text-transform:uppercase">The China<br>pathway</h1>
<p style="margin:18px 0 0;font-size:40px;line-height:1.35">Top the China Tour and you can take a<br>DP World Tour card.</p></div>
<div>{rows}</div>
<div style="background:#E04E39;padding:20px 30px;text-align:center;font:700 48px/1.15 'Barlow Condensed'">Full handout in our latest post</div>
</div></body></html>''')

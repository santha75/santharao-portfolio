# Brightcone case-study screens → assets/img/v3/case/brightcone/*.webp (1440 wide).
# Approvals: personal email lines are blurred. Originals are only read.
import os
from PIL import Image, ImageFilter

SRC = 'D:/downloads/'
OUT = r'D:\santharao-portfolio\assets\img\v3\case\brightcone'
os.makedirs(OUT, exist_ok=True)
SHOTS = {
    'superadmin': ('bc_super_admin.png', None),
    'today': ('bc_screens_claude/bc_admin_todays_1440_horizontal.png', None),
    'workqueue': ('bc_screens_claude/bc_admin_workqueue_1440_horizontal.png', None),
    'chat': ('bc_screens_claude/bc_admin_helpdesk_chats-2.png', None),
    'tickets': ('bc_screens_claude/bc_admin_helpdesk_tickets.png', None),
    'approvals': ('bc_screens_claude/bc_admin_helpdesk_pendings.png', None),
    'credentials': ('bc_screens_claude/bc_admin_helpdesk_credentails.png', None),
    'candidates': ('bc_screens_claude/Recuritment - Jobs- Candidates.png', None),
    'queue': ('bc_screens_claude/Recuritment- My Queue.png', None),
    'insights': ('bc_screens_claude/Recuritment - Jobs- Insights.png', None),
    'agents': ('bc_sales/brightcone_sales_agents.png', (150, 0, 1790, 1150)),
}
BLUR = {'approvals': [(320, 283, 505, 302), (706, 283, 865, 302), (1090, 283, 1245, 302), (320, 501, 475, 520)]}

for name, (f, crop) in SHOTS.items():
    im = Image.open(SRC + f).convert('RGB')
    if crop: im = im.crop(crop)
    for box in BLUR.get(name, []):
        im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(5)), box[:2])
    if im.width != 1440:
        im = im.resize((1440, round(im.height * 1440 / im.width)), Image.LANCZOS)
    p = os.path.join(OUT, name + '.webp')
    im.save(p, 'WEBP', quality=84, method=6)
    print(name, im.size, os.path.getsize(p) // 1024, 'KB')

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import struct

W, H = 1080, 1920
OUT = Path(r"C:\Users\Administrator\Documents\Codex\2026-07-15\codex\outputs")
OUT.mkdir(exist_ok=True)

BG, PAPER, INK, MUTED, CORAL, PEACH, WHITE, LINE = '#f4ede8', '#fffaf6', '#263240', '#83909a', '#ff7a65', '#ffdcd1', '#ffffff', '#efe5de'

def font(size, bold=False):
    path = r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc"
    return ImageFont.truetype(path, size)

im = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(im)

def rr(box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)
def txt(x, y, text, size, color=INK, bold=False, anchor=None):
    d.text((x,y), text, font=font(size,bold), fill=color, anchor=anchor)
def pill(x,y,w,h,text,active=False):
    rr((x,y,x+w,y+h),h//2, INK if active else WHITE)
    txt(x+w//2,y+h//2,text,25,WHITE if active else MUTED,active,'mm')
def paw(x,y,s=1):
    col='#713f55'
    d.ellipse((x,y+18*s,x+28*s,y+43*s),fill=col)
    for dx,dy in ((-5,0),(10,-8),(25,0)):
        d.ellipse((x+dx*s,y+dy*s,x+(dx+12)*s,y+(dy+14)*s),fill=col)
def snake(x,y,s=1):
    green='#42caa4'; dark='#159b82'
    d.arc((x,y+6*s,x+56*s,y+52*s),190,520,fill=green,width=max(3,int(8*s)))
    d.arc((x+16*s,y+10*s,x+62*s,y+48*s),20,210,fill=green,width=max(3,int(8*s)))
    d.ellipse((x+48*s,y+7*s,x+62*s,y+21*s),fill=green)
    d.ellipse((x+55*s,y+11*s,x+58*s,y+14*s),fill=dark)
def action_icon(cx,cy,i):
    colors=['#ff8b80','#f1b95b','#b987e9','#f3a76a']
    d.ellipse((cx-19,cy-19,cx+19,cy+19),fill='#fff0e9')
    if i==0:
        d.ellipse((cx-10,cy-6,cx+10,cy+12),fill=colors[i]); d.ellipse((cx-8,cy-14,cx+8,cy-1),fill=colors[i])
    elif i==1:
        d.line((cx-13,cy+8,cx+13,cy-8),fill=colors[i],width=5); d.ellipse((cx-15,cy+5,cx-7,cy+13),fill=colors[i])
    elif i==2:
        d.rounded_rectangle((cx-12,cy-6,cx+12,cy+7),radius=7,fill=colors[i]); d.line((cx-5,cy-12,cx+5,cy+12),fill=colors[i],width=4)
    else:
        d.ellipse((cx-10,cy-13,cx+10,cy+13),fill=colors[i]); d.line((cx,cy-13,cx,cy+13),fill='#fff2e9',width=2)

# Device canvas
rr((55, 35, 1025, 1885), 46, PAPER)
txt(95, 92, 'PET CARE JOURNAL', 18, CORAL, True)
txt(95, 123, '宠物小本', 48, INK, True)

# Hero
rr((95, 225, 985, 455), 34, PEACH)
txt(135, 273, '你好，饲养员', 24, '#b76a5c')
txt(135, 315, '把每一次照护', 39, INK, True)
txt(135, 366, '都安心记下来。', 39, INK, True)
paw(822, 314, 1.3); paw(875, 344, 1.1)

# Pet section
txt(95, 522, 'MY FAMILY', 18, CORAL, True)
txt(95, 553, '我的宠物', 37, INK, True)
txt(782, 565, '管理', 23, CORAL)
rr((885, 540, 931, 586), 23, '#ffd9cd')
txt(908, 562, '＋', 31, '#a44c3b', False, 'mm')
pill(95,625,100,56,'全部')
pill(210,625,105,56,'猫狗')
pill(330,625,105,56,'守宫')
pill(450,625,105,56,'蛇类',True)
rr((571,625,627,681),28,WHITE, '#ff7a65', 2)
txt(599,653,'＋',29,CORAL,False,'mm')

def pet_card(x,y,name,breed,sex,weight,cat='蛇类'):
    rr((x,y,x+270,y+190),24,WHITE,LINE,2)
    snake(x+27,y+24,.75)
    txt(x+210,y+28,cat,19,MUTED)
    txt(x+25,y+85,name,27,INK,True)
    txt(x+25,y+124,f'{breed} · {sex}',19,'#56636e')
    txt(x+25,y+154,f'{weight} g · 未填位置',18,'#56636e')
pet_card(95,710,'22','猪鼻','公','20')
pet_card(405,710,'2333','淡定','母','—')
pet_card(715,710,'444','猪鼻','未知','—')
pet_card(95,920,'555','猪鼻','未知','—')
pet_card(405,920,'嗯嗯','猪鼻','未知','—')

# Care action row
txt(95, 1170, 'CARE PLAN', 18, CORAL, True)
txt(95, 1202, '今日照护', 37, INK, True)
txt(690,1212,'7月23日 周四',22,MUTED)
actions=[('🍚','喂食'),('⚖️','体重'),('💊','用药'),('🥚','繁殖')]
for i,(ico,label) in enumerate(actions):
    x=95+i*220
    rr((x,1275,x+190,1408),24,WHITE)
    action_icon(x+95,1317,i)
    txt(x+95,1373,label,21,INK,False,'mm')

# Health tracker
txt(95,1482,'HEALTH TRACKER',18,CORAL,True)
txt(95,1513,'体重变化',37,INK,True)
txt(868,1525,'10.8 g',22,MUTED,True)
rr((95,1585,985,1775),26,WHITE)
for yy in (1640,1695): d.line((130,yy,950,yy),fill='#f3eeea',width=2)
d.line((145,1715,350,1685,560,1698,760,1645,930,1655),fill=CORAL,width=5)
for x,y in ((145,1715),(350,1685),(560,1698),(760,1645),(930,1655)):
    d.ellipse((x-7,y-7,x+7,y+7),fill=WHITE,outline=CORAL,width=4)

# Bottom navigation
d.rectangle((55,1810,1025,1885),fill=WHITE)
for x, ico, label, active in [(170,'⌂','首页',True),(400,'▤','记录',False),(630,'▦','计划',False),(860,'♙','我的',False)]:
    txt(x,1834,ico,27,CORAL if active else MUTED,False,'mm')
    txt(x,1870,label,18,CORAL if active else MUTED,False,'mm')

png = OUT/'宠物小本-首页设计稿.png'
im.save(png)

# Photoshop-compatible PSD with editable section layers.
def section_layer(image, top, bottom, name):
    rgba = image.convert('RGBA')
    layer = Image.new('RGBA', image.size, (0, 0, 0, 0))
    crop = rgba.crop((0, top, image.width, bottom))
    px = crop.load()
    # Make the plain artboard colors transparent, retaining the actual UI artwork.
    for yy in range(crop.height):
        for xx in range(crop.width):
            r, g, b, a = px[xx, yy]
            if (r, g, b) in ((244, 237, 232), (255, 250, 246)):
                px[xx, yy] = (r, g, b, 0)
    layer.paste(crop, (0, top))
    return name, layer

def background_layer():
    bg = Image.new('RGBA', (W, H), BG)
    bd = ImageDraw.Draw(bg)
    bd.rounded_rectangle((55, 35, 1025, 1885), radius=46, fill=PAPER)
    return '背景', bg

def pascal_name(name):
    raw = name.encode('utf-8')[:255]
    data = bytes([len(raw)]) + raw
    return data + b'\0' * ((4 - len(data) % 4) % 4)

def write_layered_psd(image, path):
    # PSD stores layers top-to-bottom. The background is last.
    layers = [
        section_layer(image, 1810, 1886, '底部导航'),
        section_layer(image, 1470, 1780, '体重变化'),
        section_layer(image, 1160, 1410, '今日照护'),
        section_layer(image, 500, 1120, '我的宠物'),
        section_layer(image, 70, 456, '顶部欢迎区'),
        background_layer(),
    ]
    records, channel_data = [], []
    for name, layer in layers:
        rgba = layer.convert('RGBA')
        bands = [rgba.getchannel(i).tobytes() for i in (0, 1, 2, 3)]
        chunks = [struct.pack('>H', 0) + band for band in bands]
        channel_ids = (0, 1, 2, -1)
        record = struct.pack('>iiiiH', 0, 0, H, W, 4)
        record += b''.join(struct.pack('>hI', cid, len(chunk)) for cid, chunk in zip(channel_ids, chunks))
        record += b'8BIMnorm' + bytes([255, 0, 0, 0])
        extra = struct.pack('>I', 0) + struct.pack('>I', 0) + pascal_name(name)
        record += struct.pack('>I', len(extra)) + extra
        records.append(record)
        channel_data.extend(chunks)
    layer_info = struct.pack('>h', len(layers)) + b''.join(records) + b''.join(channel_data)
    layer_mask = struct.pack('>I', len(layer_info)) + layer_info + struct.pack('>I', 0)
    rgb = image.convert('RGB').tobytes()
    composite = struct.pack('>H', 0) + b''.join(rgb[i::3] for i in range(3))
    header = b'8BPS' + struct.pack('>H', 1) + b'\0'*6 + struct.pack('>HIIHH', 3, H, W, 8, 3)
    path.write_bytes(header + struct.pack('>I', 0) + struct.pack('>I', 0) + struct.pack('>I', len(layer_mask)) + layer_mask + composite)

write_layered_psd(im, OUT/'宠物小本-首页设计稿-分层.psd')
print(png)

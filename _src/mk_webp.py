"""Знімки макетів: node mk_shots.js /tmp/mk <сторінки> → цей скрипт робить ../img/mockups/*.webp"""
import sys,os,glob
from PIL import Image
src=sys.argv[1];out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img','mockups');os.makedirs(out,exist_ok=True)
for f in glob.glob(src+'/*.png'):
    n=os.path.basename(f)[:-4]
    if n.endswith('-d') or n.endswith('-m-pins'):continue   # потрібні: ПК з підписами і телефон без них
    im=Image.open(f).convert('RGB')
    if '-m' in n:
        im=im.crop((0,0,im.width,min(im.height,2600)))
    else:
        im=im.resize((1100,round(im.height*1100/im.width)),Image.LANCZOS)
    im.save(os.path.join(out,n+'.webp'),'WEBP',quality=78,method=4)
print(len(os.listdir(out)))

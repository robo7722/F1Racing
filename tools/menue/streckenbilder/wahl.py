import json,os
from PIL import Image,ImageDraw
W={'mc':1,'mex':3,'bcn':6,'mtl':1,'chn':4,'sgp':3,'zan':2,'mel':0,'mia':1}
if os.path.exists('nos.w'): W['nos']=int(open('nos.w').read())
R='/home/user/F1Racing/textures/menue/'
S=Image.new('RGB',(1300,len(W)*275+30),'#111');d=ImageDraw.Draw(S);d.text((10,8),'ALT',fill='white');d.text((660,8),'NEU',fill='white')
os.makedirs('alt_st',exist_ok=True)
for i,(k,v) in enumerate(W.items()):
  a='alt_st/'+k+'.webp'
  if not os.path.exists(a): open(a,'wb').write(open(R+f'st_{k}.webp','rb').read())
  A=Image.open(a).convert('RGB');N=Image.open(f'neu2/{k}/v{v}.jpg').convert('RGB')
  for x,I in((5,A),(655,N)):
    I=I.resize((640,640*I.height//I.width));S.paste(I,(x,30+i*275))
  d.text((12,34+i*275),k,fill='yellow')
S.save('altneu.jpg',quality=85)

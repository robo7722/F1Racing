import sys
from PIL import Image
S=sys.argv[1]; o=Image.new('RGB',(1800,1370)); J=lambda w,i: Image.open(f'{S}/neu/rbr/rbr_in{w}{i}.jpg').convert('RGB')
o.paste(J('heavy',2).crop((500,240,1140,560)).resize((900,450),3),(0,0)); o.paste(J('dry',2).crop((500,240,1140,560)).resize((900,450),3),(900,0))
for k,i in enumerate((0,2,3,5)): o.paste(J('dry' if k%2 else 'heavy',i).resize((900,450)),((k%2)*900,460+(k//2)*460))
o.save(S+'/ck6.jpg',quality=92)

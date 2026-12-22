# blatt.py key:bild ... : Bildbogen (2 Spalten) nach teil.jpg
import sys; from PIL import Image; S='C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/'
a=sys.argv[1:]; o=Image.new('RGB',(1600,400*((len(a)+1)//2)))
for i,x in enumerate(a):
    k,b=x.split(':'); o.paste(Image.open(f'{S}neu/{k}/{k}_{b}.jpg').resize((800,400)),(i%2*800,i//2*400))
o.save(S+'teil.jpg')

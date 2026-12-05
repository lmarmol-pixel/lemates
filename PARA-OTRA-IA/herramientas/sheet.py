import sys,glob
from PIL import Image,ImageDraw
files=sys.argv[2:]; cols=5; w,h=270,480
rows=(len(files)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*(h+24)),'white');d=ImageDraw.Draw(S)
for i,f in enumerate(files):
  im=Image.open(f).resize((w,h));x,y=(i%cols)*w,(i//cols)*(h+24);S.paste(im,(x,y+24));d.text((x+4,y+4),f.split('_')[-1][:-4],fill='black')
S.save(sys.argv[1])

from PIL import Image
import sys
o,h,cols,*f=sys.argv[1:];h=int(h);cols=int(cols)
im=[Image.open(x).convert('RGB') for x in f];im=[i.resize((i.width*h//i.height,h)) for i in im]
w=im[0].width;r=-(-len(im)//cols);M=Image.new('RGB',(w*cols,h*r))
for n,i in enumerate(im):M.paste(i,(n%cols*w,n//cols*h))
M.save(o)

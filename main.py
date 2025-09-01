from PIL import Image
import sys
import os

args = sys.argv
_formats = ['nop','jpg', 'png', 'jpeg', 'webp']

if len(args) > 2:
   os.chdir(args[2])
   size  = int(args[1])
   print("Hold tight, I am doing the job....")

   for file in os.listdir():
       _format = file.split('.')[1]

       if(_formats.index(_format)):
           if os.path.isfile(file):
                img = Image.open(file)
                width, height = img.size

                ratio = width/size
                newh = (height * size )/ width

                resized = img.resize((int(size), int(newh)))

                resized.save('_' + file)
       else:
           print("File is not an image")
           
   print("Job done.")
else:
   print("please pass argurments. size and folder of images")


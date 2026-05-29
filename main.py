import zipfile
import random
import string
import argparse
import progressbar
from pathlib import Path
import os


parser=argparse.ArgumentParser()
parser.add_argument("-s",help="steps of zip ",type=int,metavar='100',required=True)
parser.add_argument('file',help="file path ")
parser.add_argument('-o',help="output zip file name ")
args=parser.parse_args()

filename=Path(args.file).name

strings=string.ascii_letters + string.digits
a=''.join(random.choices(strings,k=10))
with zipfile.ZipFile(f"{a}.zip","w") as zip:
    zip.write(args.file,filename)
for i in progressbar.progressbar(range(args.s-1)):
    b=''.join(random.choices(strings,k=10))
    with zipfile.ZipFile(f"{b}.zip","w") as zip:
        zip.write(f"{a}.zip",f"{a}.zip")
    os.remove(f"{a}.zip")
    a=b
if args.o :
    os.rename(f"{b}.zip",Path(args.o).name)


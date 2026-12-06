f=open("Poem.txt") 
f.read()
if ("twinkle" in f):
  print("This twinkle word is present in the pome ")

else:
  print("This twinkel word is not present in the pome ")
f.close()
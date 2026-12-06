f=open("Poem.txt") 
f.read()
if ("twinkel" in f):
  print("This twinkel word is present in the pome ")

else:
  print("This twinkel word is not present in the pome ")
f.close()
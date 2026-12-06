f=open("Poem.txt") 
file=f.read()
if ("twinkle" in file):
  print("This twinkle word is present in the pome ")

else:
  print("This twinkle word is not present in the pome ")
f.close()
with open("log.txt","r") as f :
  lines=f.readlines()

lineno=1
for line in lines:
  if("python" in line):
    print(f"yes it is present. line no:{lineno}")
    break
    lineno+=1
  
else:
  print(f"no it is not a present ")
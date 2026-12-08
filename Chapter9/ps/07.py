with open("log.txt","r") as f :
  log=f.readlines()

lines=1
for line in log:
  if("python" in line):
    print(f"yes it is present. line no.  {lines}")
    break
    lines+=1
  
else:
  print(f"no it is not a present ")
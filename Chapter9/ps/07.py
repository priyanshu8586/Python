with open("log.txt","r") as f :
logs=f.readlines()

line=1
for line in logs:
  if("python" in log ):
    print(f"yes it is present in {line}")
    break
    line+=1
else:
 print(f"no it is not a present ")
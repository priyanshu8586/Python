word=input("Enter the name to #### : ")

with opne("name.txt|","r") as f :
  change=f.read()

changenew=change.replace(word,"##################")

with open("name.txt","w") as f :
  f.write(changenew)
  
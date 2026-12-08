with open("log.txt","r") as f :
  log=f.read()

if("python" in log):
  print("yes it is a presant in log ")

else:
  print("no it is not a presant in a log ")
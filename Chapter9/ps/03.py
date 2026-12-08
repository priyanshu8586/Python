def ganratetable(n):
  table=""
  for i in range (1,11):
    table+=f"{n}x{i} = {n*i}/n"

    with open(f"{table/table_{n}.txt}")
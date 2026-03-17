import pandas as pd

data = ["Subhradip",21,"mishrasubhradip2005@gmail.com"]
seris  = pd.Series(data,index=["name","age","email"])
print(seris)
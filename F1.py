import pandas as pd 
 
data = pd.read_csv("EnjoySport_Dataset.csv") 
 
attributes = data.iloc[:, :-1].values 
target = data.iloc[:, -1].values 
 
hypothesis = None 
 
for i in range(len(target)): 
    if target[i] == "Yes": 
        if hypothesis is None: 
            hypothesis = attributes[i].copy() 
        else: 
            for j in range(len(hypothesis)): 
                if hypothesis[j] != attributes[i][j]: 
                    hypothesis[j] = '?' 
    print("After example", i + 1, ":", hypothesis) 
 
print("Final Hypothesis:") 
print(hypothesis)
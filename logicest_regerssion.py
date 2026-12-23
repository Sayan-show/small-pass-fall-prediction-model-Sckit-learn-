
'''it is classfication model we use binary outcome useing input user  0/1'''
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder

df=pd.read_csv("plane.csv")

le=LabelEncoder()
df['Passed']=le.fit_transform(df['Passed'])


print(df)

x=df[['hours']]
y=df['Passed']

model=LogisticRegression()
model.fit(x,y)


hours=float(input("enter how many hours you read:  "))

result = model.predict(pd.DataFrame([[hours]], columns=['hours']))[0]

if result==1:
    print(f"based on read hours {hours}, you are likely to pass")

else:
    print(f"based on read hours {hours}, you are likely to FAIl")


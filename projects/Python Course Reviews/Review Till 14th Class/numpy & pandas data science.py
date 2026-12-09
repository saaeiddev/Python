# library ===> pandas # Data Science
import pandas as pd
data = {
    "country":["iran", "sweden", "united kingdom"],
    "abbr":["IR", "SW", "UK"]

} # Dictionary Or Json

df = pd.DataFrame(data)
print(df)
print(df.head())
print(df.columns) # ===> *farsi : sar sotoun ha
print(df.describe())
print(df.shape)
print(df.index)
print(df.iloc[0])
print(df.iloc[2])
print(df.iloc[0][0])
print(df.iloc[1][1])
print(df["abbr"][0])

data = pd.read_csv("Olympic.csv")
print(data.columns)
print(data.head())
print(data)
print(data.shape)
print(data.iloc[0])
print(data['City'])
print(data['Gender'])
# print(data['Gender']=='Men') # ===> True,Flase
# print(data[data['Gender'] == 'Men']) ===> True
# print(data[data['Gender'] == 'Men']) .count())
# print(data[data['Gender'] == 'Men']) .shape
# print(data[data['Gender'] =='Men']).shape
# print(type(data))
men = (data[data['Gender'] =='Women']).shape[0]
women = (data[data['Gender'] =='Men']).shape[0]
full = men + women
print(f" men : {men}   women : {women}")
print(f" men : {round((men/full)*100,4)} --- women : {(women/full)*100}")
gold = data[data["Medal"]=="Gold"].count()[0]
print(gold)
men = data[(data["Gender"]=="Men") & (data["Medal"]=="Gold")].shape[0]
print(men)
print(women)
print(f" men : {men/(women+men)} women : {women/(men+women)}")
year = data["Edition"].drop_duplicates()
for x in year.values:
    men = data[(data["Gender"] == "Men") & (data["Edition"] == x)].shape[0]
    women = data[(data["Gender"] == "Women") & (data["Edition"] == x)].shape[0]
print(f" year : {x} men : {men} women : {women}")







My_Team = {
    "Names":[
        "Ali", "Mahsa", "Mohsen", "Ramin", "Hassan"
    ],
    "Ages":[18, 18, 19, 20, 21],
    "Universities":{
        "Iran_Tehran":{ "Cental_Branch":[
            "Directing", "Industrial_Design", "Management","Financial_Management"
        ]
            
        }
    },
    "USA":{
        
    }
}
print(My_Team)
print(My_Team.keys())
print(My_Team.values())

Dict = {
    "Name":"Saeid",
    "Last_Name":"Dehghan",
    "Age":"21"
}
if "Name" in Dict:
    print(Dict["Name"])
else:
    print("Not")

if "Last_Name" in Dict:
    print(Dict["Last_Name"])
else:
    print("Not, No")
    
print(Dict.keys())
print(Dict.values())
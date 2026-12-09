Dict_x = {
"Locations":{
        (333.333, 999.999):"USA",
    (336.633, 966.363):"UK",
    (969.699, 939.693):"Germany"
},
"Programming_Languages":{
    "Interpret":["php", "matlab"],
    "IL":["Java"],
    "Compile":["C#", "C", "C++"]
}

}

print(Dict_x.keys())
print(Dict_x.values())

for x in Dict_x:
    print(type(x))


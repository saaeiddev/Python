List_r = ["saeid", "postgres", "database", "sql"]

if "database" in List_r:
    List_r.insert(3, "Table")
    print(List_r)
else:
    for x in List_r:
        print("Checked")

List_r.insert(1, "dehghan")
List_r.insert(4, "SQL")
List_r.insert(5, "Data")
print(List_r)

a = int(input("Enter Your Number : "))

if a > 20:
    a_1 = int(input("Enter The Second Number, that Bigger Than 20 :"))
    if a_1 == 22:
        c = a_1 * 6
        print(c)
    elif a_1 == 23:
        d = a_1 - 3
        print(d)
    else:
        p = a_1 +1
        print(p)
else:
    if a < 20:
        if a == 18:
            print(a + 1)
        elif a == 19:
            print(a-1)
        else:
            ddd = 20 %2
            print(ddd)
    else:
        print("Twenty")


def Rrr(a, b):
    aa = list(a)
    bb = list(b)
    for i in aa:
        for x in bb:
            print(i, x)

Rrr([1,2,3,4], ["a", "b", "c", "d"])
Rrr([6,6,6,6], ["e", "e", "e", "e"])
Rrr([1,1,1,1], ["a", "a", "a", "a"])
Rrr([3,3,3,3] , ["c", "c", "c", "c"])


Uu = str(input("Enter The Name : "))
Ll = list(input("Enter The List : "))

for item1 in Uu:
    for ozvi in Ll:
        print(item1, ozvi)











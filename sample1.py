a = 2
print(a)
age = 10
print(f"a: {a}")        # a: 10
print(f"a: {a * 2}")    # a: 20  (expressions work too)
print(f"a: {a=}")       # a: a=10
print("asal")
name = 'asal soleiman'
print(name)
print(f"name:{name} age:{age*2} ")# for loop (best for a known range)
for i in range(0, 11):      # 11 because the stop value is excluded
    print(f"i: {i}")        # a: 10
    print(f"a: {a}")        # a: 10
    print(f"sum: {a+i}")        # a: 10)
c = 0
while c <= 10:
    print(c)
    #c += 2
    c = c+2                 # without this, the loop never ends
count=0
for char in name:
    print(char)
    if char=="a":
        count=count+1
print(f"count number of a:{count}")

name = ('ali, reza, sara')
print(f"name:{name}")

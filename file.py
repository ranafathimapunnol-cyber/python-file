f = open("data.txt", "a")
f.write("\nNew line")
f.close()

with open("data.txt","r") as f:
    data = f.read()
    print(data)

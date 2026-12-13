with open("2.txt","w") as file:
    file.write("MY NAME IS LAVIN AND I LIKE TO DRINK COKE AN I AM 10.5 YEARS OLD")
file.close()

with open("2.txt","r") as file:
    data = file.readlines()
    for line in data:
        word = line.split()
        print(word)
file.close()
#for loop
successfull = True

for number in range(1 , 4):
    print("Attempt" , number)
    if successfull:
        print("SUCCESSFULL ATTEMPT")
        break

else:
    print("ATTEMPTED 3 TIMES AND FAILED")


successfull = False
print("---------------------------------------")

for number in range(1 , 4):
    print("Attempt" , number)
    if successfull:
        print("SUCCESSFULL ATTEMPT")
        break

else:
    print("ATTEMPTED 3 TIMES AND FAILED")
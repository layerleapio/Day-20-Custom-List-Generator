print("List Generator")

startNumber = int(input("What number would you like to start at?: "))
endNumber = int(input("What number would you like to end at?: "))
increment = int(input("What number would you like to increment by?: "))

for i in range(startNumber, endNumber, increment):
  print()
  print(i)
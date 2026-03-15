fuel = []   

n = int(input("Enter number of days: "))

for i in range(n):
    f = float(input("Enter a fuel used: "))
    fuel.append(f)   

print("Fuel usage list:", fuel,"litres")
print("Total fuel used:", sum(fuel),"litres")
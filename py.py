rice = 12
fruits = 20
chargers = 4
members_of_family = 4
cost_per_person = (12+20+4) / 4 # order of operations, parenthesis first, then multiplication and divison!

print("~~~~~~ Chart of family bills~~~~~~")
print(f"\ncost per person = {cost_per_person}")
# modulus operator used for checking equally shared items true or not
total_spent = rice+fruits+chargers
if total_spent%members_of_family == 0:
    print("groceries can be shared equally = True! (yes it can!!)")
else:
    print("groceries can be shared equally = False! (no it can't!)")

average = total_spent/3
walmart = 8
salvation_army = 10
target = 7

if average > walmart and average > salvation_army and average > target:
    print(f"your average : {average}, is greater than walmart , target, and salvation army!")
elif average > walmart and average > salvation_army:
    print(f"your average : {average}, is greater than walmart and salvation army ")
elif average > walmart and target:
    print(f"your average : {average}, is greater than walmart and target")
elif average > salvation_army and average > target:
    print(f"your average : {average}, is greater than target and salvation army")
    






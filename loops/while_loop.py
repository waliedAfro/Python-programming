"""
while loop in Python repeatedly executes a block of code as long as a specified condition evaluates to True.
It is typically used when you do not know in advance how many times you need to loop.
"""

# syntax 
#while condition:
    # Code to execute while condition is True

#Warning: Ensure the condition eventually becomes False or is manually broken out of,
#  otherwise the loop will run infinitely.

# Basic Counting Loop
count = 1

while count <= 5:
    print(count)
    count += 1  # Increments count so the loop eventually ends


# Loop Control: break and continue

# break: Exits the loop immediately, regardless of the condition.

# continue: Skips the rest of the current iteration and re-evaluates the loop condition.

print("===============Loop Control: break and continue========================")

# Demonstrating break
n = 0
while n < 10:
    if n == 3:
        break
    print(n)  # Prints 0, 1, 2
    n += 1

print("===============Demonstrating continue========================")

z = 0 
while z < 5:

    z+=1
    if z==3:
        continue
    print(z) # output 1 2 4 5
   
   
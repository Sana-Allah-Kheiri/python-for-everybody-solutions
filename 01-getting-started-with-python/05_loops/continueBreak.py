#example of an infinite loop
# It is not good to put your machine in infinite loop!

"""
n = 5;
while (n>0):
    print("Lather");
    print("Rinse");
print('Dry Off');
"""

# Infinite loop happens when iteration variable is not modified during loop

# Zero-trip loop never executes the blocks inside the loop, why?
# because iteration condition is never satisfied

"""
n = 0;
while (n>0):
    print('Lather');
    print('Rinse');
print('Dry Off');
"""

# How to get out of loop with one-word command?
#Answer: BREAK as I have seen in C++ and mother langs
#In the following lines we simulate Py IDLE shell
while True: # While loops are indefinite while FOR loops are definite
    lineCommand = input('> ');
    if (lineCommand == 'exit' or lineCommand == 'EXIT'):
        break;
    else:
        continue; # acting as 'GO TO Line 27 or restart the loop'
print('Exited from Shell.');
exit();
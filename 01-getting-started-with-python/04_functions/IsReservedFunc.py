
def isReserved (inputWord): # Check if input is Python reserved word or not
    
    funcOutput = False;
    
    
    ReservedKeyWords = ['False' , 'None' , 'True' , 'and' , 'as' , 'assert' , 'async' , 'await' , 'break' , 'class' , 'continue' , 'def' , 'del' , 'elif' , 'else' ,
    'except' , 'finally' , 'for' , 'from' , 'global' , 'if' , 'import' , 'in' , 'is' , 'lambda' , 'nonlocal' , 'not' , 'or' , 'pass' , 'raise' , 'return' , 'try' , 
    'while' , 'with' , 'yield'];
    
    for KeyWord in ReservedKeyWords:
        if (KeyWord == inputWord):
            funcOutput = True;
            break;
        else:
            continue;
    
    return funcOutput;
    
    
    
userInput = input('Which word R U skeptic about? ');
if(isReserved(userInput) == True):
    print(userInput , ' is Python reserved word.');
else:
    print(userInput , 'is NOT Python reserved keyword.');
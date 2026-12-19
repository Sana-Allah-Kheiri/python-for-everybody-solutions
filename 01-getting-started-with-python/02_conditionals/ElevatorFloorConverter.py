print("I help you convert floor number from US to Euro systems & vice versa");
#print("Type 1 for US to Euro & 2 for Euro to US");
ConvertChoice = input("Type 1 for US to Euro & 2 for Euro to US");
#while (ConvertChoice != 1 and ConvertChoice != 2 ):
    #ConvertChoice = input("Type 1 for US to Euro & 2 for Euro to US");
if(ConvertChoice == '1'):
    USfloor = input("Enter floor no in USA: ");
    print("In Europe it is: " , int(USfloor) - 1);
if (ConvertChoice == '2'):
    EuroFloor = input("Enter floor no in Euro: ");
    print("In US it is " , int(EuroFloor) + 1 );
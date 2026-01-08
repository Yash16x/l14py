def fun1(bill,tip):
    t=round(bill*tip/100,2)
    print( "Total tip is",t)
    print( "Total bill is", bill+t, end="thb")
bill=float(input("Enter the bill amount: ")) 
tip=float( input("Enter the tip percentage: "))
fun1(bill,tip)
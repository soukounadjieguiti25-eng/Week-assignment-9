# Question 1 : Dinner Split Bill Calculator
def calculatesplitbill(total_bill, numberofpeople, tip_percentage):
    tip = total_bill * (tip_percentage / 100)
    total_with_tip = total_bill + tip
    split_bill = total_with_tip / numberofpeople
    return split_bill


print(calculatesplitbill(300000, 4, 10))
#Question 2 : Employee Overtime Salary System
def calculateovertimesalary(base_salary, totalhoursworked):
    if totalhoursworked > 40:
        overtime_hours = totalhoursworked - 40
        overtime_pay = overtime_hours * 50000
        final_salary = base_salary + overtime_pay
    else:
        final_salary = base_salary

    return final_salary


print(calculateovertimesalary(4000000, 45))
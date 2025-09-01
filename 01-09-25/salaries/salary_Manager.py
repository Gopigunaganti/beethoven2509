salaries=[]
def create_salary(salary):
    global salaries
    salaries.append(salary)
def Read_all():
    return salaries
def readby_salary(salary):
    for i in range(len(salaries)):
        index=0
        if salaries[i]==salary:
            index=i
            return index
    return -1
        
def update(old_salary,new_salary):
    global salaries
    index=readby_salary(old_salary)
    salaries[index]=new_salary
    return salaries
create_salary(1000)
create_salary(2000)
create_salary(4000)
create_salary(8000)
print(salaries)
print(Read_all())
print(readby_salary(4000))
print(update(4000,7400))




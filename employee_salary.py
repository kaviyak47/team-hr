
def calculate_employee_salary(basic_salary, hra, other_allowances):
    total_salary = basic_salary + hra + other_allowances
    return total_salary


def calculate_salary_after_deduction(basic_salary, hra, deductions):
    total_salary = basic_salary + hra
    final_salary = total_salary - deductions
    return final_salary

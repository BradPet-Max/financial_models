# Financial Mathematics Models
def simple_interest(p , r, t):
    return round(p * r* t, 2) 
print("Q1- Simple interest :",simple_interest(4500 , 0.07, 5))

def compound_interest(p ,i, n):
    return round(p*(1 + i)**n , 2)
print("Q2- Compound Interest:",compound_interest(12000, 0.065,8))

def hire_purchase(cost, deposit_rate, interest_rate, years):
    p_bal = cost * (1 - deposit_rate)          # subtract deposit
    total = p_bal * (1 + interest_rate * years)
    return round(total / (years * 12), 2)

print("Q3-Hire Purchase:", hire_purchase(22000, 0.15, 0.11, 3))

def inflation_analysis(p ,i, n):
    return round(p * (1 + i) ** n, 2)
print("Q4- Inflation Analysis:",inflation_analysis(1550, 0.055, 12))

def reducing_depreciation(p, i, n):
    return round((p*(1-i)**n) )
print("Q5- Reducing Depreciation :", reducing_depreciation(480000, 0.18, 6))

def quarterly_compounding(p, r, t):
    return round()
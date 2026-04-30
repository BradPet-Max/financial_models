# Financial Mathematics Models
def simple_interest(p , r, t):
    return round(p * r* t, 2) 
print("Q1- Simple interest :",simple_interest(4500 , 0.07, 5))

def compound_interest(p ,i, n):
    return round(p*(1 + i)**n , 2)
print("Q2- Compound Interest:",compound_interest(12000, 0.065,8))

def hire_purchase(p, d_r, i_r, t):
    p_bal = p * (1 - d_r)          # subtract deposit
    total = p_bal * (1 + i_r * t)
    return round( total / (t * 12), 2)

print("Q3-Hire Purchase:", hire_purchase(22000, 0.15, 0.11, 3))

def inflation_analysis(p ,i, n):
    return round(p * (1 + i) ** n, 2)
print("Q4- Inflation Analysis:",inflation_analysis(1550, 0.055, 12))

def reducing_depreciation(p, i, n):
    return round((p*(1-i)**n) )
print("Q5- Reducing Depreciation :", reducing_depreciation(480000, 0.18, 6))

def quarterly_compounding(p, r, t):
    return round(p * ((1 + r/4)**(4 * t)) , 2)
print("Q6- Quarterly Compounding :", quarterly_compounding(95000, 0.09, 4))

def loan_accrual(p, r, t):
    return round(p *((1 + r/12)**(12*t))- p , 2)
print("Q7- Loan Accrual :", loan_accrual(30000 , 0.14, 1))

def capital_doubling_time( p, r):
    i = p                                           # Interest equals principal when doubling 
    return round(i/(p * r) ,2)
print("Q8- Capital Doubling Time :", capital_doubling_time(15000 , 0.125))

def effective_annual_rate(i_n, m):
    ear = (1 +(i_n /m)) ** m-1
    return round(ear * 100 , 2)
    
print("Q9-Effective Annual Rate:", effective_annual_rate(0.132 , 12))

def found_growth(p, r, t):
    return round(p * ((1 + r/2) ** (2 * t)), 2)
print ("Q10- Fund Growth :", found_growth(2500000 , 0.15, 10))    

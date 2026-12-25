# Session 7: Conditional Statements
def risk_band(credit_score):
    if credit_score >= 750:
        return 'Prime'
    elif credit_score >= 700:
        return 'Good'
    elif credit_score >= 600:
        return 'Watch'
    return 'Reject'

for score in [790,750,700,649,600,599]:
    print(score,risk_band(score))

def interest_rate(monthly_income, credit_score):
    if monthly_income >= 50000:
        if credit_score >= 750:
            return 10.5
        elif credit_score >= 700:
            return 12
        return 14
    elif monthly_income >= 25000:
        if credit_score >= 700:
            return 13
        return 'Needs guarantor'
    return 'Not eligible'

for income,score in [(60000,780),(55000,720),(50000,650),(30000,710),(30000,650),(20000,800)]:
    print(income,score,interest_rate(income,score))

def loan_decision(credit_score, emi_ratio, has_collateral, documents_verified):
    if not documents_verified:
        return 'Documents pending'
    if credit_score >= 700 and emi_ratio <= 0.4:
        return 'Approve'
    elif credit_score >= 650 and (emi_ratio <= 0.5 or has_collateral):
        return 'Manual review'
    return 'Reject'

for case in [(720,0.35,False,True),(680,0.45,False,True),(690,0.55,True,False),(640,0.3,True,True)]:
    print(case,loan_decision(*case))

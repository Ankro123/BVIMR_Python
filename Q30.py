# Q30: Income tax calculator (slabbed)
income = int(input('Income (Rs): '))
tax = 0
slabs = [(3000001, 0.40), (2000001, 0.30), (1000001, 0.20), (500001, 0.10), (250001, 0.05), (0,0)]
# compute progressively
remaining = income
boundaries = [250000,500000,1000000,2000000,3000000]
rates = [0,0.05,0.10,0.20,0.30,0.40]
prev = 0
for b, r in zip(boundaries+[float('inf')], rates):
    if income>prev:
        taxable = min(income, b) - prev
        tax += taxable * r
        prev = b
print('Tax payable: Rs', int(tax))
print("This program is written and executed by Ankit, ERP: 007")

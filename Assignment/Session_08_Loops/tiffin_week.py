# Session 8: Loops
days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
orders = [30,40,35,50,45,60,25]
weekly_total = 0
for number,(day,quantity) in enumerate(zip(days,orders),start=1):
    weekly_total += quantity
    print(f'Day {number} {day}: {quantity} orders, running total {weekly_total}')
print('Weekly total:',weekly_total)
print('Average:',round(weekly_total/len(days),2))
assert weekly_total == 285

subscribers = 150
week = 0
while subscribers < 220:
    week += 1
    subscribers *= 1.04
    print('Week',week,':',round(subscribers),'subscribers')
print('Growth stopped at week',week)
assert week == 10

delivery_minutes = [28,35,0,52,41,66,33]
scanned_total = 0
scanned_count = 0
for day,minutes in zip(days,delivery_minutes):
    if minutes == 0:
        continue
    if minutes > 60:
        print(f'Late alert: {day} ({minutes} min)')
        break
    scanned_total += minutes
    scanned_count += 1
print('Average before alert:',scanned_total/scanned_count)
assert scanned_total/scanned_count == 39.0

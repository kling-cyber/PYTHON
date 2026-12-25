# Session 16: Iterators and Generators
import csv
import sys

reg_ids = [f'FEST{i:03d}' for i in range(1,13)]
iterator = iter(reg_ids)
for _ in range(4):
    print('Next:',next(iterator))
remaining = 0
while True:
    try:
        next(iterator)
        remaining += 1
    except StopIteration:
        break
print('Remaining:',remaining)
assert remaining == 8

with open('fest_registrations.csv',newline='',encoding='utf-8') as file:
    registrations = list(csv.DictReader(file))
names = [row['name'] for row in registrations]
departments = [row['department'] for row in registrations]
amounts = [int(row['amount_inr']) for row in registrations]
for index,(name,department,amount) in enumerate(zip(names,departments,amounts),start=1):
    print(f'{index:02d} | {name} | {department} | Rs {amount}')

def ticket_stream(n):
    for i in range(1,n+1):
        yield 350 if i%3==0 else 150
stream = ticket_stream(10)
print('First five:',[next(stream) for _ in range(5)])
print('List bytes:',sys.getsizeof(list(ticket_stream(100000))))
print('Generator bytes:',sys.getsizeof(ticket_stream(100000)))

def running_total(stream):
    total=0
    for amount in stream:
        total += amount
        yield total

for i,total in enumerate(running_total(ticket_stream(10000)),start=1):
    if total >= 50000:
        print(f'Ticket {i}: total {total}')
        with open('fest_milestone.txt','w',encoding='utf-8') as file:
            file.write(f'Ticket {i}: total {total}\n')
        break
assert (i,total)==(231,50050)

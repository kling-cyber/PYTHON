# Session 15: Exceptions, validation and clean CSV files
import csv

def load_registrations(path):
    try:
        with open(path,newline='',encoding='utf-8') as file:
            rows = list(csv.DictReader(file))
    except FileNotFoundError:
        print('File not found:',path)
        return []
    else:
        print('Rows loaded:',len(rows))
        return rows
    finally:
        print('Load finished')

registrations = load_registrations('fest_registrations.csv')
load_registrations('missing.csv')

class InvalidTicketError(Exception):
    pass

def validate_row(row):
    ticket = row['ticket_type']
    if ticket not in ('Day','Pass'):
        raise InvalidTicketError('Invalid ticket type: '+ticket)
    amount = int(row['amount_inr'])
    expected = 150 if ticket == 'Day' else 350
    if amount != expected:
        raise InvalidTicketError('Incorrect amount for '+ticket)
    return row

tests = [
{'reg_id':'T001','ticket_type':'Day','amount_inr':'150'},
{'reg_id':'T002','ticket_type':'Pass','amount_inr':'350'},
{'reg_id':'T003','ticket_type':'VIP','amount_inr':'500'},
{'reg_id':'T004','ticket_type':'Day','amount_inr':'350'},
{'reg_id':'T005','ticket_type':'Day','amount_inr':'abc'}]
for test in tests:
    try:
        print('Valid:',validate_row(test))
    except (InvalidTicketError,ValueError) as error:
        print('Error:',error)

fields = ['reg_id','name','department','ticket_type','amount_inr']
dirty = [
{'reg_id':f'FEST{i:03d}','name':f'Student{i}','department':'CSE',
 'ticket_type':'Day' if i%3 else 'Pass','amount_inr':'150' if i%3 else '350'}
for i in range(1,11)]
dirty[2]['ticket_type'] = 'VIP'
dirty[4]['amount_inr'] = '350'
dirty[6]['amount_inr'] = 'abc'
with open('fest_dirty.csv','w',newline='',encoding='utf-8') as file:
    writer = csv.DictWriter(file,fieldnames=fields)
    writer.writeheader()
    writer.writerows(dirty)
good,bad = [],[]
try:
    with open('fest_dirty.csv',newline='',encoding='utf-8') as file:
        for row in csv.DictReader(file):
            try:
                good.append(validate_row(row))
            except (InvalidTicketError,ValueError) as error:
                bad.append(f"{row['reg_id']}: {error}")
    with open('fest_clean.csv','w',newline='',encoding='utf-8') as file:
        writer = csv.DictWriter(file,fieldnames=fields)
        writer.writeheader()
        writer.writerows(good)
    with open('fest_errors.txt','w',encoding='utf-8') as file:
        file.write('\n'.join(bad)+'\n')
finally:
    print('Processing complete')
print('good=',len(good),'bad=',len(bad))
assert len(good)==7 and len(bad)==3

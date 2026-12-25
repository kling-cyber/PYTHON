# Session 6: Dictionaries and Sets
fee_ledger = {'Meet':12000,'Dhara':24000,'Naina':18000,'Parth':24000,'Ishita':6000,'Zoya':12000}
fee_ledger['Rahil'] = 9000
fee_ledger['Meet'] += 3000
removed_amount = fee_ledger.pop('Parth')
print('Removed:',removed_amount)
print('Yash:',fee_ledger.get('Yash',0))
print('Keys:',list(fee_ledger.keys()))
print('Values:',list(fee_ledger.values()))
print('Items:',list(fee_ledger.items()))
print('Total fees:',sum(fee_ledger.values()))
assert sum(fee_ledger.values()) == 84000

maths_batch = {'Meet','Dhara','Naina','Ishita','Zoya'}
science_batch = {'Dhara','Parth','Ishita','Rahil'}
print('Union:',maths_batch | science_batch)
print('Intersection:',maths_batch.intersection(science_batch))
print('Maths only:',maths_batch - science_batch)
print('Science only:',science_batch.difference(maths_batch))
print('Symmetric difference:',maths_batch ^ science_batch)
attendance = ['Meet','Dhara','Meet','Naina','Dhara','Ishita','Zoya','Meet','Naina','Dhara']
print('Unique students:',set(attendance))

class_profile = {
101:{'name':'Meet','subjects':{'Maths','Physics'},'fees_paid':12000},
102:{'name':'Dhara','subjects':{'Maths','Biology'},'fees_paid':24000},
103:{'name':'Naina','subjects':{'Physics'},'fees_paid':18000},
104:{'name':'Ishita','subjects':{'Biology','English'},'fees_paid':6000}
}
class_profile[101]['subjects'].add('Chemistry')
class_profile[104]['fees_paid'] = 12000
del class_profile[103]
summary = {
'total_fees':sum(student['fees_paid'] for student in class_profile.values()),
'all_subjects':set().union(*(student['subjects'] for student in class_profile.values()))
}
print('Summary:',summary)
assert summary['total_fees'] == 48000 and len(summary['all_subjects']) == 5

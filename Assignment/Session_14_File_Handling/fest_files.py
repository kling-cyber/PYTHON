# Session 14: CSV, JSON and pathlib
import csv
import json
from pathlib import Path

names = ['Meet','Dhara','Naina','Parth','Ishita','Zoya','Rahil','Aarav','Riya','Kabir','Neel','Meera']
departments = ['CSE','Mech','Civil','EC']
fields = ['reg_id','name','department','ticket_type','amount_inr']
rows = []
for i,name in enumerate(names,start=1):
    ticket = 'Pass' if i % 3 == 0 else 'Day'
    rows.append({'reg_id':f'FEST{i:03d}','name':name,'department':departments[(i-1)%4],
                 'ticket_type':ticket,'amount_inr':350 if ticket == 'Pass' else 150})
with open('fest_registrations.csv','w',newline='',encoding='utf-8') as file:
    writer = csv.DictWriter(file,fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
with open('fest_registrations.csv',newline='',encoding='utf-8') as file:
    loaded = list(csv.DictReader(file))
total = sum(int(row['amount_inr']) for row in loaded)
counts = {department:sum(row['department']==department for row in loaded) for department in departments}
with open('fest_summary.txt','w',encoding='utf-8') as file:
    file.write(f'Total collection: {total}\n')
    file.write(f'Registrations per department: {counts}\n')
with open('fest_summary.txt','a',encoding='utf-8') as file:
    file.write('Prepared by Kavish Koradia\n')
with open('fest_summary.txt',encoding='utf-8') as file:
    print(file.read())
with open('fest_summary.txt',encoding='utf-8') as file:
    print('Summary lines:',len(file.readlines()))
for row in loaded:
    row['amount_inr'] = int(row['amount_inr'])
with open('fest_registrations.json','w',encoding='utf-8') as file:
    json.dump(loaded,file,indent=2)
with open('fest_registrations.json',encoding='utf-8') as file:
    loaded_json = json.load(file)
print('Pass holders:',[row['name'] for row in loaded_json if row['ticket_type']=='Pass'])
for file in sorted(Path('.').glob('fest_*')):
    print(file.name,file.suffix,file.stat().st_size,file.exists())
print('Folder:',Path.cwd())
assert total == 2600 and all(value == 3 for value in counts.values())

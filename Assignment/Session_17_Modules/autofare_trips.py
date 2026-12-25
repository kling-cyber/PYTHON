# Session 17: Custom module, datetime and statistics
import json
import statistics
from datetime import datetime
from autofare_utils import calculate_fare, night_fare

print(calculate_fare(1))
print(calculate_fare(5,4))
print(calculate_fare(10))
assert (calculate_fare(1),calculate_fare(5,4),calculate_fare(10))==(25,75,136)

trips=[('2026-03-14 23:10',6.2),('2026-03-15 13:00',1.2),
       ('2026-03-15 04:30',10),('2026-03-15 10:00',5),
       ('2026-03-15 21:20',3)]
results=[]
for timestamp,distance in trips:
    hour = datetime.strptime(timestamp,'%Y-%m-%d %H:%M').hour
    fare = night_fare(distance,hour)
    results.append({'datetime':timestamp,'distance_km':distance,'fare':fare})
    print(timestamp,'Rs',fare)
fares=[row['fare'] for row in results]
print('Mean:',statistics.mean(fares))
print('Median:',statistics.median(fares))
with open('autofare_trips.json','w',encoding='utf-8') as file:
    json.dump(results,file,indent=2)

time_interval = '1h 45m,360s,25m,30m 120s,2h 60s' 

total_minutes  = 0

time_interval = time_interval.split(',')

for interval in time_interval:
    h = 0
    m = 0
    s = 0

    parts = interval.split(' ')
    for part in parts:
        if 'h' in part:
            h = int(part.replace('h', ''))
        elif 'm' in part:
            m = int(part.replace('m', ''))
        elif 's' in part:
            s = int(part.replace('s', ''))

    total_minutes += (h * 60) + m + (s / 60)

print(f'Сумма = {int(total_minutes)} минут')
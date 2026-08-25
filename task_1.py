time = '1h 45m,360s,25m,30m 120s,2h 60s'
replace_sym = [' ']
minutes = 0

for s in replace_sym:
    time = time.replace(s, ',')

time = time.split(',')

for t in time:
    if 'h' in t:
        t = t.replace('h', '')
        minutes += int(t) * 60
    elif 'm' in t:
        t = t.replace('m', '')
        minutes += int(t)
    elif 's' in t:
        t = t.replace('s', '')
        minutes += int(t) // 60

print(minutes)



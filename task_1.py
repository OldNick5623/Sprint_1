time = '1h 45m,360s,25m,30m 120s,2h 60s'  
time_split = time.split(',')
total_minute = 0 


for t in time_split:
    if 'h' in t:
        th_replace = t.replace('h', ' 60')
        if 'm' in th_replace:
            tm_replace = th_replace.replace('m', '')
            tm_split = tm_replace.split(' ')
            total_minute += int(tm_split[0]) * int(tm_split[1]) + int(tm_split[2])
        elif 's' in th_replace:
            ts_replace = th_replace.replace('s', ' 60')
            ts_split = ts_replace.split(' ')
            total_minute += (int(ts_split[0]) * int(ts_split[1])) + (int(ts_split[2]) // int(ts_split[3]))
    elif 'm' in t:
        tm_replace = t.replace('m', '')
        if 's' in tm_replace:
            ts_replace = tm_replace.replace('s', ' 60')
            ts_split = ts_replace.split(' ')
            total_minute += int(ts_split[0]) + (int(ts_split[1]) // int(ts_split[2]))
        else:
            total_minute += int(tm_replace)
    elif 's' in t:
        ts_replace = t.replace('s', ' 60')
        ts_split = ts_replace.split(' ')
        total_minute += (int(ts_split[0]) // int(ts_split[1]))

print(total_minute)
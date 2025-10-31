def mul_by_60(hours):
    return hours * 60

def total_seconds(hours, minutes, seconds):
    result = seconds + mul_by_60(minutes) + mul_by_60(mul_by_60(hours))
    return result

def format_time(total_minutes):
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return f'{hours} hours and {minutes} minutes'

def can_fit_task(available_hours, task_hours, task_minutes):
    available_minutes = mul_by_60(available_hours)
    total_task_minutes = task_minutes = mul_by_60(task_hours)
    return total_task_minutes <= available_minutes

def schedule_summary(task_name, hours, minutes):
    print(f'Task: {task_name}')
    print(f' Duration: {hours} hours, {minutes} minutes')
    total_minutes = minutes + mul_by_60(hours)
    print(f' Total Minutes: {total_minutes:.1f}')
    print(f' Total Seconds: {total_seconds(hours, minutes, 0)}')

print(mul_by_60(2.5))
print(total_seconds(1, 45, 30))
print(format_time(200))
print(can_fit_task(3.5, 3, 20))

schedule_summary('study', 2, 30)
schedule_summary('ex', 0, 45)


from datetime import datetime, timedelta
import time
import argparse
 
def add_log(first_name, last_name, timee):
    with open ('log.txt', 'a', encoding='utf-8') as file:
        file.write(f'\n{first_name}, {last_name}, {timee}')
 
def gen_timer(hours, minutes, seconds):
    
    delta = timedelta(hours = hours, minutes = minutes, seconds = seconds)
    all_seconds =  int(delta.total_seconds())
    while all_seconds>=0:
        all_time = timedelta(seconds = all_seconds)
        
        yield all_time
        all_seconds-=1
        time.sleep(1)
        
        
 
if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('-fn', '--first_name', required=True, help='Имя')
    parser.add_argument('-ln', '--last_name', required=True, help='Фамилия')
    parser.add_argument('-ho', '--hours', type = int, required=True, help='Часы')
    parser.add_argument('-min', '--minutes', type = int, required=True, help='Минуты')
    parser.add_argument('-sec', '--seconds', type = int, required=True, help='Секунды')
    
    args = parser.parse_args()
    
    timee = datetime.now().strftime("%H:%M:%S")
    
    add_log(args.first_name, args.last_name, timee)
    
    for i in gen_timer(args.hours, args.minutes, args.seconds):
        print(i)
        
    print('ALARM!!!')

from datetime import datetime, timedelta
import time
import argparse
 
def add_log(first_name, last_name, timee):
    with open ('log2.txt', 'a', encoding='utf-8') as file:
        file.write(f'\n{first_name}, {last_name}, {timee}')
 
def gen_timer(minutes):
    
    delta = timedelta(minutes = minutes)
    all_seconds =  int(delta.total_seconds())
    while all_seconds>=0:
        all_time = timedelta(seconds = all_seconds)
        
        yield all_time
        all_seconds-=1
        time.sleep(1)
        
       
def run_prog(minutes, name_step):
    print(f'\nначало {name_step} - {minutes} мин.')
    
    for i in gen_timer(minutes):
        #h = i.seconds // 3600
        #m = (i.seconds % 3600) // 60
        #s = i.seconds % 60
       
        print(i)#print(f' {h:02d}:{m:02d}:{s:02d}')
    print(f'\nКонец этапа: {name_step}')
 
if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('-fn', '--first_name', required=True, help='Имя')
    parser.add_argument('-ln', '--last_name', required=True, help='Фамилия')
    parser.add_argument('-tf', '--time_focus', type = int, default = 25, help='минуты фокусировки')
    parser.add_argument('-lb', '--len_break', type = int, default = 5, help='минуты отдыха')
    parser.add_argument('-cc', '--count_cycles', type = int,default = 4, help='циклы')
    
    args = parser.parse_args()
    
    timee = datetime.now().strftime("%H:%M:%S")
    
    add_log(args.first_name, args.last_name, timee)
    
    for i in range (1, args.count_cycles +1):
        print (f'Запуск цикла {i}')
        run_prog(args.time_focus, 'Время фокусировки')
        
        if i < args.count_cycles:
            run_prog(args.len_break, 'Перерыв')
            
        
    print('ALARM!!!')
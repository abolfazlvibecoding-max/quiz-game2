# 
import time

question = [
    ('who is the best footbal player in the world ?' ,['A-messi','B-cr7','C-mansori','D-daei'],'A') ,
    ('who is the best actor in the world ?' , ['A-pit','B-jim karry','C-rdj','D-tom'],'B') ,
    ('what is the best car in the world ?' , ['A-BMW','B-benz','C-porche','D-ford'] , 'C')
]
BONOS = 10
PENALTI = 3
points = 0
for question , option , correct in question :
    print(question)
    
    for option in option :
        print(option)
        
    user_name = input('your answer :').upper()
    possible_answer = ['A','B','C','D']
    if user_name not in possible_answer :

        print('choose between A to D')
        
    if user_name == correct :
        points += BONOS
        print('your answer is correct :)')
        
    else :
        points -= PENALTI
        print('your answer is wrong :)')
        
    time.sleep(1)
    
print('your score :',points)
print('well done')
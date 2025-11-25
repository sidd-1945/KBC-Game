import time

Questions =[
    ['Q1: Adolf Hitler was born in which country?',['A: Germany','B: Poland','C: Austria', 'D: Belgium']],
    ['Q2: Currently Lionel Messi is playing for which club?',['A: Inter Miami','B: FC Barcelona','C: Paris Saint Germain', 'D: Al Nassr']],
    ['Q3: Which Country has B-2 Aircraft?',['A: China','B: Russia','C: USA', 'D: France']],
    ['Q4: Who defeated King Saladin at the age of 16?',['A: Chhatrapati Shivaji','B: Genghis Khan','C: Alexander III', 'D: King Baldwin 4']]
]
money = 0
while True:
    print('This question contains: 1000rs')
    print(Questions[0][0])
    print(Questions[0][1])
    print("Enter the option: ")
    a = input().upper()
    if a == 'C':
        money = money + 1000
        print('Yay! You won Rs: ',money)
    else:
        print('Wrong Answer')
        print('You won Rs: ',money)
        break
    time.sleep(2)

    print('This question contains: 5000rs')
    print(Questions[1][0])
    print(Questions[1][1])
    print("Enter the option: ")
    a = input().upper()
    if a == 'A':
        money = money + 5000
        print('Yay! You won Rs: ', money)
    else:
        print('Wrong Answer')
        print('You won Rs: ',money)
        break
    time.sleep(2)

    print('This question contains: 10000rs')
    print(Questions[2][0])
    print(Questions[2][1])
    print("Enter the option: ")
    a = input().upper()
    if a == 'C':
        money = money + 10000
        print('Yay! You won Rs: ', money)
    else:
        print('Wrong Answer')
        print('You won Rs: ', money)
        break
    time.sleep(2)

    print('This question contains: 20000rs')
    print(Questions[3][0])
    print(Questions[3][1])
    print("Enter the option: ")
    a = input().upper()
    if a == 'D':
        money = money + 20000
        print('Yay! You won Rs: ', money)
    else:
        print('Wrong Answer')
        print('You won Rs: ', money)
        break

    break

import colorama

colorama.init(autoreset=True)

TEXT_COLOR = colorama.Fore.CYAN 
INPUT_COLOR = colorama.Fore.BLUE
CHOICE_COLOR = colorama.Fore.MAGENTA
WIN_COLOR = colorama.Fore.GREEN
LOSE_COLOR = colorama.Fore.RED
DRAW_COLOR = colorama.Fore.WHITE


lives = 5
hunger = 100
thirst = 100 
energy = 150

print(f"{TEXT_COLOR}Вітаємо у Проклятому Королівстві!\nВаше завдання - вижити та знайти вихід")
while lives > 0:
    print(f"{TEXT_COLOR}Життя: {lives} Ситість: {hunger}  Cпрага: {thirst} Енергія: {energy}")
    print(f"{TEXT_COLOR}Ви стоїте перед Зруйнованими Воротами. Є два шляхи:")
    print(f"{CHOICE_COLOR}1)Відчинити їх силою (Але це може бути небезпечно)")
    print(f"{CHOICE_COLOR}2)Обійтикрізь вузьку стежку (Може там причаїлися істоти)")
    
    user_choice = int(input(f"{INPUT_COLOR}Що ви виберете? "))
    
    if user_choice == 1:
        print(f"{TEXT_COLOR}Ви штовхаєте ворота...\nВони піддаються, але шум привертає увагу когось у темряві...")
        
        print(f"{CHOICE_COLOR}1) Сховатися та чекати, поки вона піде.")
        print(f"{CHOICE_COLOR}2) Напасти на неї з каменем.")

        user_choice1 = int(input(f"{INPUT_COLOR}Що ви виберете? "))
        
        if user_choice1 == 1:
            print(f"{TEXT_COLOR}Ви сховалися, але істота почала наближатися. Ви повинні")
            
            print(f"{CHOICE_COLOR}1)Далеко відступити та знайти новий шлях.")
            print(f"{CHOICE_COLOR}2)Спробувати боротися з нею, використовуючи залишки сил.")
    
            user_choice2 =(int(input(f"{INPUT_COLOR}Що ви виберете? ")))
            if user_choice2 == 1:
                print(f"{TEXT_COLOR}Ви відступили, але тепер вам важко знайти шлях далі.")
                hunger -= 10
                thirst -= 10
                energy -= 25
            elif user_choice2 == 2:
                print(f"{TEXT_COLOR}Ви намагаєтесь боротися, але істота сильна. Ваші сили залишають вас.")
                hunger -= 20
                thirst -= 10
                energy -= 30
                
                print(f"{CHOICE_COLOR}1) Продовжити битву, сподіваючись на чудо.")
                print(f"{CHOICE_COLOR}2) Відступити і спробувати знайти укриття.")

                user_choice7 = int(input(f"{INPUT_COLOR}Що ви виберете? "))
                
                if user_choice7 == 1:
                    print(f"{LOSE_COLOR}Ви продовжуєте боротьбу, але сили на межі. Істота наносить смертельний удар.")
                    lives -= 5
                    hunger -= 25
                    thirst -= 15
                    energy -= 30
                    
                elif user_choice7 == 2:
                    print(f"{TEXT_COLOR}Ви відступаєте і знаходите укриття, але істота знаходить вас.")
                    lives -= 1
                    hunger -= 15
                    thirst -= 10
                    energy -= 20
                    
        elif user_choice1 == 2:
            print(f"{TEXT_COLOR}Ви намагаєтесь боротися, але істота сильна.\nВаші сили залишають вас.")
            lives -= 2
            hunger -= 15
            thirst -= 5
            energy -= 12
            
            print(f"{CHOICE_COLOR}1) Продовжити битву, сподіваючись перемогти.")
            print(f"{CHOICE_COLOR}2) Відступити, щоб знайти ліки.")
            
            user_choice3 = int(input(f"{INPUT_COLOR}Ваш вибір? "))
            
            if user_choice3 == 1:
                print(f"{TEXT_COLOR}Ви продовжуєте битву і врешті-решт перемагаєте істоту.")
                hunger -= 10
                thirst -= 5
                energy -= 15
                
                print(f"{CHOICE_COLOR}1) Оглянути тіло істоти на наявність цінних предметів.")
                print(f"{CHOICE_COLOR}2) Швидко піти, поки більше істот не з'явилося.")
                 
                user_choice8 = int(input(f"{INPUT_COLOR}Ваш вибір? "))
                
                if user_choice8 == 1:
                    print(f"{TEXT_COLOR}Ви обшукуєте тіло істоти і знаходите старий амулет.")
                    print(f"{TEXT_COLOR}Раптом земля починає тремтіти, і ви чуєте рев ще більшої істоти...")
                    
                    print(f"{CHOICE_COLOR}1) Бігти якомога швидше, поки ще є шанс.")
                    print(f"{CHOICE_COLOR}2) Приготуватися до бою і використати знайдений амулет.")
                    
                    user_choice9 = int(input(f"{INPUT_COLOR}Ваш вибір? "))
                    
                    if user_choice9 == 1:
                        print(f"{TEXT_COLOR}Ви втікаєте, ледве вирвавшись з лап смерті.")
                        print(f"{WIN_COLOR}Вам вдалося вижити, але це лише початок вашої подорожі.")
                        print(f"{WIN_COLOR}КІНЕЦЬ: Ви втекли з Проклятого Королівства, але його тіні вас переслідують...")
                        break
                    elif user_choice9 == 2:
                        print(f"{TEXT_COLOR}Ви використовуєте амулет, і він починає світитися.")
                        print(f"{TEXT_COLOR}Істота перед вами завмирає, ніби скута магією, а потім зникає.")
                        print(f"{WIN_COLOR}КІНЕЦЬ: Ви здобули силу, яка може врятувати це королівство. Але що тепер?")
                        break
                elif user_choice8 == 2:
                    print(f"{TEXT_COLOR}Ви швидко залишаєте місце битви, намагаючись уникнути подальших сутичок.")
                    print(f"{WIN_COLOR}КІНЕЦЬ: Вам вдалося вибратися живим, але ви не дізналися таємниць цього місця...")
                    break
            elif user_choice3 == 2:
                
                print(f"{TEXT_COLOR}Ви відступаєте, але важко знайти ліки на вашому шляху.")
                
                lives -= 1
                hunger -= 20
                thirst -= 10
                energy -= 15
    else:
        print(f"{TEXT_COLOR}Ви йдете стежкою, і перед вами зявляються дивні істоти. Ви повинні вибрати") 
        
        print(f"{CHOICE_COLOR}1)Продовжити рухатися обережно, сподіваючись, що вони вас не помітять.")
        print(f"{CHOICE_COLOR}2)Повернути назад та шукати інший шлях")     
        
        user_choice4= int(input(f"{INPUT_COLOR}Що ви виберете? "))
        
        if user_choice4 == 1:
            print(f"{TEXT_COLOR}Істоти не помітили вас, але ви натрапляєте на дивну долину.")
            
            print(f"{CHOICE_COLOR}1) Перейти в долину.")
            print(f"{CHOICE_COLOR}2) Повернути назад до лісу.")
            
            user_choice5 = int(input(f"{INPUT_COLOR}Що ви виберете? "))
            
            if user_choice5 == 1:
                print(f"{TEXT_COLOR}Ви йдете в долину, але сили на межі через голод і спрагу.")
                hunger -= 20
                thirst -= 20
                lives -= 2
                energy -= 15
            
            elif user_choice5 == 2:
                print(f"{TEXT_COLOR}Повертаючись до лісу, ви опиняєтеся на старому знайомому шляху).")
                hunger -= 10
                thirst -= 12
                energy -= 15
                
        elif user_choice4 == 2:
            print(f"{TEXT_COLOR}Ви повертаєтеся назад і знаходите похмуру печеру.")
            
            print(f"{CHOICE_COLOR}1) Дослідити печеру.")
            print(f"{CHOICE_COLOR}2) Вийти і йти далі по стежці.")
            
            user_choice6 = int(input(f"{INPUT_COLOR}Що ви виберете? "))
            
            if user_choice6 == 1:
                print(f"{TEXT_COLOR}Обережно оглянувши печеру, ви знаходите запаси їжі та води.")
                print(f"{TEXT_COLOR}Однак, поки ви набираєте припаси, ви помічаєте, що за вами спостерігає істота...")
                
                hunger += 30
                thirst += 30
                energy += 15
                
                print(f"{TEXT_COLOR}Життя: {lives} Ситість: {hunger}  Cпрага: {thirst} Енергія: {energy}")
                
                print(f"{CHOICE_COLOR}1) Оглянути істоту уважніше, можливо, у неї є щось цінне.")
                print(f"{CHOICE_COLOR}2) Тихо покинути печеру, поки істота не напала.")
                
                user_choice10 = int(input(f"{INPUT_COLOR}Ваш вибір? "))
                
                if user_choice10 == 1:
                    print(f"{TEXT_COLOR}Ви наважуєтеся підійти ближче і помічаєте, що істота мертва.")
                    print(f"{TEXT_COLOR}Серед її залишків ви знаходите старий амулет, вкритий дивними символами.")
                    print(f"{TEXT_COLOR}Раптом земля під вами починає тремтіти, а з глибини печери лунає грізний рев...")

                    print(f"{CHOICE_COLOR}1) Бігти з печери, поки ще є шанс.")
                    print(f"{CHOICE_COLOR}2) Приготуватися до бою та використати знайдений амулет.")

                    user_choice11 = int(input(f"{INPUT_COLOR}Ваш вибір? "))

                    if user_choice11 == 1:
                        print(f"{TEXT_COLOR}Ви стрімголов кидаєтеся до виходу, відчуваючи, як печера починає руйнуватися.")
                        print(f"{TEXT_COLOR}Ледве вирвавшись назовні, ви розумієте, що дивом врятувалися.")
                        print(f"{WIN_COLOR}КІНЕЦЬ: Ви покинули Прокляте Королівство, але таємниця амулета залишилася нерозгаданою...")
                        break
                    elif user_choice11 == 2:
                        print(f"{TEXT_COLOR}Ви піднімаєте амулет, і він починає світитися яскравим блакитним світлом.")
                        print(f"{TEXT_COLOR}Істота, що ось-ось мала напасти, завмирає, наче скута магією, а потім розчиняється в повітрі.")
                        print(f"{WIN_COLOR}КІНЕЦЬ: Ви здобули силу, яка може змінити долю цього королівства")
                        break
                elif user_choice10 == 2:
                    print(f"{TEXT_COLOR}Відчуваючи небезпеку, ви швидко залишаєте печеру, не озираючись назад.")
                    print(f"{WIN_COLOR}КІНЕЦЬ: Вам вдалося врятуватися, але ви так і не дізналися, що приховувала ця печера...")
                    break 
            elif user_choice6 == 2:
                print(f"{TEXT_COLOR}Ви вирішуєте не ризикувати і продовжуєте рухатися вперед.")
                print(f"{TEXT_COLOR}Після кількох годин шляху ви знаходите покинутий табір з запасами води та їжі.")
                
                hunger += 25
                thirst += 29
                energy += 11
                print(f"{TEXT_COLOR}Життя: {lives} Ситість: {hunger}  Cпрага: {thirst} Енергія: {energy}")
                
                print(f"{TEXT_COLOR}Після відпочинку ви відновлюєте сили та готуєтеся продовжити свою подорож.")
                print(f"{WIN_COLOR}КІНЕЦЬ: Вам вдалося вижити, знайти їжу та спокійно покинути Прокляте Королівство!")
                break
            
    if lives <= 0:
        print(f"{LOSE_COLOR}Ваші сили вичерпалися. Ви не змогли вижити в Проклятому Королівстві.")
        break
    if hunger <= 0:
        print(f"{LOSE_COLOR}Ви померли від голоду ")
        break
    if thirst <= 0:
        print(f"{LOSE_COLOR}Ви померли від спраги.")
        break
    if energy <= 0:
        print(f"{LOSE_COLOR}Ви дуже втомились(((.")
        break
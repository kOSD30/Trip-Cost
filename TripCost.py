import tkinter as tk
import datetime

def new_trip():
    print('=== Расход топлива калькулятор ===');

    distance = float(input('Введите количество километров: '));
    while distance < 0:
        print('Ошибка!')
        distance = float(input('Введите количество километров еще раз: '))

    rashod = float(input('Введите расход топлива(л/100): '));
    while rashod < 0:
        print('Ошибка!')
        rashod = float(input('Введите расход топлива еще раз(л/100): '))
        
    fuel = input('Какое у вас топливо бензин или дизель?').lower()
    while fuel != 'бензин' and fuel != 'дизель':
        print('Ошибка!')
        fuel = input('Может быть только топливо бензин или дизель?').lower()

    cena = float(input('Введите цену топлива за литр($): '));
    while cena < 0:
        cena = float(input('Введите цену топлива за литр($) еще раз: '))

    litry = (distance * rashod) /100;
    result = litry * cena;

    dateTime = datetime.datetime.now()

    print()
    print(dateTime.strftime("%x"))
    print(dateTime.strftime("%X"))
    print(f'Дистанция поездки: {distance:.2f}')
    print(f'Расход топлива: {rashod:.2f} (л/100)')
    print(f'Вид топлива: {fuel}')
    print(f'Цена топлива за литр: {cena:.2f} $')
    print(f"Будет израсходовано: {litry:.2f} л")
    print(f"Стоимость поездки: {result:.2f} €")

    text = f"""
        === Результат ===
        Дата: {dateTime.strftime("%x")}
        Время: {dateTime.strftime("%X")}
        Дистанция поездки: {distance:.2f}
        Расход топлива: {rashod:.2f}
        Вид топлива: {fuel}
        Цена топлива: {cena:.2f} $
        Будет израсходовано: {litry:.2f} л
        Стоимость поездки: {result:.2f} €
        ===========================
        """

    with open('historyTrip.txt', 'a', encoding='utf-8')as f:
        f.write(text)

def show_history():
        print('История поездок')
        with open('historyTrip.txt', 'r', encoding='utf-8')as f:
            print(f.read())

def history_clear():
        with open('historyTrip.txt', 'w', encoding='utf-8')as f:
            pass
        print('История очищенна')

while True:
    print('======== Trip Cost ========')
    print('1. Новая поездка')
    print('2. История поездок')
    print('3. Очистеть историю')
    print('4. Выход')

    menu = input('Выберите пункт: ')

    if menu == '1':
        new_trip()
        print()

    elif menu == '2':
        show_history()
        print()

    elif menu == '3':
        history_clear()
        print()

    elif menu == '4':
        print('До новых встреч!!')
        print()
        break
    
    else:
        print('Неверный пункт меню')
        print()


root = tk.Tk()
root.title('TripCost')


root.mainloop()
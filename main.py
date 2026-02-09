from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import date
from sound import sound_keeper

calc_text = calculate_salary()
employ_text = get_employees()


if __name__ == '__main__':
    print(calc_text)
    sound_keeper(calc_text)

    print(employ_text)
    sound_keeper(employ_text)

    print(f'Сегодня: {date.today()}')
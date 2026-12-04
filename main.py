from classes import *

print("\n\n")
airport = Airport("Московский аэропорт Домодедово имени М.В. Ломоносова", "DME")
print(airport.get_airport_info())

terminal_a = Terminal("Терминал A")
terminal_a.add_gate(Gate("A1"))
terminal_a.add_gate(Gate("A2"))
terminal_a.add_gate(Gate("A3"))
terminal_a.add_counter(CheckInCounter("A-101"))
terminal_a.add_counter(CheckInCounter("A-102"))

terminal_b = Terminal("Терминал B")
terminal_b.add_gate(Gate("B1"))
terminal_b.add_gate(Gate("B2"))
terminal_b.add_counter(CheckInCounter("B-201"))

airport.add_terminal(terminal_a)
airport.add_terminal(terminal_b)

print(terminal_a.get_terminal_info())
print(terminal_b.get_terminal_info())
print("\n\n")

#СОЗДАНИЕ АВИАКОМПАНИЙ

aeroflot = Airline("Аэрофлот", "SU")

aircraft1 = PassengerAircraft("Boeing 737", "RA-73001", 189)
aircraft1.set_seat_configuration("Economy", 150)
aircraft1.set_seat_configuration("Business", 39)

aircraft2 = PassengerAircraft("Airbus A320", "RA-32001", 180)
aircraft2.set_seat_configuration("Economy", 162)
aircraft2.set_seat_configuration("Business", 18)

cargo1 = CargoAircraft("Boeing 747F", "RA-74701", 100, 850.0, 120000.0)
cargo1.add_cargo(80000)

aeroflot.add_aircraft(aircraft1)
aeroflot.add_aircraft(aircraft2)
aeroflot.add_aircraft(cargo1)

airport.add_airline(aeroflot)

print(aeroflot.get_airline_info())
print(aircraft1.get_aircraft_info())
print(aircraft2.get_aircraft_info())
print(cargo1.get_aircraft_info())

s7 = Airline("S7 Airlines", "S7")

aircraft3 = PassengerAircraft("Airbus A319", "RA-31901", 140)
aircraft3.set_seat_configuration("Economy", 128)
aircraft3.set_seat_configuration("Business", 12)

s7.add_aircraft(aircraft3)
airport.add_airline(s7)

print(s7.get_airline_info())
print(aircraft3.get_aircraft_info())
print("\n\n")

#СОЗДАНИЕ ЭКИПАЖЕЙ

pilot1 = Pilot(
    PersonalDetails("Иван Петров", "4518 234567", "1980-05-15"),
    "P-001", 5000, "ATPL",
)
pilot1.add_certification("Boeing 737")
pilot1.add_certification("Airbus A320")

pilot2 = Pilot(
    PersonalDetails("Сергей Смирнов", "4519 345678", "1985-08-20"),
    "P-002", 3500, "CPL",
)
pilot2.add_certification("Airbus A320")
pilot2.add_certification("Airbus A319")

print(pilot1.get_personal_info())
print(pilot2.get_personal_info())

attendant1 = FlightAttendant(
    PersonalDetails("Анна Иванова", "4520 456789", "1990-03-10"),
    "FA-001", 1200, True,
)
attendant1.add_language("Русский")
attendant1.add_language("Английский")
attendant1.add_language("Немецкий")

attendant2 = FlightAttendant(
    PersonalDetails("Мария Козлова", "4521 567890", "1992-07-25"),
    "FA-002", 800,
)
attendant2.add_language("Русский")
attendant2.add_language("Английский")

print(attendant1.get_personal_info())
print(attendant2.get_personal_info())
print("\n\n")

#СОЗДАНИЕ ПАССАЖИРОВ

passenger1 = Passenger(
    PersonalDetails("Алексей Сидоров", "4522 678901", "1995-12-05"),
    "SU-1234", "Economy",
)

luggage1_1 = HandLuggage("4522 678901", 8.5, 50, ["книга", "ноутбук", "одежда"])
luggage1_2 = CheckedLuggage("4522 678901", 20.0, False, False)

passenger1.add_luggage(luggage1_1)
passenger1.add_luggage(luggage1_2)

print(passenger1.get_personal_info())
print(luggage1_1.get_luggage_info())
print(luggage1_2.get_luggage_info())

passenger2 = Passenger(
    PersonalDetails("Ольга Николаева", "4523 789012", "1988-04-18"),
    "SU-1235", "Business",
)

luggage2_1 = HandLuggage("4523 789012", 12.0, 60, ["косметика", "планшет"])
luggage2_2 = CheckedLuggage("4523 789012", 18.5, True, True)

passenger2.add_luggage(luggage2_1)
passenger2.add_luggage(luggage2_2)

print(passenger2.get_personal_info())
print(luggage2_1.get_luggage_info())
print(luggage2_2.get_luggage_info())

passenger3 = Passenger(
    PersonalDetails("Дмитрий Волков", "4524 890123", "1992-11-30"),
    "SU-1236", "Economy",
)

luggage3_1 = HandLuggage("4524 890123", 7.0, 45, ["телефон", "складной нож", "документы"])
luggage3_2 = CheckedLuggage("4524 890123", 15.0, False, False)

passenger3.add_luggage(luggage3_1)
passenger3.add_luggage(luggage3_2)

print(passenger3.get_personal_info())
print(luggage3_1.get_luggage_info())
print(luggage3_2.get_luggage_info())
print("\n\n")

#СОЗДАНИЕ РЕЙСА

flight_number = "SU-123"
flight1 = Flight(flight_number, aircraft1)
flight1.add_crew_member(pilot1)
flight1.add_crew_member(attendant1)
flight1.add_crew_member(attendant2)

aeroflot.add_flight(flight1)

print(flight1.get_flight_info())
print("Самолёт:", aircraft1._model)
print("Командир:", pilot1._name)
print("\n\n")

#СЕРВИСЫ

checkin_service = CheckInService()
security_service = SecurityService()
boarding_service = BoardingService()

print("\n\n")

#ПРОЦЕСС РЕГИСТРАЦИИ

gate = terminal_a.find_available_gate()
terminal_a.find_available_counter().assign_flight(flight_number)

passengers = [passenger1, passenger2, passenger3]

for passenger in passengers:
    print("Регистрация:", passenger._name)
    
    if checkin_service.check_in_passenger(passenger, flight1):
        boarding_pass = format_boarding_pass(passenger, flight1, gate._gate_number)
        print("Регистрация успешна")
        print(boarding_pass.replace("\n", "\n  "))
    else:
        print("Регистрация отклонена")
print("\n\n")

#ПРОВЕРКА БЕЗОПАСНОСТИ

for passenger in passengers:
    print("Проверка безопасности:", passenger._name)
    
    if security_service.check_passenger(passenger):
        print("Документы проверены")
    else:
        print("Проблема с документами")
        continue
    
    luggage_ok, violations = security_service.check_luggage(passenger)
    
    if luggage_ok:
        print("Багаж в норме")
    else:
        print("Нарушения в багаже:")
        print(violations)
        
        dangerous = passenger.get_dangerous_items_list()
        if dangerous:
            print("Обнаружены опасные предметы:", ", ".join(dangerous))
            print("Пассажир не допущен к полёту!")
print("\n\n")

#ПРОЦЕСС ПОСАДКИ

gate.assign_flight(flight1)
print(gate.get_gate_info())

for passenger in passengers:
    print("Посадка:", passenger._name)
    
    if not passenger.check_prohibited_items():
        print("Отказано: опасные предметы в багаже")
        continue
    
    if boarding_service.board_passenger(passenger, flight1):
        print("На борту")
    else:
        print("Посадка отклонена")

print(flight1.get_flight_info())
print("\n\n")

#ЗАВЕРШЕНИЕ ПОСАДКИ

if boarding_service.complete_boarding(flight1):
    print("Посадка завершена")
    print(flight1.get_flight_info())
else:
    print("Невозможно завершить посадку")
print("\n\n")

#ПРЕДПОЛЁТНАЯ ПРОВЕРКА

print("Проверка самолёта:", aircraft1._model)

if aircraft1.perform_preflight_check():
    print("Самолёт готов")
else:
    print("Самолёт не готов")

print("Проверка безопасности рейса:")
if flight1.security_check():
    print("Все проверки пройдены")
else:
    print("Проблемы с безопасностью")

dangerous_items = flight1.get_dangerous_items()
if dangerous_items:
    print("ОБНАРУЖЕНЫ НАРУШЕНИЯ:")
    print(dangerous_items)
print("\n\n")

#ПОДГОТОВКА К ВЗЛЁТУ

print("Расчёт топлива для рейса на 1500 км:")
fuel_needed = aircraft1.calculate_fuel_needs(1500)
print(f"Требуется топлива: {fuel_needed:.2f} литров")

print("Подготовка к взлёту:")
if flight1.prepare_for_takeoff():
    print(flight1.get_flight_info())
else:
    print("Рейс не готов к взлёту")
print("\n\n")

#ВЗЛЁТ И ПОЛЁТ

print("Взлёт рейса", flight1._flight_number)
if flight1.takeoff():
    print(flight1.get_flight_info())
    gate.release_for_departed_flight()
    print(gate.get_gate_info())
else:
    print("Взлёт невозможен")

print("Полёт:")
print("Экипаж:", flight1.get_crew_count(), "человек")
print("Пассажиров:", flight1.get_passenger_count())
print("Статус:", flight1.get_status())
print("\n\n")

#ПОСАДКА САМОЛЁТА

print("Посадка самолёта:")
if flight1.land():
    print(flight1.get_flight_info())
else:
    print("Ошибка посадки")
print("\n\n")

#ПОЛИМОРФИЗМ

print("Обработка разных типов самолётов:")
all_aircraft = [aircraft1, aircraft2, aircraft3, cargo1]

for aircraft in all_aircraft:
    print(aircraft.get_aircraft_info())
    print("Предполётная проверка:", "Да" if aircraft.perform_preflight_check() else "Нет")
    print(f"Топливо на 1000 км: {aircraft.calculate_fuel_needs(1000)} л")

print("Обработка разных типов персонала:")
all_crew = [pilot1, pilot2, attendant1, attendant2]

for member in all_crew:
    print(member.get_personal_info())
    print("Документы:", "В порядке" if member.validate_documents() else "Проблема")

print("Обработка разных типов багажа:")
all_luggage = [luggage1_1, luggage1_2, luggage2_1, luggage2_2, luggage3_1, luggage3_2]

for luggage in all_luggage:
    print(luggage.get_luggage_info())
print("\n\n")

#ИТОГОВАЯ СТАТИСТИКА

print(airport.get_airport_info())

print("Авиакомпании:")
for airline in [aeroflot, s7]:
    print(airline.get_airline_info())
    print("Активных рейсов:", len(airline.get_active_flights()))

print("Терминалы:")
for terminal in [terminal_a, terminal_b]:
    print(terminal.get_terminal_info())


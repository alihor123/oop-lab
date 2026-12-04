from abc import ABC, abstractmethod


# ИНТЕРФЕЙСЫ


# Интерфейс для проверки безопасности
class ICheckable(ABC):
    
    # Проверка безопасности
    @abstractmethod
    def security_check(self):
        pass
    
    # Получить список опасных предметов
    @abstractmethod
    def get_dangerous_items(self):
        pass


# Интерфейс для посадки пассажиров
class IBoardable(ABC):
    
    # Посадить пассажира
    @abstractmethod
    def board_passenger(self, passenger: 'Passenger'):
        pass
    
    # Завершить посадку
    @abstractmethod
    def complete_boarding(self):
        pass


# Интерфейс для работы с багажом
class ILuggagable(ABC):
    
    # Подсчитать вес багажа
    @abstractmethod
    def luggage_all_weight(self):
        pass
    
    # Добавить багаж
    @abstractmethod
    def add_luggage(self, luggage: 'Luggage'):
        pass
    
    # Проверить запрещённые предметы
    @abstractmethod
    def check_prohibited_items(self):
        pass


# Интерфейс для управления полётом
class IFlyable(ABC):
    
    # Подготовка к взлёту
    @abstractmethod
    def prepare_for_takeoff(self):
        pass
    
    # Взлёт
    @abstractmethod
    def takeoff(self):
        pass
    
    # Посадка
    @abstractmethod
    def land(self):
        pass


# ОБЩИЕ КЛАССЫ


# Абстрактный человек
class Person(ABC):
    
    def __init__(self, name: str, passport_number: str, date_of_birth):
        self._name = name
        self._passport_number = passport_number
        self._date_of_birth = date_of_birth

    # Получить информацию
    @abstractmethod
    def get_personal_info(self):
        pass

    # Проверка документов
    def validate_documents(self):
        if self._passport_number and len(self._passport_number) > 0:
            return True
        return False


# Пассажир
class Passenger(Person, ILuggagable):
    
    def __init__(self, name: str, passport_number: str, date_of_birth, ticket_number: str, seat_class: str):
        super().__init__(name, passport_number, date_of_birth)
        self._ticket_number = ticket_number
        self._seat_class = seat_class
        self._luggage = []

    # Добавить багаж
    def add_luggage(self, luggage: 'Luggage'):
        self._luggage.append(luggage)

    # Подсчитать общий вес багажа
    def luggage_all_weight(self):
        return sum(luggage.get_weight() for luggage in self._luggage)

    # Проверить наличие запрещённых предметов
    def check_prohibited_items(self):
        for luggage in self._luggage:
            if isinstance(luggage, HandLuggage):
                if not luggage.check_restrictions():
                    return False
                if luggage.has_dangerous_items():
                    return False
        return True

    # Список опасных предметов в багаже пассажира
    def get_dangerous_items_list(self):
        dangerous = []
        for luggage in self._luggage:
            if isinstance(luggage, HandLuggage):
                items = luggage.get_dangerous_items()
                if items:
                    dangerous.extend(items)
        return dangerous

    # Удалить багаж
    def remove_luggage(self, luggage: 'Luggage'):
        if luggage in self._luggage:
            self._luggage.remove(luggage)

    # Количество единиц багажа
    def get_luggage_count(self):
        return len(self._luggage)

    # Список багажа
    def get_luggage_list(self):
        return self._luggage.copy()

    # Информация о пассажире
    def get_personal_info(self):
        return (f"Пассажир: {self._name}, Паспорт: {self._passport_number}, "
                f"Билет: {self._ticket_number}, Класс: {self._seat_class}, "
                f"Багаж: {len(self._luggage)} шт., Вес: {self.luggage_all_weight():.1f} кг")


# Абстрактный член экипажа
class CrewMember(Person, ABC):
    
    def __init__(self, name: str, passport_number: str, date_of_birth, employee_id: str, flight_hours: int):
        super().__init__(name, passport_number, date_of_birth)
        self._employee_id = employee_id
        self._flight_hours = flight_hours

    # Часы полета
    def add_flight_hours(self, hours: int):
        self._flight_hours += hours

    # Получить часы полета
    def get_flight_hours(self):
        return self._flight_hours


# Пилот
class Pilot(CrewMember):
    
    def __init__(self, name: str, passport_number: str, date_of_birth, employee_id: str, 
                 flight_hours: int, license_type: str):
        super().__init__(name, passport_number, date_of_birth, employee_id, flight_hours)
        self._license_type = license_type
        self._aircraft_certifications = []

    # Добавить сертификат
    def add_certification(self, aircraft_type: str):
        if aircraft_type not in self._aircraft_certifications:
            self._aircraft_certifications.append(aircraft_type)

    # Удалить сертификат
    def remove_certification(self, aircraft_type: str):
        if aircraft_type in self._aircraft_certifications:
            self._aircraft_certifications.remove(aircraft_type)

    # Получить список сертификатов
    def get_certifications(self):
        return self._aircraft_certifications.copy()

    # Проверить наличие сертификата
    def has_certification(self, aircraft_type: str):
        return aircraft_type in self._aircraft_certifications

    # Получить информацию о пилоте
    def get_personal_info(self):
        certs = ", ".join(self._aircraft_certifications) if self._aircraft_certifications else "нет"
        return (f"Пилот: {self._name}, ID: {self._employee_id}, "
                f"Лицензия: {self._license_type}, Налёт: {self._flight_hours} ч, "
                f"Сертификаты: {certs}")

    # Проверка документов пилота
    def validate_documents(self):
        if (super().validate_documents() 
            and self._license_type 
            and len(self._aircraft_certifications) > 0):
            return True
        return False
       

# Бортпроводник
class FlightAttendant(CrewMember):
    
    def __init__(self, name: str, passport_number: str, date_of_birth, employee_id: str, 
                 flight_hours: int, has_medical_training: bool = False):
        super().__init__(name, passport_number, date_of_birth, employee_id, flight_hours)
        self._languages = []
        self._has_medical_training = has_medical_training

    # Добавить язык
    def add_language(self, language: str):
        if language not in self._languages:
            self._languages.append(language)

    # Удалить язык
    def remove_language(self, language: str):
        if language in self._languages:
            self._languages.remove(language)

    # Получить список языков
    def get_languages(self):
        return self._languages.copy()

    # Проверить знание языка
    def speaks_language(self, language: str):
        return language in self._languages

    # Установить статус медицинской подготовки
    def set_medical_training(self, has_training: bool):
        self._has_medical_training = has_training

    # Проверить наличие медицинской подготовки
    def has_medical_training(self):
        return self._has_medical_training

    # Получить информацию о бортпроводнике
    def get_personal_info(self):
        medical = "есть" if self._has_medical_training else "нет"
        languages = ", ".join(self._languages) if self._languages else "не указаны"
        return (f"Бортпроводник: {self._name}, ID: {self._employee_id}, "
                f"Налёт: {self._flight_hours} ч, Языки: {languages}, "
                f"Медподготовка: {medical}")

    # Проверка документов бортпроводника
    def validate_documents(self):
        return super().validate_documents() and len(self._languages) > 0


# КЛАССЫ САМОЛЁТОВ

# Абстрактный базовый класс для самолётов
class Aircraft(ABC):
    
    def __init__(self, model: str, registration_number: str, max_capacity: int):
        self._model = model
        self._registration_number = registration_number
        self._max_capacity = max_capacity

    # Предполётную проверка
    @abstractmethod
    def perform_preflight_check(self):
        pass

    # Рассчитать потребность в топливе
    def calculate_fuel_needs(self, distance: float):
        consumption = 3.5 #приблизительное потребление л/км/т
        weight = self._max_capacity * 80 #Средний вес пассажира в кг
        return distance * consumption * (weight / 1000)

    # Базовая информация о самолете 
    def get_aircraft_info(self):
        return (f"Модель: {self._model}, Рег. номер: {self._registration_number}, "
                f"Вместимость: {self._max_capacity}")


# Пассажирский самолёт
class PassengerAircraft(Aircraft):
    
    def __init__(self, model: str, registration_number: str, max_capacity: int):
        super().__init__(model, registration_number, max_capacity)
        self._seat_configuration = {}
        self._current_passengers = 0

    # Установить конфигурацию мест
    def set_seat_configuration(self, seat_class: str, count: int):

        #обновление общего количества мест
        total_seats = sum(self._seat_configuration.values()) - self._seat_configuration.get(seat_class, 0) + count
        
        if total_seats > self._max_capacity:
            raise ValueError(f"Превышена вместимость {self._max_capacity}")
        
        self._seat_configuration[seat_class] = count

    # Конфигурация мест
    def get_seat_configuration(self):
        return self._seat_configuration.copy()
    
    # Добавить пассажира
    def add_passenger(self, seat_class: str):
        if seat_class not in self._seat_configuration:
            raise ValueError(f"Класс {seat_class} не найден")
        
        if self.get_available_seats() <= 0:
            raise ValueError("Нет доступных мест")
        
        self._current_passengers += 1

    # Удалить пассажира
    def remove_passenger(self):
        if self._current_passengers > 0:
            self._current_passengers -= 1

    # Количество свободных мест
    def get_available_seats(self):
        total_seats = sum(self._seat_configuration.values())
        return total_seats - self._current_passengers

    # Количество пассажиров
    def get_passenger_count(self):
        return self._current_passengers

    # Выполнить предполётную проверку
    def perform_preflight_check(self):
        return (len(self._seat_configuration) > 0 and 
                self._current_passengers <= sum(self._seat_configuration.values()))

    # Потребность в топливе с учётом груза
    def calculate_fuel_needs(self, distance: float):
        consumption = 3.5
        weight = self._current_passengers * 80
        return distance * consumption * (weight / 1000)

    # Информация
    def get_aircraft_info(self):
        base_info = super().get_aircraft_info()
        config = ", ".join([f"{cls}: {count}" for cls, count in self._seat_configuration.items()])
        return f"{base_info}, Конфигурация: {config or 'не настроена'}, Пассажиров: {self._current_passengers}"


# Грузовой самолёт
class CargoAircraft(Aircraft):
    
    def __init__(self, model: str, registration_number: str, max_capacity: int, cargo_hold_volume: float, max_cargo_weight: float):
        super().__init__(model, registration_number, max_capacity)
        self._cargo_hold_volume = cargo_hold_volume
        self._max_cargo_weight = max_cargo_weight
        self._current_cargo_weight = 0

    # Добавить груз
    def add_cargo(self, weight: float):
        if self._current_cargo_weight + weight > self._max_cargo_weight:
            raise ValueError(f"Превышен максимальный вес {self._max_cargo_weight} кг")
        
        self._current_cargo_weight += weight

    # Удалить груз
    def remove_cargo(self, weight: float):
        if self._current_cargo_weight - weight < 0:
            raise ValueError("Недостаточно груза для удаления")
        
        self._current_cargo_weight -= weight

    # Текущий вес груза
    def get_current_cargo_weight(self):
        return self._current_cargo_weight

    # Доступный вес
    def get_available_weight(self):
        return self._max_cargo_weight - self._current_cargo_weight

    # Предполётнпя проверка
    def perform_preflight_check(self):
        return self._current_cargo_weight <= self._max_cargo_weight

    # Потребность в топливе с учётом груза
    def calculate_fuel_needs(self, distance: float):
        consumption = 3.5
        weight = self._current_cargo_weight
        return distance * consumption * (weight / 1000)

    # Информация
    def get_aircraft_info(self):
        base_info = super().get_aircraft_info()
        return (f"{base_info}, Объём: {self._cargo_hold_volume} м³, "
                f"Макс. вес груза: {self._max_cargo_weight} кг, "
                f"Текущий груз: {self._current_cargo_weight} кг")

# БАГАЖ

# Базовый класс багажа
class Luggage:
    
    def __init__(self, owner_passport: str, weight: float, luggage_type: str):
        self._owner_passport = owner_passport
        self._weight = weight
        self._luggage_type = luggage_type
    
    # Получить паспорт владельца
    def get_owner_passport(self):
        return self._owner_passport
    
    # Получить вес
    def get_weight(self):
        return self._weight
    
    # Получить тип багажа
    def get_luggage_type(self):
        return self._luggage_type
    
    # Получить информацию о багаже
    def get_luggage_info(self):
        return f"Владелец: {self._owner_passport}, Вес: {self._weight} кг, Тип: {self._luggage_type}"


# Ручная кладь
class HandLuggage(Luggage):
    
    MAX_WEIGHT = 10.0
    MAX_SIZE = 55
    
    # Список запрещённых предметов
    PROHIBITED_ITEMS = [
        "нож", "ножницы", "пистолет", "оружие", "взрывчатка",
        "бомба", "граната", "газовый баллончик", "зажигалка",
        "спички", "острые предметы", "жидкость", "аэрозоль"
    ]
    
    def __init__(self, owner_passport: str, weight: float, size: int, contents: list = None):
        super().__init__(owner_passport, weight, "Ручная кладь")
        self._size = size
        self._contents = contents if contents else []
        self._restriction_description = None
    
    # Добавить предмет в содержимое
    def add_item(self, item: str):
        self._contents.append(item.lower())
    
    # Удалить предмет из содержимого
    def remove_item(self, item: str):
        item_lower = item.lower()
        if item_lower in self._contents:
            self._contents.remove(item_lower)
    
    # Получить содержимое
    def get_contents(self):
        return self._contents.copy()
    
    # Проверить соответствие ограничениям по весу и размеру
    def check_restrictions(self):
        return self._weight <= self.MAX_WEIGHT and self._size <= self.MAX_SIZE
    
    # Проверить наличие опасных предметов
    def has_dangerous_items(self):
        for item in self._contents:
            if any(prohibited in item.lower() for prohibited in self.PROHIBITED_ITEMS):
                return True
        return False
    
    # Получить список опасных предметов
    def get_dangerous_items(self):
        dangerous = []
        for item in self._contents:
            if any(prohibited in item.lower() for prohibited in self.PROHIBITED_ITEMS):
                dangerous.append(item)
        return dangerous
    
    # Получить размер
    def get_size(self):
        return self._size
    
    # Получить информацию о ручной клади
    def get_luggage_info(self):
        base_info = super().get_luggage_info()
        self._restriction_description = (
            "соответствует" if self.check_restrictions() else "не соответствует"
        )
        dangerous = self.get_dangerous_items()
        danger_str = f", Опасные предметы: {', '.join(dangerous)}" if dangerous else ""
        return f"{base_info}, Размер: {self._size} см, Ограничения: {self._restriction_description}{danger_str}"


# Регистрируемый багаж
class CheckedLuggage(Luggage):
    
    def __init__(self, owner_passport: str, weight: float, is_fragile: bool = False, needs_special_handling: bool = False):
        super().__init__(owner_passport, weight, "Регистрируемый багаж")
        self._is_fragile = is_fragile
        self._needs_special_handling = needs_special_handling
    
    # Проверить хрупкость
    def is_fragile(self):
        return self._is_fragile
    
    # Проверить необходимость особой обработки
    def needs_special_handling(self):
        return self._needs_special_handling
    
    # Установить хрупкость
    def set_fragile(self, is_fragile: bool):
        self._is_fragile = is_fragile
    
    # Получить информацию о регистрируемом багаже
    def get_luggage_info(self):
        base_info = super().get_luggage_info()
        fragile = "хрупкий" if self._is_fragile else "обычный"
        special = "особая обработка" if self._needs_special_handling else "стандарт"
        return f"{base_info}, Статус: {fragile}, {special}"


# РЕЙС


# Рейс
class Flight(IBoardable, IFlyable, ICheckable):
    
    def __init__(self, flight_number: str, aircraft: Aircraft):
        self._flight_number = flight_number
        self._aircraft = aircraft
        self._passengers = []
        self._crew = []
        self._status = "Подготовка"
        self._boarding_completed = False
    
    # Посадить пассажира
    def board_passenger(self, passenger: Passenger):
        if not isinstance(self._aircraft, PassengerAircraft):
            return False
        
        if self._aircraft.get_available_seats() <= 0:
            return False
        
        self._passengers.append(passenger)
        self._aircraft.add_passenger(passenger._seat_class)
        return True
    
    # Завершить посадку
    def complete_boarding(self):
        if len(self._passengers) == 0:
            return False
        
        self._boarding_completed = True
        self._status = "Готов к взлёту"
        return True
    
    # Подготовка к взлёту
    def prepare_for_takeoff(self):
        if not self._boarding_completed or not self._aircraft.perform_preflight_check():
            return False
        
        self._status = "Готов к взлёту"
        return True
    
    # Взлёт
    def takeoff(self):
        if self._status != "Готов к взлёту":
            return False
        
        self._status = "В полёте"
        return True
    
    # Посадка
    def land(self):
        if self._status != "В полёте":
            return False
        
        self._status = "Приземлился"
        return True
    
    # Проверка безопасности
    def security_check(self):
        for p in self._passengers:
            if not p.validate_documents():
                return False
            if not p.check_prohibited_items():
                return False
        return True
    
    # Получить список опасных предметов
    def get_dangerous_items(self):
        violations = []
        for passenger in self._passengers:
            dangerous_items = passenger.get_dangerous_items_list()
            if dangerous_items:
                violations.append(f"Пассажир {passenger._passport_number}: {', '.join(dangerous_items)}")
            
            for luggage in passenger.get_luggage_list():
                if isinstance(luggage, HandLuggage) and not luggage.check_restrictions():
                    violations.append(f"Пассажир {passenger._passport_number}: превышение габаритов/веса")
        
        return "; ".join(violations) if violations else ""
    
    # Добавить члена экипажа
    def add_crew_member(self, crew_member: CrewMember):
        self._crew.append(crew_member)
    
    # Получить количество экипажа
    def get_crew_count(self):
        return len(self._crew)
    
    # Получить количество пассажиров
    def get_passenger_count(self):
        return len(self._passengers)
    
    # Получить статус
    def get_status(self):
        return self._status
    
    # Получить информацию о рейсе
    def get_flight_info(self):
        return (f"Рейс: {self._flight_number}, Статус: {self._status}, "
                f"Пассажиров: {len(self._passengers)}, Экипаж: {len(self._crew)}")


class FlightStatusService:
    def __init__(self, flight: Flight):
        self._flight = flight

    def get_flight_info(self):
        return self._flight.get_flight_info()

    def get_status(self):
        return self._flight.get_status()

    def get_passenger_count(self):
        return self._flight.get_passenger_count()


# АВИАКОМПАНИЯ

class Airline:
    
    def __init__(self, name: str, code: str):
        self._name = name
        self._code = code
        self._fleet = []
        self._flights = []
    
    # Добавить самолёт
    def add_aircraft(self, aircraft: Aircraft):
        self._fleet.append(aircraft)
    
    # Удалить самолёт
    def remove_aircraft(self, aircraft: Aircraft):
        if aircraft in self._fleet:
            self._fleet.remove(aircraft)
            return True
        return False
    
    # Получить размер флота
    def get_fleet_size(self):
        return len(self._fleet)
    
    # Найти самолёт по номеру
    def find_aircraft_by_registration(self, registration_number: str):
        for aircraft in self._fleet:
            if aircraft._registration_number == registration_number:
                return aircraft
        return None
    
    # Добавить рейс
    def add_flight(self, flight: Flight):
        self._flights.append(flight)
    
    # Удалить рейс
    def remove_flight(self, flight: Flight):
        if flight in self._flights:
            self._flights.remove(flight)
            return True
        return False
    
    # Получить количество рейсов
    def get_flights_count(self):
        return len(self._flights)
    
    # Найти рейс по номеру
    def find_flight_by_number(self, flight_number: str):
        for flight in self._flights:
            if flight._flight_number == flight_number:
                return flight
        return None
    
    # Получить активные рейсы
    def get_active_flights(self):
        return [f for f in self._flights if f.get_status() == "В полёте"]
    
    # Получить информацию об авиакомпании
    def get_airline_info(self):
        return (f"Авиакомпания: {self._name}, Код: {self._code}, "
                f"Флот: {len(self._fleet)}, Рейсов: {len(self._flights)}")


# АЭРОПОРТ


# Выход на посадку
class Gate:
    
    def __init__(self, gate_number: str):
        self._gate_number = gate_number
        self._is_available = True
        self._assigned_flight = None
    
    # Проверить доступность
    def is_available(self):
        return self._is_available
    
    # Назначить рейс
    def assign_flight(self, flight: Flight):
        if self._is_available:
            self._assigned_flight = flight
            self._is_available = False
            return True
        return False
    
    # Освободить выход
    def release(self):
        self._assigned_flight = None
        self._is_available = True
    
    def release_for_departed_flight(self):
        if self._assigned_flight is None:
            return False
        if self._assigned_flight.get_status() != "В полёте":
            return False
        self.release()
        return True

    # Получить информацию о выходе
    def get_gate_info(self):
        status = "свободен" if self._is_available else f"занят ({self._assigned_flight._flight_number})"
        return f"Выход {self._gate_number}: {status}"


# Стойка регистрации
class CheckInCounter:
    
    def __init__(self, counter_number: str):
        self._counter_number = counter_number
        self._is_available = True
        self._assigned_flight_number = None
    
    # Проверить доступность
    def is_available(self):
        return self._is_available
    
    # Назначить рейс
    def assign_flight(self, flight_number: str):
        if self._is_available:
            self._assigned_flight_number = flight_number
            self._is_available = False
            return True
        return False
    
    # Освободить стойку
    def release(self):
        self._assigned_flight_number = None
        self._is_available = True
    
    # Получить информацию о стойке
    def get_counter_info(self):
        status = "свободна" if self._is_available else f"занята ({self._assigned_flight_number})"
        return f"Стойка {self._counter_number}: {status}"


# Терминал аэропорта
class Terminal:
    
    def __init__(self, name: str):
        self._name = name
        self._gates = []
        self._counters = []
    
    # Добавить выход
    def add_gate(self, gate: Gate):
        self._gates.append(gate)
    
    # Добавить стойку
    def add_counter(self, counter: CheckInCounter):
        self._counters.append(counter)
    
    # Найти свободный выход
    def find_available_gate(self, priority=None):
        gates = self._gates
        if priority is not None:
            gates = sorted(gates, key=priority)
        return next((gate for gate in gates if gate.is_available()), None)
    
    # Найти свободную стойку
    def find_available_counter(self):
        for counter in self._counters:
            if counter.is_available():
                return counter
        return None
    
    # Получить информацию о терминале
    def get_terminal_info(self):
        return f"Терминал: {self._name}, Выходов: {len(self._gates)}, Стоек: {len(self._counters)}"


# Аэропорт
class Airport:
    
    def __init__(self, name: str, code: str):
        self._name = name
        self._code = code
        self._terminals = []
        self._airlines = []
    
    # Добавить терминал
    def add_terminal(self, terminal: Terminal):
        self._terminals.append(terminal)
    
    # Добавить авиакомпанию
    def add_airline(self, airline: Airline):
        self._airlines.append(airline)
    
    # Найти терминал по имени
    def find_terminal_by_name(self, name: str):
        for terminal in self._terminals:
            if terminal._name == name:
                return terminal
        return None
    
    # Найти авиакомпанию по коду
    def find_airline_by_code(self, code: str):
        for airline in self._airlines:
            if airline._code == code:
                return airline
        return None
    
    # Получить информацию об аэропорте
    def get_airport_info(self):
        return (f"Аэропорт: {self._name}, Код: {self._code}, "
                f"Терминалов: {len(self._terminals)}, Авиакомпаний: {len(self._airlines)}")


# СЕРВИСЫ

# Сервис регистрации
class CheckInService:
    
    def __init__(self):
        self._registered_passengers = []
        self._boarding_pass_title = "ПОСАДОЧНЫЙ ТАЛОН"
        self._boarding_pass_labels = ("Пассажир", "Рейс", "Место", "Выход")
    
    # Зарегистрировать пассажира
    def check_in_passenger(self, passenger: Passenger, flight: Flight):
        if not passenger.validate_documents() or passenger in self._registered_passengers:
            return False
        
        self._registered_passengers.append(passenger)
        return True
    
    # Посадочный талон
    def generate_boarding_pass(self, passenger: Passenger, flight: Flight, gate: str):
        values = (passenger._name, flight._flight_number, passenger._seat_class, gate)
        lines = [self._boarding_pass_title]
        lines.extend(f"{label}: {value}" for label, value in zip(self._boarding_pass_labels, values))
        return "\n".join(lines)


# Сервис безопасности
class SecurityService:
    
    def __init__(self):
        self._checked_passengers = []
    
    # Проверить пассажира
    def check_passenger(self, passenger: Passenger):
        if not passenger.validate_documents():
            return False
        
        self._checked_passengers.append(passenger)
        return True
    
    # Проверить багаж
    def check_luggage(self, passenger: Passenger):
        violations = []
        
        for luggage in passenger.get_luggage_list():
            if isinstance(luggage, HandLuggage):
                if not luggage.check_restrictions():
                    violations.append(f"Превышение габаритов/веса: {luggage.get_weight()} кг, {luggage.get_size()} см")
                
                dangerous = luggage.get_dangerous_items()
                if dangerous:
                    violations.append(f"Опасные предметы: {', '.join(dangerous)}")
        
        if violations:
            return False, "; ".join(violations)
        return True, ""


# Сервис посадки
class BoardingService:
    
    def __init__(self):
        self._boarded_passengers = []
    
    # Проверить документы
    def verify_documents(self, passenger: Passenger):
        return passenger.validate_documents()
    
    # Посадить пассажира
    def board_passenger(self, passenger: Passenger, flight: Flight):
        if not self.verify_documents(passenger):
            return False
        
        if flight.board_passenger(passenger):
            self._boarded_passengers.append(passenger)
            return True
        return False
    
    # Завершить посадку
    def complete_boarding(self, flight: Flight):
        return flight.complete_boarding()
    
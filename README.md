
ИТ Школа






Задание 2




Название программы	«Инженер-тестировщик»
Группа обучения	«ИТ-4»
Срок обучения	«05 августа 2025 - 08 августа 2025»
«Стрижков Олег Васильевич»
Номер/Название Кейса	«2. Разработка и запуск тестов для API»









Москва 2025 г.
Разработка и запуск тестов для API с использованием Requests
Цель работы — разработать набор автоматизированных тестов для REST API сервиса https://jsonplaceholder.typicode.com API.
Машина: 
## Report details
- **Date generated:**                              2025-08-26 21:21:13
## Hardware Information:
- **Hardware Model:**                              HP Laptop 15-rb0xx
- **Memory:**                                           8.0 GiB
- **Processor:**                                 AMD A4-9120 RADEON R3, 4 COMPUTE CORES 2C+2G × 2
- **Graphics:**                                    AMD Radeon™ R3 Graphics
- **Disk Capacity:**                               240.1 GB
## Software Information:
- **Firmware Version:**                            F.51
- **OS Name:**                                     Ubuntu 24.10
- **OS Build:**                                    (null)
- **OS Type:**                                     64-bit
- **GNOME Version:**                               47
- **Windowing System:**                            Wayland
- **Kernel Version:**                              Linux 6.11.0-29-generic

Инструменты:
- Необходимые библиотеки, установка:
pip install requests pytest allure-pytest
requests для HTTP-запросов.
pytest для тестирования.

pytest-html для генерации отчетов


IDLE Python
 
IDE VS Code
Версия: 1.103.2, Electron: 37.2.3, ElectronBuildId: 12035395, Chromium: 138.0.7204.100, Node.js: 22.17.0, V8: 13.8.500258-electron.0,  ОС: Linux x64 6.11.0-29-generic snap.
   Для проекта выбран Python 3.12.7
          
Глобальный Python: 3.12.7


 Python внутри виртального окружения:

 Проект создан, структура проекта (Проводник и IDE VS Code):
    
           Настройка рабочей среды:
- Создаю виртуальное окружение

- Активация

- Подключена сонхронизация VS Code и аккаунт на GitHub
 
pyenv.cfg -
home = /usr/bin
include-system-site-packages = false
version = 3.12.7
executable = /usr/bin/python3.12
command = /usr/bin/python3 -m venv /home/oleg/api_test_env

			
Создание тестов.
Используем в задании сайт -  https://jsonplaceholder.typicode.com 


Эндпоинты: /posts, /posts/{id}
Методы: GET, POST, PUT, DELETE

Тестовый сценарий





Файл tests/test_posts_api.py (Только фрагмент, полностью файл прикреплён отдельно и также файл можно скачать по ссылке, ссылка прикреплена в конце Задания.)
 
Файл conftest.py (файл можно скачать по ссылке, ссылка прикреплена в конце Задания.)



Файл requirements.txt (файл можно скачать по ссылке, ссылка прикреплена в конце Задания.)









	


Этот код представляет собой набор автоматизированных тестов для проверки работы https://jsonplaceholder.typicode.com API  - сервиса. Тесты написаны на Python с использованием библиотеки requests для HTTP-запросов и фреймворка pytest для организации тестирования.
Код содержит 8 тестов, которые проверяют разные аспекты работы API
							
													
Запуск Кода pytest -v  (« -v» , что бы была выведена не зеленая точка, а слово PASSED или FAILED , то есть  «пройден» или  «провал», всё пропало, шеф.)

Все тесты пройдены. 
      
Запуск тестирования с получением отчёта и записью всех результатов тестирования в отдельный файл. 
Файл размещается на ПК в папке с проектом , местоположение которого здесь - 
//home/oleg/api_test_env/report.html ,
Открываем папку со свежим  отчётом (vs code)- 
 








Или открываем файл с отчётом в проводнике ПК (Используем Chrome):

Отчёт о тестировании (на английском языке.)














Отчёт о тестировании (на русском языке.)






Отчет
В рамках выполнения работы была проведена автоматизация тестирования REST API сервиса https://jsonplaceholder.typicode.com API. Основной целью являлась проверка корректностиработы и анализ возможных проблемных мест при взаимодействии с API.
Методология тестирования
Для тестирования использовался следующий стек технологий:
•	Язык программирования: Python 3.12.7
•	Библиотеки: requests (для HTTP-запросов), pytest (для организации тестов)
•	Система отчетности: pytest-html
•	Тестируемый сервис: https://jsonplaceholder.typicode.com API 

Были реализованы 8 ключевых теста, покрывающих основные сценарии работы API:
API корректно возвращает все посты. 
API корректно возвращает конкретный пост
API успешно создает новые записи
API корректно обновляет существующие записи
API сообщает об успешном удалении
API правильно обрабатывает ошибки
Тест был исправлен и теперь проходит
API работает быстро и стабильно
Результаты тестирования
Все запланированные тесты выполнены успешно:
	Статус	     Проверяемые параметры                                            Time
Passed	tests/test_posts_api.py::TestPostsAPI::test_get_all_posts	527 ms	
Passed	tests/test_posts_api.py::TestPostsAPI::test_get_specific_post	335 ms	
Passed	tests/test_posts_api.py::TestPostsAPI::test_create_new_post	453 ms	
Passed	tests/test_posts_api.py::TestPostsAPI::test_update_post	657 ms	
Passed	tests/test_posts_api.py::TestPostsAPI::test_delete_post	474 ms	
Passed	tests/test_posts_api.py::TestPostsAPI::test_get_nonexistent_post	315 ms	
Passed	tests/test_posts_api.py::TestPostsAPI::test_invalid_post_creation	451 ms	
Passed	tests/test_posts_api.py::TestPostsAPI::test_posts_response_time	335 ms

Общий результат: 8/8 тестов успешно пройдены (100% прохождение)

Анализ результатов
API демонстрирует стабильную работу
Все тесты возвращают ожидаемые коды ответов (Статус код 200 OK)
Время ответа сервера не превышает допустимых значений (Время ответа менее 2 секунд)

Итоговые показатели:
100% тестов прошли - идеальный результат;
0 failed - нет ошибок выполнения;
5.26s общее время - отличная производительность;
Полное покрытие CRUD операций (Create, Read, Update, Delete);
Проверка обработки ошибок (404).

Потенциальные проблемы:
Уровень	Описание проблем	Рискованность
 Критично	Отсутствие валидации	Высокая
Критично	Нет аутентификации, опасность взлома.	Высокая
 Высокий	Нет HTTPS не защищено протоколом. 	Высокая

Итог: API работает абсолютно корректно! Все основные функции работают как ожидалось: чтение данных (GET), создание данных (POST), обновление данных (PUT), удаление данных (DELETE), обработка ошибок (404), быстрое время ответа.

Все файлы из Задания 2 можно скачать по ссылке - https://drive.google.com/drive/folders/1iAz7-46ShmgxcK0iGXCOt7FXOfZuaIVQ?usp=sharing


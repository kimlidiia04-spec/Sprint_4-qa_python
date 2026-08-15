# qa_python
Тесты для класса BooksCollector.

Проверила основные методы, которые были в задании:

добавление новых книг;
добавление книги несколько раз;
проверка длины названия книги;
установка жанра;
проверка неправильного жанра;
получение жанра книги;
получение книг по определённому жанру;
получение всех книг и их жанров;
получение книг для детей;
добавление книги в избранное;
удаление книги из избранного;
получение списка избранных книг.

В тесте на длину названия я использовала параметризацию, чтобы проверить граничные значения.

Всего получилось 13 тестов. При запуске все они проходят успешно.
collected 13 items                                                       

tests.py::TestBooksCollector::test_add_new_book_add_two_books PASSED [  7%]
tests.py::TestBooksCollector::test_add_book_two_times PASSED [ 15%]
tests.py::TestBooksCollector::test_add_new_book_length[\u041f\u0440\u0438\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u044f \u0422\u043e\u043c\u0430 \u0421\u043e\u0439\u0435\u0440\u0430-True] PASSED [ 23%]
tests.py::TestBooksCollector::test_add_new_book_length[41414141414141414141414141414141414141414-False] PASSED [ 30%]
tests.py::TestBooksCollector::test_set_book_genre PASSED [ 38%]
tests.py::TestBooksCollector::test_set_book_genre_invalid_genre PASSED [ 46%]
tests.py::TestBooksCollector::test_get_book_genre PASSED [ 53%]
tests.py::TestBooksCollector::test_get_books_with_specific_genre PASSED [ 61%]
tests.py::TestBooksCollector::test_get_books_genre PASSED [ 69%]
tests.py::TestBooksCollector::test_get_books_for_children PASSED [ 76%]
tests.py::TestBooksCollector::test_add_book_in_favorites PASSED [ 84%]
tests.py::TestBooksCollector::test_delete_book_from_favorites PASSED [ 92%]
tests.py::TestBooksCollector::test_get_list_of_favorites_books PASSED [100%]

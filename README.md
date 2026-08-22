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

Всего получилось 16 тестов. При запуске все они проходят успешно.
collected 16 items                                                                                                                                                                                                              

tests.py::TestBooksCollector::test_add_new_book_add_two_books PASSED [  6%]
tests.py::TestBooksCollector::test_add_book_two_times PASSED [ 12%]
tests.py::TestBooksCollector::test_add_new_book_length[\u041f-True] PASSED [ 18%]
tests.py::TestBooksCollector::test_add_new_book_length[\u041f\u0440\u0438\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u044f \u0422\u043e\u043c\u0430 \u0421\u043e\u0439\u0435\u0440\u0430-True] PASSED [ 25%]
tests.py::TestBooksCollector::test_add_new_book_length[4040404040404040404040404040404040404040-True] PASSED [ 31%]
tests.py::TestBooksCollector::test_add_new_book_length[41414141414141414141414141414141414141414-False] PASSED [ 37%]
tests.py::TestBooksCollector::test_add_new_book_length[\u0413\u0430\u0440\u0440\u0438\u041f\u043e\u0442\u0442\u0435\u0440 \u0413\u0430\u0440\u0440\u0438\u041f\u043e\u0442\u0442\u0435\u0440 \u0413\u0430\u0440\u0440\u0438\u041f\u043e\u0442\u0442\u0435\u0440 \u0413\u0430\u0440\u0440\u0438\u041f\u043e\u0442\u0442\u0435\u0440 \u0413\u0430\u0440\u0440\u0438\u041f\u043e\u0442\u0442\u0435\u0440-False] PASSED [ 43%]
tests.py::TestBooksCollector::test_set_book_genre PASSED [ 50%]
tests.py::TestBooksCollector::test_set_book_genre_invalid_genre PASSED [ 56%]
tests.py::TestBooksCollector::test_get_book_genre PASSED [ 62%]
tests.py::TestBooksCollector::test_get_books_with_specific_genre PASSED [ 68%]
tests.py::TestBooksCollector::test_get_books_genre PASSED [ 75%]
tests.py::TestBooksCollector::test_get_books_for_children PASSED [ 81%]
tests.py::TestBooksCollector::test_add_book_in_favorites PASSED [ 87%]
tests.py::TestBooksCollector::test_delete_book_from_favorites PASSED [ 93%]
tests.py::TestBooksCollector::test_get_list_of_favorites_books PASSED [100%]

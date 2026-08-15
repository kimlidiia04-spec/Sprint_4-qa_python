import pytest
from main import BooksCollector

class TestBooksCollector:

    def test_add_new_book_add_two_books(self):
        collector=BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        assert len(collector.get_books_genre()) == 2

    def test_add_book_two_times(self):
        collector=BooksCollector()

        collector.add_new_book('Приключения Тома Сойера')
        collector.add_new_book('Приключения Тома Сойера')

        assert len(collector.get_books_genre()) == 1

    @pytest.mark.parametrize('name, expected', [
        ('П', True),
        ('Приключения Тома Сойера', True), 
        ('4040404040404040404040404040404040404040' , True),
        ('41414141414141414141414141414141414141414', False),
        ('ГарриПоттер ГарриПоттер ГарриПоттер ГарриПоттер ГарриПоттер', False)
    ])

    def test_add_new_book_length(self, name, expected):
        collector=BooksCollector()

        collector.add_new_book(name)

        assert (name in collector.get_books_genre()) == expected

    def test_set_book_genre(self):
        collector=BooksCollector()

        collector.add_new_book('Приключения Тома Сойера')
        collector.set_book_genre('Приключения Тома Сойера', 'Комедии')

        assert collector.get_book_genre('Приключения Тома Сойера')=='Комедии'

    def test_set_book_genre_invalid_genre(self):
        collector=BooksCollector()

        collector.add_new_book('Приключения Тома Сойера')
        collector.set_book_genre('Приключения Тома Сойера', 'Приключения')

        assert collector.get_book_genre('Приключения Тома Сойера')==''

    def test_get_book_genre(self):
        collector=BooksCollector()

        assert collector.get_book_genre('Вино из одуванчиков') is None

    def test_get_books_with_specific_genre(self):
        collector=BooksCollector()

        collector.add_new_book('Приключения Тома Сойера')
        collector.add_new_book('Вождь Краснокожих')
        collector.add_new_book('Трое в лодке, не считая собаки')
        collector.add_new_book('Токийский Зодиак')

        collector.set_book_genre('Приключения Тома Сойера', 'Комедии')
        collector.set_book_genre('Вождь Краснокожих', 'Комедии')
        collector.set_book_genre('Трое в лодке, не считая собаки', 'Комедии')
        collector.set_book_genre('Токийский Зодиак', 'Детективы')

        assert collector.get_books_with_specific_genre('Комедии')==[
            'Приключения Тома Сойера',
            'Вождь Краснокожих',
            'Трое в лодке, не считая собаки'
        ]

        assert collector.get_books_with_specific_genre('Детективы')==[
            'Токийский Зодиак'
        ]

    def test_get_books_genre(self):
        collector=BooksCollector()

        collector.add_new_book('Волшебник Изумрудного города')
        collector.add_new_book('Токийский Зодиак')

        collector.set_book_genre('Волшебник Изумрудного города', 'Фантастика')
        collector.set_book_genre('Токийский Зодиак', 'Детективы')

        assert collector.get_books_genre()=={
            'Волшебник Изумрудного города': 'Фантастика',
            'Токийский Зодиак': 'Детективы'
        }

    def test_get_books_for_children(self):
        collector=BooksCollector()

        collector.add_new_book('Приключения Тома Сойера')
        collector.add_new_book('Волшебник Изумрудного города')
        collector.add_new_book('Токийский Зодиак')

        collector.set_book_genre('Приключения Тома Сойера', 'Комедии')
        collector.set_book_genre('Волшебник Изумрудного города', 'Фантастика')
        collector.set_book_genre('Токийский Зодиак', 'Детективы')

        assert collector.get_books_for_children()==[
            'Приключения Тома Сойера',
            'Волшебник Изумрудного города'
        ]

    def test_add_book_in_favorites(self):
        collector=BooksCollector()

        collector.add_new_book('Ходячий замок')
        collector.add_new_book('Тайная история')
        collector.add_new_book('О чем я говорю, когда говорю о беге')
        
        collector.add_book_in_favorites('Тайная история')
        collector.add_book_in_favorites('О чем я говорю, когда говорю о беге')

        assert collector.get_list_of_favorites_books() == [
        'Тайная история',
        'О чем я говорю, когда говорю о беге'
        ]   

    def test_delete_book_from_favorites(self): 
        collector=BooksCollector()

        collector.add_new_book('Тайная история')
        collector.add_new_book('О чем я говорю, когда говорю о беге')

        collector.add_book_in_favorites('Тайная история')
        collector.add_book_in_favorites('О чем я говорю, когда говорю о беге')

        collector.delete_book_from_favorites('Тайная история')

        assert collector.get_list_of_favorites_books()==[
            'О чем я говорю, когда говорю о беге'
        ]   

    def test_get_list_of_favorites_books(self):
        collector=BooksCollector()

        collector.add_new_book('Ходячий замок')
        collector.add_book_in_favorites('Ходячий замок')

        assert collector.get_list_of_favorites_books()==['Ходячий замок']
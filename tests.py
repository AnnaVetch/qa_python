import pytest
from main import BooksCollector


class TestBooksCollector:

    def test_init_books_genre_is_empty_dict(self):
        collector = BooksCollector()
        assert collector.books_genre == {}


def test_init_favorites_is_empty_list():
    collector = BooksCollector()
    assert collector.favorites == []


def test_init_genre_has_expected_values():
    collector = BooksCollector()
    expected_genres = ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии']
    assert collector.genre == expected_genres


def test_init_genre_age_rating_has_expected_values():
    collector = BooksCollector()
    expected_age_restricted = ['Ужасы', 'Детективы']
    assert collector.genre_age_rating == expected_age_restricted



def test_add_new_book_add_two_books():
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.books_genre) == 2

def test_add_new_book_not_adds_duplicate():
    collector = BooksCollector()
    collector.add_new_book('Гарри Поттер')
    collector.add_new_book('Гарри Поттер')
    assert list(collector.get_books_genre().keys()) == ['Гарри Поттер']


@pytest.mark.parametrize("invalid_name", ['', 'c' * 51])
def test_add_new_book_invalid_name_not_added(invalid_name):
    collector = BooksCollector()
    collector.add_new_book(invalid_name)
    assert invalid_name not in collector.get_books_genre()


def test_set_book_genre_sets_correctly():
    collector = BooksCollector()
    collector.add_new_book('Шерлок')
    collector.set_book_genre('Шерлок', 'Детективы')
    assert collector.get_book_genre('Шерлок') == 'Детективы'


def test_get_book_genre_returns_correct_value():
    collector = BooksCollector()
    collector.add_new_book('Тайна Коко')
    collector.set_book_genre('Тайна Коко', 'Мультфильмы')
    assert collector.get_book_genre('Тайна Коко') == 'Мультфильмы'


def test_get_book_genre_returns_empty_for_no_genre():
    collector = BooksCollector()
    collector.add_new_book('Без жанра')
    assert collector.get_book_genre('Без жанра') == ''



def test_get_books_with_specific_genre_returns_correct_books():
    collector = BooksCollector()
    collector.add_new_book('Мальчишник в Вегасе')
    collector.add_new_book('Рататуй')
    collector.set_book_genre('Мальчишник в Вегасе', 'Комедии')
    collector.set_book_genre('Рататуй', 'Мультфильмы')
    assert collector.get_books_with_specific_genre('Комедии') == ['Мальчишник в Вегасе']


def test_get_books_with_specific_genre_empty_if_no_books():
    collector = BooksCollector()
    assert collector.get_books_with_specific_genre('Комедии') == []


def test_get_books_with_specific_genre_invalid_genre_returns_empty():
    collector = BooksCollector()
    collector.add_new_book('А')
    collector.set_book_genre('А', 'Комедии')
    assert collector.get_books_with_specific_genre('Фэнтези') == []


def test_get_books_genre_returns_full_dict():
    collector = BooksCollector()
    collector.add_new_book('Книга')
    collector.set_book_genre('Книга', 'Фантастика')
    assert collector.get_books_genre() == {'Книга': 'Фантастика'}


def test_get_books_genre_empty_initially():
    collector = BooksCollector()
    assert collector.get_books_genre() == {}



def test_get_books_for_children_excludes_horror_and_detective():
    collector = BooksCollector()
    collector.add_new_book('Звонок')
    collector.set_book_genre('Звонок', 'Ужасы')
    collector.add_new_book('Шерлок')
    collector.set_book_genre('Шерлок', 'Детективы')
    assert collector.get_books_for_children() == []


def test_get_books_for_children_includes_safe_genres():
    collector = BooksCollector()
    collector.add_new_book('Русалочка')
    collector.set_book_genre('Русалочка', 'Мультфильмы')
    assert collector.get_books_for_children() == ['Русалочка']



def test_add_book_in_favorites_adds_book():
    collector = BooksCollector()
    collector.add_new_book('Гладиатор')
    collector.add_book_in_favorites('Гладиатор')
    assert 'Гладиатор' in collector.get_list_of_favorites_books()


def test_add_book_in_favorites_not_adds_duplicates():
    collector = BooksCollector()
    collector.add_new_book('Гладиатор')
    collector.add_book_in_favorites('Гладиатор')
    collector.add_book_in_favorites('Гладиатор')
    assert collector.get_list_of_favorites_books().count('Гладиатор') == 1



def test_delete_book_from_favorites_removes_book():
    collector = BooksCollector()
    collector.add_new_book('Гладиатор')
    collector.add_book_in_favorites('Гладиатор')
    collector.delete_book_from_favorites('Гладиатор')
    assert 'Гладиатор' not in collector.get_list_of_favorites_books()


def test_get_list_of_favorites_books_returns_all():
    collector = BooksCollector()
    collector.add_new_book('А')
    collector.add_new_book('Б')
    collector.add_book_in_favorites('А')
    collector.add_book_in_favorites('Б')
    assert set(collector.get_list_of_favorites_books()) == {'А', 'Б'}


def test_get_list_of_favorites_books_empty_initially():
    collector = BooksCollector()
    assert collector.get_list_of_favorites_books() == []


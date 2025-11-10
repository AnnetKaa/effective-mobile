import allure
from pages.main_page import MainPage


class TestPasswordRecovery:
    @allure.title('Проверка перехода на страницу О Нас')
    def test_go_to_the_about_us_page(self, driver):
        main_page = MainPage(driver)
        main_page.click_about_us_tab()
        actual_url = main_page.find_actual_url()
        assert actual_url == 'https://effective-mobile.ru/#about'

    @allure.title('Проверка перехода на страницу Услуги')
    def test_go_to_the_services_page(self, driver):
        main_page = MainPage(driver)
        main_page.click_services_tab()
        actual_url = main_page.find_actual_url()
        assert actual_url == 'https://effective-mobile.ru/#moreinfo'

    @allure.title('Проверка перехода на страницу Проекты')
    def test_go_to_the_progects_page(self, driver):
        main_page = MainPage(driver)
        main_page.click_projects_tab()
        actual_url = main_page.find_actual_url()
        assert actual_url == 'https://effective-mobile.ru/#cases'

    @allure.title('Проверка перехода на страницу Отзывы')
    def test_go_to_the_reviews_page(self, driver):
        main_page = MainPage(driver)
        main_page.click_reviews_tab()
        actual_url = main_page.find_actual_url()
        assert actual_url == 'https://effective-mobile.ru/#Reviews'

    @allure.title('Проверка перехода на страницу Контакты')
    def test_go_to_the_contacts_page(self, driver):
        main_page = MainPage(driver)
        main_page.click_contacts_tab()
        actual_url = main_page.find_actual_url()
        assert actual_url == 'https://effective-mobile.ru/#contacts'

    @allure.title('Проверка перехода на страницу Выбрать специалиста')
    def test_go_to_the_choose_a_spesialist_page(self, driver):
        main_page = MainPage(driver)
        main_page.click_choose_a_specialists_tab()
        actual_url = main_page.find_actual_url()
        assert actual_url == 'https://effective-mobile.ru/#specialists'


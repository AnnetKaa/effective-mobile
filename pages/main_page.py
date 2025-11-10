import allure

from pages.base_page import BasePage
from locators import locators


class MainPage(BasePage):
    locators = locators.MainFuncLocators()

    @allure.step('Проверка перехода по кнопке О нас')
    def click_about_us_tab(self):
        self.find_element(self.locators.ABOUT_US_TUB).click()
        self.wait_presence_of_element_located(self.locators.ABOUT_US_PAGE)

    @allure.step('Проверка перехода по кнопке Услуги')
    def click_services_tab(self):
        self.find_element(self.locators.SERVICES_TUB).click()
        self.wait_presence_of_element_located(self.locators.SERVICES_PAGE)

    @allure.step('Проверка перехода по кнопке Проекты')
    def click_projects_tab(self):
        self.find_element(self.locators.PROJECTS_TUB).click()
        self.wait_presence_of_element_located(self.locators.PROJECTS_PAGE)

    @allure.step('Проверка перехода по кнопке Отзывы')
    def click_reviews_tab(self):
        self.find_element(self.locators.REVIEWS_TUB).click()
        self.wait_presence_of_element_located(self.locators.REVIEWS_PAGE)

    @allure.step('Проверка перехода по кнопке Контакты')
    def click_contacts_tab(self):
        self.find_element(self.locators.CONTACTS_TUB).click()
        self.wait_presence_of_element_located(self.locators.CONTACTS_PAGE)

    @allure.step('Проверка перехода по кнопке Выбрать специалиста')
    def click_choose_a_specialists_tab(self):
        self.find_element(self.locators.CHOOSE_A_SPECIALIST_TUB).click()
        self.wait_presence_of_element_located(self.locators.CHOOSE_A_SPECIALIST_PAGE)
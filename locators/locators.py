from selenium.webdriver.common.by import By
class MainFuncLocators:
    ABOUT_US_TUB = (By.XPATH, "//div[contains(@class,'tn-atom__button-content')]//span[contains(normalize-space(.), 'О нас')]")
    ABOUT_US_PAGE = (By.XPATH, "//div[normalize-space(.)='О нас']")
    SERVICES_TUB = (By.XPATH, "//div[contains(@class,'tn-atom__button-content')]//span[contains(normalize-space(.), ' Услуги ')]")
    SERVICES_PAGE = (By.XPATH, "//div[normalize-space(.)='услуги']")
    PROJECTS_TUB = (By.XPATH, "//div[contains(@class,'tn-atom__button-content')]//span[contains(normalize-space(.), ' Проекты ')]")
    PROJECTS_PAGE = (By.XPATH, "//div[normalize-space(.)='проекты']")
    REVIEWS_TUB = (By.XPATH, "//div[contains(@class,'tn-atom__button-content')]//span[contains(normalize-space(.), ' Отзывы ')]")
    REVIEWS_PAGE = (By.XPATH, "//div[normalize-space(.)='ОТЗЫВЫ КЛИЕНТОВ']")
    CONTACTS_TUB = (By.XPATH, "//div[contains(@class,'tn-atom__button-content')]//span[contains(normalize-space(.), ' Контакты ')]")
    CONTACTS_PAGE = (By.XPATH, "//div[normalize-space(.)='контакты']")
    CHOOSE_A_SPECIALIST_TUB = (By.XPATH, "//div[contains(@class,'tn-atom__button-content')]//span[contains(normalize-space(.), 'Выбрать специалиста')]")
    CHOOSE_A_SPECIALIST_PAGE = (By.XPATH, "//div[normalize-space(.)='Наш стек']")


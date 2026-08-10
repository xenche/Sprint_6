from selenium.webdriver.common.by import By


class MainPageLocators:
    URL = "https://qa-scooter.education-services.ru/"

    ORDER_BUTTON_TOP = (By.CSS_SELECTOR, ".Header_Nav__AGCXC .Button_Button__ra12g")
    ORDER_BUTTON_BOTTOM = (By.CSS_SELECTOR, ".Home_FinishButton__1_cWm .Button_Middle__1CSJM")

    LOGO_SAMOKAT = (By.CSS_SELECTOR, ".Header_LogoScooter__3lsAR")
    LOGO_YANDEX = (By.CSS_SELECTOR, ".Header_LogoYandex__3TSOI")

    FAQ_ITEMS = (By.CSS_SELECTOR, ".accordion__item")
    FAQ_QUESTION = (By.CSS_SELECTOR, ".accordion__button")
    FAQ_ANSWER = (By.CSS_SELECTOR, ".accordion__panel")
    
    FAQ_QUESTION_1 = (By.CSS_SELECTOR, ".accordion__item:nth-child(1) .accordion__button")
    FAQ_QUESTION_2 = (By.CSS_SELECTOR, ".accordion__item:nth-child(2) .accordion__button")
    FAQ_QUESTION_3 = (By.CSS_SELECTOR, ".accordion__item:nth-child(3) .accordion__button")
    FAQ_QUESTION_4 = (By.CSS_SELECTOR, ".accordion__item:nth-child(4) .accordion__button")
    FAQ_QUESTION_5 = (By.CSS_SELECTOR, ".accordion__item:nth-child(5) .accordion__button")
    FAQ_QUESTION_6 = (By.CSS_SELECTOR, ".accordion__item:nth-child(6) .accordion__button")
    FAQ_QUESTION_7 = (By.CSS_SELECTOR, ".accordion__item:nth-child(7) .accordion__button")
    FAQ_QUESTION_8 = (By.CSS_SELECTOR, ".accordion__item:nth-child(8) .accordion__button")
    
    FAQ_ANSWER_1 = (By.CSS_SELECTOR, ".accordion__item:nth-child(1) .accordion__panel")
    FAQ_ANSWER_2 = (By.CSS_SELECTOR, ".accordion__item:nth-child(2) .accordion__panel")
    FAQ_ANSWER_3 = (By.CSS_SELECTOR, ".accordion__item:nth-child(3) .accordion__panel")
    FAQ_ANSWER_4 = (By.CSS_SELECTOR, ".accordion__item:nth-child(4) .accordion__panel")
    FAQ_ANSWER_5 = (By.CSS_SELECTOR, ".accordion__item:nth-child(5) .accordion__panel")
    FAQ_ANSWER_6 = (By.CSS_SELECTOR, ".accordion__item:nth-child(6) .accordion__panel")
    FAQ_ANSWER_7 = (By.CSS_SELECTOR, ".accordion__item:nth-child(7) .accordion__panel")
    FAQ_ANSWER_8 = (By.CSS_SELECTOR, ".accordion__item:nth-child(8) .accordion__panel")

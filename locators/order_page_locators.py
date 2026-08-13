from selenium.webdriver.common.by import By


class OrderPageLocators:
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, 'input.Input_Input__1iN_Z.Input_Responsible__1jDKN[placeholder="* Имя"]')
    LAST_NAME_INPUT = (By.CSS_SELECTOR, 'input.Input_Input__1iN_Z.Input_Responsible__1jDKN[placeholder="* Фамилия"]')
    ADDRESS_INPUT = (By.CSS_SELECTOR, 'input.Input_Input__1iN_Z.Input_Responsible__1jDKN[placeholder="* Адрес: куда привезти заказ"]')
    METRO_INPUT = (By.CSS_SELECTOR, '.select-search__input[placeholder="* Станция метро"]')
    METRO_DROPDOWN = (By.CLASS_NAME, 'Order_Text__2broi')
    PHONE_INPUT = (By.CSS_SELECTOR, 'input.Input_Input__1iN_Z.Input_Responsible__1jDKN[placeholder="* Телефон: на него позвонит курьер"]')

    DATE_INPUT = (By.CSS_SELECTOR, '.react-datepicker__input-container input.Input_Input__1iN_Z.Input_Responsible__1jDKN[placeholder="* Когда привезти самокат"]')
    RENTAL_PERIOD_DROPDOWN = (By.CSS_SELECTOR, '.Dropdown-option')
    RENTAL_PERIOD_DROPDOWN_ARROW = (By.CLASS_NAME, 'Dropdown-arrow')
    COLOR_BLACK = (By.CSS_SELECTOR, 'input#black.Checkbox_Input__14A2w')
    COLOR_GREY = (By.CSS_SELECTOR, 'input#grey.Checkbox_Input__14A2w')
    
    NEXT_BUTTON = (By.CSS_SELECTOR, '.Order_NextButton__1_rCA .Button_Button__ra12g.Button_Middle__1CSJM')
    ORDER_BUTTON = (By.CSS_SELECTOR, '.Order_Buttons__1xGrp .Button_Button__ra12g.Button_Middle__1CSJM:not(.Button_Inverted__3IF-i)')
    ORDER_CONFIRM_BUTTON = (By.XPATH, "//button[text()='Да']")
    
    SUCCESS_MODAL = (By.CSS_SELECTOR, '.Order_Modal__YZ-d3')
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, '.Order_ModalHeader__3FDaJ')
    VIEW_STATUS_BUTTON = (By.CSS_SELECTOR, '.Order_NextButton__1_rCA .Button_Button__ra12g.Button_Middle__1CSJM')

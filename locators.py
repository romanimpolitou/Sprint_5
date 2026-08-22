from selenium.webdriver.common.by import By

class Locators:
# Регистрация
# Кнопка "Личный кабинет" на главной странице
    account_button = (By.XPATH, '//p[text() = "Личный Кабинет"]')

# Кнопка "Зарегистрироваться" в форме входа
    register_button = (By.XPATH, '//a[text() = "Зарегистрироваться"]')

# Поле "Имя"
    register_name = (By.XPATH, '//label[contains(text(), "Имя")]/following-sibling::input')

# Поле "Email"
    register_email = (By.XPATH, '//label[contains(text(), "Email")]/following-sibling::input')

# Поле "Пароль"
    register_password = (By.XPATH, '//input[@name = "Пароль"]')

# Кнопка "Зарегистрироваться" в форме регистрации
    register_submit_button = (By.XPATH, '//button[text() = "Зарегистрироваться"]')

# Заголовок "Вход" на странице авторизации
    login_header = (By.XPATH, '//h2[contains(text(), "Вход")]')

# Сообщение о некорректном пароле
    incorrect_password_notification = (By.XPATH, '//p[text() = "Некорректный пароль"]')

# Аутентификация
# Email
    login_email = (By.XPATH, '//label[contains(text(), "Email")]/following-sibling::input')

# Пароль
    login_password = (By.XPATH, '//input[@name = "Пароль"]')

# Кнопка "Войти"
    login_button = (By.XPATH, '//button[text()="Войти"]')

# Кнопка "Личный кабинет"
    personal_account_button = (By.XPATH, '//p[text() = "Личный Кабинет"]')

# Лого Stellar Burgers
    logo = (By.XPATH, '//div[@class="AppHeader_header__logo__2D0X2"]')

# Кнопка "Конструктор"
    constructor_button = (By.XPATH, '//p[text() = "Конструктор"]')

# Раздел "Булки"
    buns = (By.XPATH, '//span[text() = "Булки"]')

# Раздел "Соусы"
    sauces = (By.XPATH, '//span[text() = "Соусы"]')

# Раздел "Начинки"
    fillings = (By.XPATH, '//span[text() = "Начинки"]')

# Кнопка "Выход"
    logout_button = (By.XPATH, '//button[text()="Выход"]')

# Кнопка "Войти в аккаунт" на главной странице
    main_login_button = (By.XPATH, './/button[text() = "Войти в аккаунт"]')

# Кнопка "Войти" в форме регистрации
    button_login_in_registration_form = (By.XPATH, '//a[text() = "Войти"]')

# Кнопка "Восстановить пароль"
    forgot_password_button = (By.XPATH, '//a[text() = "Восстановить пароль"]')

# Кнопка "Войти" в форме восстановления пароля
    login_forgot_password_button = (By.XPATH, '//a[text() = "Войти"]')

# Раздел "Личный кабинет"
    profile = (By.XPATH, '//a[@href = "/account/profile"]')

# Кнопка "Оформить заказ"
    make_order_button = (By.XPATH, '//button[text()="Оформить заказ"]')

# Активный раздел с булками/соусами/начинками
    selected_block = (By.XPATH, '//div[@class = "tab_tab__1SPyG tab_tab_type_current__2BEPc pt-4 pr-10 pb-4 pl-10 noselect"]')
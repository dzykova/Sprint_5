from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import CREATE_AD_BUTTON, AUTHORIZATION_WINDOW, LOGIN_AND_REGISTRATION_BUTTON, EMAIL_FIELD, PASSWORD_FIELD, LOGIN_BUTTON, PROFILE_TEXT, AD_NAME, AD_DESCRIPTION, AD_PRICE, NEW_AD_TITLE, CATEGORY_BUTTON, CATEGORY_LIST_ITEM, CITY_BUTTON, CITY_LIST_ITEM, GOOD_CONDITION_RADIO_BUTTON, PUBLISH_BUTTON, AD_CARD

def test_create_add_unauthorized_user(driver):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((CREATE_AD_BUTTON)))
  
    driver.find_element(*CREATE_AD_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((AUTHORIZATION_WINDOW)))

    assert driver.find_element(*AUTHORIZATION_WINDOW).text == 'Чтобы разместить объявление, авторизуйтесь'

def test_create_add_authorized_user(driver, book_name):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((LOGIN_AND_REGISTRATION_BUTTON)))
  
    driver.find_element(*LOGIN_AND_REGISTRATION_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((EMAIL_FIELD)))

    driver.find_element(*EMAIL_FIELD).send_keys("test22@gmail.com")
    driver.find_element(*PASSWORD_FIELD).send_keys("12345")
    driver.find_element(*LOGIN_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((PROFILE_TEXT)))

    driver.find_element(*CREATE_AD_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((NEW_AD_TITLE)))

    #Генерю имя книги во время каждого запуска теста, чтобы объявления в профиле не были абсолютно одинаковыми
    driver.find_element(*AD_NAME).send_keys(book_name)
    driver.find_element(*AD_DESCRIPTION).send_keys("История бедного телеграфиста, ожидавшего взаимности красавицы 51 год")
    driver.find_element(*AD_PRICE).send_keys("200")

    driver.find_element(*CATEGORY_BUTTON).click()
    driver.find_element(*CATEGORY_LIST_ITEM).click()

    driver.find_element(*CITY_BUTTON).click()
    driver.find_element(*CITY_LIST_ITEM).click()

    driver.find_element(*GOOD_CONDITION_RADIO_BUTTON).click()

    driver.find_element(*PUBLISH_BUTTON).click()

    driver.get("https://qa-desk.stand.praktikum-services.ru/profile")

    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((AD_CARD)))

    #Здесь указала путь прям в тесте, чтобы можно было использовать переменную. Иначе непонятно как найти именно то объявление, что было создано в конкретном запуске
    assert driver.find_element(By.XPATH, f".//h2[text()='{book_name}']").text == book_name
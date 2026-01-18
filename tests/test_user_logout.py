from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import LOGIN_AND_REGISTRATION_BUTTON, EMAIL_FIELD, PASSWORD_FIELD, LOGIN_BUTTON, PROFILE_TEXT, LOGOUT_BUTTON

def test_logout(driver):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((LOGIN_AND_REGISTRATION_BUTTON)))
  
    driver.find_element(*LOGIN_AND_REGISTRATION_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((EMAIL_FIELD)))
    
    driver.find_element(*EMAIL_FIELD).send_keys("test99999@gmail.com")
    driver.find_element(*PASSWORD_FIELD).send_keys("12345")
    driver.find_element(*LOGIN_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((LOGOUT_BUTTON)))

    driver.find_element(*LOGOUT_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((LOGIN_AND_REGISTRATION_BUTTON)))

    assert len(driver.find_elements(*PROFILE_TEXT)) == 0
    assert driver.find_element(*LOGIN_AND_REGISTRATION_BUTTON).text == 'Вход и регистрация'
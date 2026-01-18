from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import LOGIN_AND_REGISTRATION_BUTTON, NO_ACCOUNT_BUTTON, EMAIL_FIELD, PASSWORD_FIELD, SUBMIT_PASSWORD_FIELD, CREATE_ACCOUNT_BUTTON, PROFILE_TEXT, EMAIL_ERROR

def test_registration(driver,email):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((LOGIN_AND_REGISTRATION_BUTTON)))
  
    driver.find_element(*LOGIN_AND_REGISTRATION_BUTTON).click()
    driver.find_element(*NO_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((EMAIL_FIELD)))

    driver.find_element(*EMAIL_FIELD).send_keys(email)
    driver.find_element(*PASSWORD_FIELD).send_keys("12345")
    driver.find_element(*SUBMIT_PASSWORD_FIELD).send_keys("12345")
    driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((PROFILE_TEXT)))

    assert driver.current_url == 'https://qa-desk.stand.praktikum-services.ru/'
    assert driver.find_element(*PROFILE_TEXT).text == 'User.'

def test_registration_incorrect_email(driver,incorrect_email):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")
  
    driver.find_element(*LOGIN_AND_REGISTRATION_BUTTON).click()
    driver.find_element(*NO_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((EMAIL_FIELD)))

    driver.find_element(*EMAIL_FIELD).send_keys(incorrect_email)
    driver.find_element(*PASSWORD_FIELD).send_keys("12345")
    driver.find_element(*SUBMIT_PASSWORD_FIELD).send_keys("12345")
    driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((EMAIL_ERROR)))

    assert driver.find_element(*EMAIL_ERROR).text == 'Ошибка'
    assert "inputError" in driver.find_element(*EMAIL_FIELD).find_element(By.XPATH, "parent::div").get_attribute("class")
    assert "inputError" in driver.find_element(*PASSWORD_FIELD).find_element(By.XPATH, "parent::div").get_attribute("class")
    assert "inputError" in driver.find_element(*SUBMIT_PASSWORD_FIELD).find_element(By.XPATH, "parent::div").get_attribute("class")

def test_registration_existing_user(driver):
    driver.get("https://qa-desk.stand.praktikum-services.ru/")
  
    driver.find_element(*LOGIN_AND_REGISTRATION_BUTTON).click()
    driver.find_element(*NO_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((EMAIL_FIELD)))

    driver.find_element(*EMAIL_FIELD).send_keys("test99999@gmail.com")
    driver.find_element(*PASSWORD_FIELD).send_keys("12345")
    driver.find_element(*SUBMIT_PASSWORD_FIELD).send_keys("12345")
    driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((EMAIL_ERROR)))

    assert driver.find_element(*EMAIL_ERROR).text == 'Ошибка'
    assert "inputError" in driver.find_element(*EMAIL_FIELD).find_element(By.XPATH, "parent::div").get_attribute("class")
    assert "inputError" in driver.find_element(*PASSWORD_FIELD).find_element(By.XPATH, "parent::div").get_attribute("class")
    assert "inputError" in driver.find_element(*SUBMIT_PASSWORD_FIELD).find_element(By.XPATH, "parent::div").get_attribute("class")


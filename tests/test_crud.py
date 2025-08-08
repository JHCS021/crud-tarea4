import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

URL_BASE = "http://web:5000"

@pytest.fixture(scope="module")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Remote(
        command_executor="http://selenium:4444/wd/hub",
        options=chrome_options
    )
    yield driver
    driver.quit()

def test_crud(driver):
    driver.get(f"{URL_BASE}/crear")
    
    driver.find_element(By.ID, "nombre").send_keys("Producto Prueba")
    driver.find_element(By.ID, "precio").send_keys("123.45")
    driver.find_element(By.ID, "cantidad").send_keys("10")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(1)
    driver.save_screenshot("screenshots/1_creado.png")
    assert "Producto Prueba" in driver.page_source

    driver.find_element(By.LINK_TEXT, "Editar").click()
    campo_precio = driver.find_element(By.ID, "precio")
    campo_precio.clear()
    campo_precio.send_keys("543.21")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(1)
    driver.save_screenshot("screenshots/2_editado.png")
    assert "543.21" in driver.page_source

    driver.find_element(By.LINK_TEXT, "Eliminar").click()
    time.sleep(1)
    driver.save_screenshot("screenshots/3_eliminado.png")
    assert "Producto Prueba" not in driver.page_source
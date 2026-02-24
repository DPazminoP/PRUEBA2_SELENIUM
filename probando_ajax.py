from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


## M. R. de espera
def esperar(driver, tiempo=10):
    return WebDriverWait(driver, tiempo)

## Navegador
inicio = time.time()

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

## Abriendo la página del módulo AJAX
driver.get("https://webdriveruniversity.com/Ajax-Loader/index.html")

esperar(driver).until(
    EC.invisibility_of_element_located((By.ID, "loader"))
)

## Clic en el botón que aparece
boton = esperar(driver).until(
    EC.element_to_be_clickable((By.ID, "button1"))
)
boton.click()

modal = esperar(driver).until(
    EC.visibility_of_element_located((By.CLASS_NAME, "modal-content"))
)

fin = time.time()

print("El modal se muestra")
print("El tiempo de carga fue de ", round(fin - inicio, 2), "segundos")

input("Cerrar")
driver.quit()
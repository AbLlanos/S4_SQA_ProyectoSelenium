from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

service = Service(executable_path="msedgedriver.exe")
driver = webdriver.Edge(service=service)
wait = WebDriverWait(driver, 10)


# PRUEBA 1 - Carga de pantalla de inicio

t = time.time()
driver.get("http://localhost:8080/")
wait.until(EC.presence_of_element_located((By.XPATH, '//span[contains(text(),"Carnicería MaxFood")]')))
print("Tiempo carga inicio:", time.time() - t)
print("Prueba 1 Pantalla inicio: PASSED")


# PRUEBA 2 - Navegacion a lista de Proveedores

t = time.time()
driver.get("http://localhost:8080/proveedor")
wait.until(EC.presence_of_element_located((By.XPATH, '//h2[contains(text(),"Lista de Proveedores")]')))
print("Tiempo carga proveedores:", time.time() - t)
print("Prueba 2 Lista Proveedores: PASSED")


# PRUEBA 3 - Verificar tabla de Productos

t = time.time()
driver.get("http://localhost:8080/producto")
wait.until(EC.presence_of_element_located((By.XPATH, '//h2[contains(text(),"Lista de Productos")]')))
print("Tiempo carga productos:", time.time() - t)

filas = driver.find_elements(By.XPATH, '//tbody/tr')
print("Prueba 3 Tabla Productos: PASSED - Filas encontradas:", len(filas))


# PRUEBA 4 - Boton Nuevo Proveedor redirige al formulario

driver.get("http://localhost:8080/proveedor")
wait.until(EC.element_to_be_clickable((By.XPATH, '//a[contains(text(),"Nuevo Proveedor")]'))).click()

wait.until(EC.presence_of_element_located((By.XPATH, '//form')))
assert "irFormProveedor" in driver.current_url or "formProveedor" in driver.current_url
print("Prueba 4 Boton Nuevo Proveedor: PASSED")

# PRUEBA 5 - Boton Salir regresa al inicio

driver.get("http://localhost:8080/proveedor")
wait.until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(),"Salir")]'))).click()

wait.until(EC.presence_of_element_located((By.XPATH, '//span[contains(text(),"Carnicería MaxFood")]')))
assert driver.current_url == "http://localhost:8080/"
print("Prueba 5 Boton Salir: PASSED")



# PRUEBA 6 - Registro de cliente y medicion de tiempo

driver.get("http://localhost:8080/irFormCliente")
wait.until(EC.presence_of_element_located((By.XPATH, '//form')))

driver.find_element(By.XPATH, '//input[@name="cedula"]').send_keys("1234567890")
driver.find_element(By.XPATH, '//input[@name="nombre"]').send_keys("Juan")
driver.find_element(By.XPATH, '//input[@name="apellido"]').send_keys("Perez")
driver.find_element(By.XPATH, '//input[@name="direccion"]').send_keys("Av. Principal 123")
driver.find_element(By.XPATH, '//input[@name="fechaNacimiento"]').send_keys("2000-01-15")

t = time.time()
driver.find_element(By.XPATH, '//button[@type="submit"]').click()

wait.until(EC.presence_of_element_located((By.XPATH, '//td[contains(text(),"1234567890")]')))
print("Tiempo de registro de cliente:", time.time() - t)
print("Prueba 6 Registro de cliente: PASSED")


input("Presiona Enter para cerrar...")
driver.quit()
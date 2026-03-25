from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select
import time

service = Service(executable_path="msedgedriver.exe")
driver = webdriver.Edge(service=service)
wait = WebDriverWait(driver, 15)


# PRUEBA 1 - Carga pantalla de inicio
t = time.time()
driver.get("http://localhost:8080/")
wait.until(EC.presence_of_element_located((By.XPATH, '//span[contains(text(),"Carnicería MaxFood")]')))
print("Tiempo carga inicio:", round(time.time() - t, 2), "s")
print("PRUEBA 1 - Pantalla inicio: PASSED\n")


# PRUEBA 2 - Registro de cliente
t = time.time()
driver.get("http://localhost:8080/cliente/irFormCliente")
wait.until(EC.presence_of_element_located((By.XPATH, '//form')))

driver.find_element(By.NAME, "nombre").send_keys("Juan")
driver.find_element(By.NAME, "apellido").send_keys("Perez")
driver.find_element(By.NAME, "cedula").send_keys("1234567890")
driver.find_element(By.NAME, "email").send_keys("1@gmail.com")
driver.find_element(By.NAME, "password").send_keys("111111")
driver.find_element(By.NAME, "direccion").send_keys("Av. Principal 123")
driver.find_element(By.NAME, "fechaNacimiento").send_keys("2000-01-15")

driver.find_element(By.XPATH, '//button[@type="submit"]').click()
wait.until(EC.url_changes("http://localhost:8080/cliente/irFormCliente"))
print("Tiempo registro cliente:", round(time.time() - t, 2), "s")
print("PRUEBA 2 - Registro de cliente: PASSED\n")


# PRUEBA 3 - Login
t = time.time()
driver.get("http://localhost:8080/login")
wait.until(EC.presence_of_element_located((By.NAME, "username")))

driver.find_element(By.NAME, "username").send_keys("1@gmail.com")
driver.find_element(By.NAME, "password").send_keys("111111")
driver.find_element(By.XPATH, '//button[@type="submit"]').click()

wait.until(EC.url_contains("menu"))
print("Tiempo login:", round(time.time() - t, 2), "s")
print("PRUEBA 3 - Login: PASSED\n")


# PRUEBA 4 - Ir a Proveedores desde el menú
t = time.time()
driver.get("http://localhost:8080/menu")
wait.until(EC.element_to_be_clickable((By.XPATH, '//a[contains(@href,"proveedor")]'))).click()

wait.until(EC.presence_of_element_located((By.XPATH, '//h2[text()="Lista de Proveedores"]')))
print("Tiempo carga proveedores:", round(time.time() - t, 2), "s")
print("PRUEBA 4 - Ir a Proveedores: PASSED\n")


# PRUEBA 5 - Crear Proveedor
t = time.time()
driver.get("http://localhost:8080/proveedor/irFormProveedor")
wait.until(EC.presence_of_element_located((By.XPATH, '//form')))

driver.find_element(By.NAME, "codigo").send_keys("1")
driver.find_element(By.NAME, "nombre").send_keys("Distribuidora CarneMax")
driver.find_element(By.NAME, "direccion").send_keys("Calle Comercio 456")

driver.find_element(By.XPATH, '//button[@type="submit"]').click()
wait.until(EC.url_changes("http://localhost:8080/proveedor/irFormProveedor"))
time.sleep(1)
print("Tiempo crear proveedor:", round(time.time() - t, 2), "s")
print("PRUEBA 5 - Crear Proveedor: PASSED\n")


# PRUEBA 6 - Ir a Productos desde el menú
t = time.time()
driver.get("http://localhost:8080/menu")
wait.until(EC.element_to_be_clickable((By.XPATH, '//a[contains(@href,"producto")]'))).click()

wait.until(EC.presence_of_element_located((By.XPATH, '//h2[contains(text(),"Producto")]')))
print("Tiempo carga productos:", round(time.time() - t, 2), "s")
print("PRUEBA 6 - Ir a Productos: PASSED\n")


# PRUEBA 7 - Crear Producto
t = time.time()
driver.get("http://localhost:8080/producto/irFormularioProducto")
wait.until(EC.presence_of_element_located((By.XPATH, '//form')))

driver.find_element(By.NAME, "nombre").send_keys("Lomo Fino")

precio_field = driver.find_element(By.NAME, "precioUnitario")
precio_field.clear()
precio_field.send_keys("120")

wait.until(EC.presence_of_element_located(
    (By.XPATH, '//select[@id="proveedor"]/option[2]')))
select_proveedor = Select(driver.find_element(By.ID, "proveedor"))
select_proveedor.select_by_index(1)

driver.find_element(By.XPATH, '//button[@type="submit"]').click()
wait.until(EC.url_changes("http://localhost:8080/producto/irFormularioProducto"))
time.sleep(1)
print("Tiempo crear producto:", round(time.time() - t, 2), "s")
print("PRUEBA 7 - Crear Producto: PASSED\n")


# PRUEBA 8 - Ir a Facturas desde el menú
t = time.time()
driver.get("http://localhost:8080/menu")
wait.until(EC.element_to_be_clickable((By.XPATH, '//a[contains(@href,"factura")]'))).click()

wait.until(EC.presence_of_element_located((By.XPATH, '//h2[contains(text(),"Factura")]')))
print("Tiempo carga facturas:", round(time.time() - t, 2), "s")
print("PRUEBA 8 - Ir a Facturas: PASSED\n")


# PRUEBA 9 - Crear Factura
t = time.time()
driver.get("http://localhost:8080/factura/irFormularioFactura")
wait.until(EC.presence_of_element_located((By.XPATH, '//form')))

driver.find_element(By.NAME, "cantidad").send_keys("3")

select_producto = Select(driver.find_element(By.ID, "productos"))
select_cliente = Select(driver.find_element(By.ID, "cliente"))

select_producto.select_by_index(1)
select_cliente.select_by_index(1)

driver.find_element(By.XPATH, '//button[@type="submit"]').click()
wait.until(EC.url_changes("http://localhost:8080/factura/irFormularioFactura"))
time.sleep(1)
print("Tiempo crear factura:", round(time.time() - t, 2), "s")
print("PRUEBA 9 - Crear Factura: PASSED\n")


# PRUEBA 10 - Verificar tabla de facturas
t = time.time()
driver.get("http://localhost:8080/factura/factura")
wait.until(EC.presence_of_element_located((By.XPATH, '//h2[contains(text(),"Factura")]')))

filas = driver.find_elements(By.XPATH, '//tbody/tr[not(contains(@class,"text-gray-500"))]')
print("Tiempo carga tabla facturas:", round(time.time() - t, 2), "s")
print("PRUEBA 10 - Tabla Facturas: PASSED - Filas encontradas:", len(filas), "\n")


# PRUEBA 11 - Cerrar sesión
t = time.time()
driver.get("http://localhost:8080/menu")
wait.until(EC.element_to_be_clickable((By.XPATH, '//button[@type="submit"]'))).click()

wait.until(EC.url_contains("login"))
print("Tiempo logout:", round(time.time() - t, 2), "s")
print("PRUEBA 11 - Cerrar sesión: PASSED\n")


print("=" * 45)
print("  TODAS LAS PRUEBAS COMPLETADAS CON ÉXITO")
print("=" * 45)

input("Presiona Enter para cerrar...")
driver.quit()
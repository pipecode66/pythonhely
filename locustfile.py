"""Load testing con Locust."""

import json
import random
from locust import HttpUser, task, between

class ApiUser(HttpUser):
    """Usuario simulado para pruebas de carga."""
    
    wait_time = between(1, 3)
    productos_creados = []
    
    def on_start(self):
        """Setup antes de iniciar pruebas."""
        # Calentar cache con health check
        with self.client.get("/api/health", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
        # Crear algunos productos iniciales para pruebas de PUT/DELETE
        for _ in range(3):
            self.crear_producto()
    
    def crear_producto(self):
        """Helper para crear producto."""
        data = {
            "nombre": f"Producto Test {random.randint(1000, 9999)}",
            "precio": round(random.uniform(10.0, 1000.0), 2),
            "stock": random.randint(1, 100)
        }
        response = self.client.post(
            "/api/productos",
            json=data,
            catch_response=True
        )
        if response.status_code == 201:
            self.productos_creados.append(response.json()["id"])
            return response.json()["id"]
        return None
    
    @task(10)
    def listar_productos(self):
        """Listar productos (tarea más frecuente)."""
        with self.client.get(
            f"/api/productos?page={random.randint(1,3)}&per_page=10",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure("Fallo al listar productos")
    
    @task(5)
    def crear_nuevo_producto(self):
        """Crear producto (frecuencia media)."""
        data = {
            "nombre": f"Producto Test {random.randint(1000, 9999)}",
            "precio": round(random.uniform(10.0, 1000.0), 2),
            "stock": random.randint(1, 100)
        }
        with self.client.post(
            "/api/productos",
            json=data,
            catch_response=True
        ) as response:
            if response.status_code == 201:
                response.success()
                self.productos_creados.append(response.json()["id"])
            else:
                response.failure("Fallo al crear producto")
    
    @task(3)
    def actualizar_stock(self):
        """Actualizar stock (frecuencia baja-media)."""
        if not self.productos_creados:
            return
        
        producto_id = random.choice(self.productos_creados)
        data = {"stock": random.randint(1, 100)}
        
        with self.client.put(
            f"/api/productos/{producto_id}/stock",
            json=data,
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            elif response.status_code == 404:
                # Producto fue eliminado, quitarlo de la lista
                self.productos_creados.remove(producto_id)
                response.success()
            else:
                response.failure("Fallo al actualizar stock")
    
    @task(1)
    def eliminar_producto(self):
        """Eliminar producto (frecuencia más baja)."""
        if not self.productos_creados:
            return
        
        producto_id = random.choice(self.productos_creados)
        
        with self.client.delete(
            f"/api/productos/{producto_id}",
            catch_response=True
        ) as response:
            if response.status_code in [204, 404]:
                response.success()
                if producto_id in self.productos_creados:
                    self.productos_creados.remove(producto_id)
            else:
                response.failure("Fallo al eliminar producto")
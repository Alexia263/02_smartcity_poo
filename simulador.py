from vehiculo import Vehiculo, CocheElectrico, PatineteElectrico
class Flota:
    def __init__(self):
        self.vehiculos = []

    def agregar_vehiculo(self, vehiculo):
        
        for v in self. vehiculos:
            if v.matricula == vehiculo.matricula:
                raise ValueError(f"Ya existe un vehículo con matrícula {vehiculo.matricula}")
        self. vehiculos.append(vehiculo)

    def simular_jornada(self, distancia_km: float) -> dict:
       
        total_ok = 0
        total_fallos = 0
        
        for v in self. vehiculos:
            if v.conducir(distancia_km):
                total_ok += 1
            else:
                total_fallos += 1
                
        return {"exitosos": total_ok, "fallidos": total_fallos}

    def recargar_flota_critica(self, umbral_bateria: float = 20.0, kwh_carga: float = 15.0) -> int:
       
        recargados = 0
        for v in self. vehiculos:
            if v.nivel_bateria <= umbral_bateria:
                v.recargar(kwh_carga)
                recargados += 1
        return recargados


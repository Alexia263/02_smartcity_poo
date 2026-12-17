from vehiculo import Vehiculo, CocheElectrico, PatineteElectrico
class Flota:
    def __init__(self):
        self._vehiculos: list = [
            CocheElectrico("1111-AAA", "Coche-1", 40.0, plazas=4),
            CocheElectrico("2222-BBB", "Coche-2", 50.0, plazas=5),
            PatineteElectrico("PAT-01", "Patin-A", 0.5),
            PatineteElectrico("PAT-02", "Patin-B", 0.6)]

    def agregar_vehiculo(self, vehiculo: Vehiculo) -> None:
        """Añade un vehículo validando que no exista una matrícula duplicada."""
        for v in self._vehiculos:
            if v.matricula == vehiculo.matricula:
                raise ValueError(f"Ya existe un vehículo con matrícula {vehiculo.matricula}")
        self._vehiculos.append(vehiculo)

    def simular_jornada(self, distancia_km: float) -> dict:
        """Recorre la flota y simula la conducción polimórfica."""
        total_ok = 0
        total_fallos = 0
        
        for v in self._vehiculos:
            if v.conducir(distancia_km):
                total_ok += 1
            else:
                total_fallos += 1
                
        return {"exitosos": total_ok, "fallidos": total_fallos}

    def recargar_flota_critica(self, umbral_bateria: float = 20.0, kwh_carga: float = 15.0) -> int:
        """Recarga los vehículos con batería menor o igual al umbral."""
        recargados = 0
        for v in self._vehiculos:
            if v.nivel_bateria <= umbral_bateria:
                v.recargar(kwh_carga)
                recargados += 1
        return recargados


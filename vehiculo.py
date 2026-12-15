class Vehiculo:
    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float):
        self.matricula: str = matricula
        self.modelo: str = modelo
        self.capacidad_kwh: float = capacidad_kwh
        self._nivel_bateria: float = 100.0 # Comienza con la carga completa (%)
        self._kilometros_totales: float = 0.0

    @property
    def nivel_bateria(self) -> float:
        """Getter: Devuelve el porcentaje de batería actual."""
        return self._nivel_bateria
    
    @nivel_bateria.setter
    def nivel_bateria(self, nuevo_nivel: float) -> None:
        """Setter: Valida que el nivel se encuentre siempre en el rango [0.0, 100.0]."""
        if nuevo_nivel < 0.0 or nuevo_nivel > 100.0:
            raise ValueError(f"Nivel de batería inválido: {nuevo_nivel}%. Debe estar entre 0 y 100.")
        self._nivel_bateria = nuevo_nivel

    @property
    def kilometros_totales(self) -> float:
        """Getter: Devuelve el porcentaje de batería actual."""
        return self._kilometros_totales 

    @kilometros_totales.setter 
    def kilometros_totales(self, nuevos_kilometros: float) -> None:
        """Setter: Valida que el nivel se encuentre siempre en el rango [0.0, 100.0]."""
        if nuevos_kilometros < self._kilometros_totales:
            raise ValueError("Los kilómetros no pueden disminuir (fraude de odómetro).")
        self._kilometros_totales = nuevos_kilometros

    def conducir(self, distancia_km: float):
        energia_necesaria = distancia_km * 0.15
        porcentaje_consumido = (energia_necesaria / self.capacidad.kwh) * 100.0
        if self.nivel_bateria >= porcentaje_consumido:
             self.nivel_bateria -= porcentaje_consumido
             self.kilometros_totales += distancia_km
             return True
        else:
             return True
        
    def obtener_estado(self):
        return f"Vehículo: {self.modelo} | Matrícula: {self.matricula} | Batería: {self.nivel_bateria:.1f}% | Total: {self.kilometros_totales} km"

    def recargar(self, energia_kwh: float):
        porcentaje_recargado = (energia_kwh / self.capacidad_kwh) * 100.0
        self.nivel_bateria += porcentaje_recargado
        if self.nivel_bateria > 100.0:
              self.nivel_bateria = 100.0
        return self.nivel_bateria

class CocheElectrico(Vehiculo):
    """Subclase que representa un automóvil eléctrico de pasajeros."""

    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float, plazas: int = 5):
        # 1. Delegamos en la superclase para inicializar los atributos comunes
        super().__init__(matricula, modelo, capacidad_kwh)
        # 2. Inicializamos el atributo exclusivo de esta subclase
        self.plazas: int = plazas

    def obtener_estado(self) -> str:
        """Sobreescribe obtener_estado() añadiendo las plazas del vehículo."""
        estado_base = super().obtener_estado()
        return f"{estado_base} | Plazas: {self.plazas}"

class PatineteElectrico(Vehiculo):
    """Subclase que representa un patinete electrico"""
    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float, velocidad_maxima_kmh: float = 25.0):
         # 1. Delegamos en la superclase para inicializar los atributos comunes
         super().__init__(matricula, modelo, capacidad_kwh)
          # 2. Inicializamos el atributo exclusivo de esta subclase
         if velocidad_maxima_kmh > 25.0:
             raise ValueError("La velocidad máxima legal en ciudad es 25 km/h.")
         self.velocidad_maxima_kmh: float = velocidad_maxima_kmh
             
    def conducir(self, distancia_km: float) -> bool:

        consumo = distancia_km * 0.02
        porcentaje_consumido = (consumo / self.capacidad_kwh) * 100.0
        if self.nivel_bateria >= porcentaje_consumido:
             self.nivel_bateria -= porcentaje_consumido
             self.kilometros_totales += distancia_km
             return True
        else:
             return False

class flota:
    def __init__(self): 
        self._vehiculos: list = []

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



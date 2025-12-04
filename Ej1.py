# ============================================================
#   SISTEMAS INTERNOS (COMPOSICIÓN)
# ============================================================

class SistemaArmas:
    def __init__(self, numCanones: int, numMisiles: int, numTorpedos: int):
        self.numCanones = numCanones
        self.numMisiles = numMisiles
        self.numTorpedos = numTorpedos
        self.objetivoActual = None

    def seleccionarObjetivo(self, idObjetivo: int):
        self.objetivoActual = idObjetivo
        print(f"Objetivo seleccionado: {idObjetivo}")

    def dispararArma(self, tipo: str):
        tipo = tipo.lower()

        if tipo == "cañón":
            if self.numCanones > 0:
                print("Disparo con cañón efectuado.")
            else:
                print("No hay cañones disponibles.")

        elif tipo == "misil":
            if self.numMisiles > 0:
                self.numMisiles -= 1
                print(f"Misil lanzado. Misiles restantes: {self.numMisiles}")
            else:
                print("No hay misiles disponibles.")

        elif tipo == "torpedo":
            if self.numTorpedos > 0:
                self.numTorpedos -= 1
                print(f"Torpedo lanzado. Torpedos restantes: {self.numTorpedos}")
            else:
                print("No hay torpedos disponibles.")

        else:
            print("Tipo de arma no reconocido.")


class SistemaSensores:
    def __init__(self, tieneRadar: bool, tieneSonar: bool, rangoDeteccionKm: float):
        self.tieneRadar = tieneRadar
        self.tieneSonar = tieneSonar
        self.rangoDeteccionKm = rangoDeteccionKm

    def escanearSuperficie(self):
        if self.tieneRadar:
            print(f"Escaneando superficie... Rango: {self.rangoDeteccionKm} km")
        else:
            print("No se puede escanear superficie: sin radar.")

    def escanearSubmarino(self):
        if self.tieneSonar:
            print(f"Escaneando submarinos... Rango: {self.rangoDeteccionKm} km")
        else:
            print("No se puede escanear submarinos: sin sonar.")


# ============================================================
#   PLATAFORMA NAVAL (CON COMPOSICIÓN)
# ============================================================

class PlataformaNaval:
    def __init__(self, nombre, pais, eslora, desplazamiento, velocidadMaxima,
                 sistemaArmas: SistemaArmas, sistemaSensores: SistemaSensores):

        self.nombre = nombre
        self.pais = pais
        self.eslora = eslora
        self.desplazamiento = desplazamiento
        self.velocidadMaxima = velocidadMaxima

        self.velocidadActual = 0
        self.rumboActual = 0
        self.vida = 100

        # COMPOSICIÓN
        self.sistemaArmas = sistemaArmas
        self.sistemaSensores = sistemaSensores

    # ------------------------------
    #   MÉTODOS GENERALES
    # ------------------------------
    def navegar(self, rumbo: float, velocidad: float):
        if not self.estaOperativa():
            print(f"{self.nombre} no puede navegar ya que no está operativo.")
            return

        if velocidad > self.velocidadMaxima:
            velocidad = self.velocidadMaxima

        self.rumboActual = rumbo
        self.velocidadActual = velocidad
        print(f"{self.nombre} navegando a {velocidad} nudos rumbo {rumbo}°.")

    def detenerse(self):
        self.velocidadActual = 0
        print(f"{self.nombre} se ha detenido.")

    def recibirDanio(self, puntos: int):
        self.vida -= puntos
        if self.vida < 0:
            self.vida = 0
        print(f"{self.nombre} recibió {puntos} puntos de daño. Vida restante: {self.vida}%")

    def estaOperativa(self):
        return self.vida > 0


# ============================================================
#   FRAGATA
# ============================================================

class Fragata(PlataformaNaval):
    def __init__(self, nombre, pais, eslora, desplazamiento, velocidadMaxima,
                 misilesAntiareos, helicopterosEmb, rolPrincipal,
                 sistemaArmas, sistemaSensores):
        
        super().__init__(nombre, pais, eslora, desplazamiento, velocidadMaxima,
                         sistemaArmas, sistemaSensores)

        self.misilesAntiareos = misilesAntiareos
        self.helicopterosEmb = helicopterosEmb
        self.rolPrincipal = rolPrincipal

    def dispararMisilAA(self):
        if self.misilesAntiareos > 0:
            self.misilesAntiareos -= 1
            print(f"{self.nombre} disparó un misil AA. Restantes: {self.misilesAntiareos}")
        else:
            print(f"{self.nombre} no tiene misiles antiaéreos.")

    def despegarHelicoptero(self):
        if self.helicopterosEmb > 0:
            print(f"Helicóptero despegó desde {self.nombre}.")
        else:
            print(f"{self.nombre} no tiene helicópteros embarcados.")


# ============================================================
#   SUBMARINO
# ============================================================

class Submarino(PlataformaNaval):
    def __init__(self, nombre, pais, eslora, desplazamiento, velocidadMaxima,
                 profundidadMaxima, tipoPropulsion, tubosLanzatorpedos,
                 sistemaArmas, sistemaSensores):
        
        super().__init__(nombre, pais, eslora, desplazamiento, velocidadMaxima,
                         sistemaArmas, sistemaSensores)

        self.profundidadMaxima = profundidadMaxima
        self.tipoPropulsion = tipoPropulsion
        self.tubosLanzatorpedos = tubosLanzatorpedos

    def sumergirse(self, profundidad: int):
        if profundidad > self.profundidadMaxima:
            print(f"{self.nombre} no puede superar los {self.profundidadMaxima} m.")
            return
        print(f"{self.nombre} se sumerge a {profundidad} m.")

    def emerger(self):
        print(f"{self.nombre} está emergiendo.")

    def lanzarTorpedo(self):
        if self.tubosLanzatorpedos > 0:
            self.tubosLanzatorpedos -= 1
            print(f"{self.nombre} lanzó un torpedo. Restantes: {self.tubosLanzatorpedos}")
        else:
            print("Sin torpedos disponibles.")

# ============================================================
#   CORBETA
# ============================================================

class Corbeta(PlataformaNaval):
    def __init__(self, nombre, pais, eslora, desplazamiento, velocidadMaxima,
                 misilesSuperficie, autonomia, rolPrincipal,
                 sistemaArmas, sistemaSensores):
        
        super().__init__(nombre, pais, eslora, desplazamiento, velocidadMaxima,
                         sistemaArmas, sistemaSensores)

        self.misilesSuperficie = misilesSuperficie   # Cantidad de misiles superficie-superficie
        self.autonomia = autonomia                   # Autonomía en días
        self.rolPrincipal = rolPrincipal             # Patrulla, escolta, ASuW, etc.

    def dispararMisilSuperficie(self):
        if self.misilesSuperficie > 0:
            self.misilesSuperficie -= 1
            print(f"{self.nombre} lanzó un misil superficie-superficie. Restantes: {self.misilesSuperficie}")
        else:
            print(f"{self.nombre} no tiene misiles superficie-superficie.")

    def patrullar(self):
        print(f"{self.nombre} está patrullando su zona asignada durante {self.autonomia} días.")


# ============================================================
#   FLOTA (AGREGACIÓN)
# ============================================================

class Flota:
    def __init__(self, nombre: str, zonaOperacion: str):
        self.nombre = nombre
        self.zonaOperacion = zonaOperacion
        self.plataformas = []   # Agregación: las plataformas NO dependen de la flota

    def agregarPlataforma(self, p: PlataformaNaval):
        if p not in self.plataformas:
            self.plataformas.append(p)
            print(f"{p.nombre} ha sido agregada a la flota {self.nombre}.")
        else:
            print(f"{p.nombre} ya está en la flota.")

    def retirarPlataforma(self, p: PlataformaNaval):
        if p in self.plataformas:
            self.plataformas.remove(p)
            print(f"{p.nombre} ha sido retirada de la flota {self.nombre}.")
        else:
            print(f"{p.nombre} no está en la flota.")

    def ordenarAtaque(self):
        print(f"La flota {self.nombre} ordena ataque general en la zona {self.zonaOperacion}.")
        for p in self.plataformas:
            if p.estaOperativa():
                print(f"{p.nombre} entra en combate.")
            else:
                print(f"{p.nombre} no puede atacar: no está operativa.")


# ============================================================
#   CAPITÁN (ASOCIACIÓN)
# ============================================================

class Capitan:
    def __init__(self, nombre: str, rango: str, aniosExperiencia: int):
        self.nombre = nombre
        self.rango = rango
        self.aniosExperiencia = aniosExperiencia
        self.plataforma = None   # Asociación: comanda 1 plataforma a la vez

    def darOrden(self, orden: str):
        print(f"El capitán {self.nombre} ordena: '{orden}'")

    def asumirMando(self, plataforma: PlataformaNaval):
        self.plataforma = plataforma
        print(f"El capitán {self.nombre} asume el mando de {plataforma.nombre}.")

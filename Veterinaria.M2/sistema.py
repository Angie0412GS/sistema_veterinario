from abc import ABC, abstractmethod

class Persona(ABC):
    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento

    @abstractmethod
    def mostrar_rol(self):
        pass

class Veterinario(Persona):
    def __init__(self, nombre, documento, especialidad):
        super().__init__(nombre, documento)
        self.especialidad = especialidad

    def mostrar_rol(self):
        print("Soy veterinario")

    def atender_mascota(self):
        print("Atendiendo mascota")


class Recepcionista(Persona):
    def mostrar_rol(self):
        print("Soy recepcionista")

    def registrar_cliente(self):
        print("Registrando cliente")


class Cliente(Persona):
    def __init__(self, nombre, documento, telefono):
        super().__init__(nombre, documento)
        self.telefono = telefono
        self.mascotas = []

    def mostrar_rol(self):
        print("Soy cliente")

    def agregar_mascota(self, mascota):
        self.mascotas.append(mascota)

    def mostrar_mascotas(self):
        for m in self.mascotas:
            print(m.nombre)

class Mascota:
    def __init__(self, nombre, especie, edad, peso):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.peso = peso

    def mostrar_info(self):
        print(self.nombre, self.especie, self.edad, self.peso)

class Tratamiento:
    def __init__(self, nombre, costo, duracion_dias):
        self.nombre = nombre
        self.costo = costo
        self.duracion_dias = duracion_dias

    def mostrar_tratamiento(self):
        print(self.nombre, self.costo, self.duracion_dias)


class Consulta:
    def __init__(self, mascota, veterinario, motivo, diagnostico):
        self.mascota = mascota
        self.veterinario = veterinario
        self.motivo = motivo
        self.diagnostico = diagnostico
        self.tratamientos = []

    def crear_tratamiento(self, nombre, costo, duracion_dias):
        t = Tratamiento(nombre, costo, duracion_dias)
        self.tratamientos.append(t)

    def mostrar_resumen(self):
        print(self.motivo, self.diagnostico)
        for t in self.tratamientos:
            t.mostrar_tratamiento()

    def calcular_costo_consulta(self):
        total = 0
        for t in self.tratamientos:
            total += t.costo
        return total



class MetodoPago(ABC):
    @abstractmethod
    def procesar_pago(self, monto):
        pass


class PagoEfectivo(MetodoPago):
    def procesar_pago(self, monto):
        print("Pago en efectivo:", monto)


class PagoTarjeta(MetodoPago):
    def procesar_pago(self, monto):
        print("Pago con tarjeta:", monto)


class PagoTransferencia(MetodoPago):
    def procesar_pago(self, monto):
        print("Pago por transferencia:", monto)


class Factura:
    def __init__(self, consulta):
        self.consulta = consulta
        self.subtotal = 0
        self.impuesto = 0
        self.total = 0

    def calcular_total(self):
        self.subtotal = self.consulta.calcular_costo_consulta()
        self.impuesto = self.subtotal * 0.19
        self.total = self.subtotal + self.impuesto

    def pagar(self, metodo_pago):
        metodo_pago.procesar_pago(self.total)


# Crear cliente
cliente = Cliente("Nohemi", "123", "300")

# Crear mascotas
perro = Mascota("Lucas", "Perro", 3, 10)
gato = Mascota("Manchas", "Gato", 2, 5)

cliente.agregar_mascota(perro)
cliente.agregar_mascota(gato)

# Crear veterinario
vet = Veterinario("Jehiler", "456", "General")

# Crear consulta
consulta = Consulta(perro, vet, "Dolor", "Infeccion")

# Crear tratamientos
consulta.crear_tratamiento("Medicamento", 50000, 5)
consulta.crear_tratamiento("Vacuna", 30000, 1)

# Factura
factura = Factura(consulta)
factura.calcular_total()

# Pago
pago1 = PagoEfectivo()
factura.pagar(pago1)

# Cambiar método de pago
pago2 = PagoTarjeta()
factura.pagar(pago2)
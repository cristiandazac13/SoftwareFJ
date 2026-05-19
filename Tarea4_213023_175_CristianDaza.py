# =========================================
# SISTEMA SOFTWARE FJ
# MENÚ INTERACTIVO
# =========================================

from abc import ABC, abstractmethod
from datetime import datetime


# =========================================
# EXCEPCIONES PERSONALIZADAS
# =========================================

class ClienteError(Exception):
    pass


class ServicioError(Exception):
    pass


class ReservaError(Exception):
    pass


# =========================================
# LOGGER
# =========================================

def registrar_log(mensaje):

    with open("logs.txt", "a", encoding="utf-8") as archivo:

        archivo.write(f"{datetime.now()} - {mensaje}\n")


# =========================================
# CLASE ABSTRACTA ENTIDAD
# =========================================

class Entidad(ABC):

    @abstractmethod
    def mostrar_info(self):
        pass


# =========================================
# CLASE CLIENTE
# =========================================

class Cliente(Entidad):

    def __init__(self, nombre, correo, telefono):

        if not nombre.strip():
            raise ClienteError("El nombre no puede estar vacío")

        if "@" not in correo:
            raise ClienteError("Correo inválido")

        if not telefono.isdigit():
            raise ClienteError("El teléfono debe contener solo números")

        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono

    def get_nombre(self):
        return self.__nombre

    def get_correo(self):
        return self.__correo

    def get_telefono(self):
        return self.__telefono

    def mostrar_info(self):

        return (
            f"Cliente: {self.__nombre} | "
            f"Correo: {self.__correo} | "
            f"Teléfono: {self.__telefono}"
        )


# =========================================
# CLASE ABSTRACTA SERVICIO
# =========================================

class Servicio(ABC):

    def __init__(self, nombre):

        self.nombre = nombre

    @abstractmethod
    def calcular_costo(self):
        pass

    @abstractmethod
    def descripcion(self):
        pass


# =========================================
# RESERVA DE SALA
# =========================================

class ReservaSala(Servicio):

    def __init__(self, nombre, horas, precio_hora):

        super().__init__(nombre)

        if horas <= 0:
            raise ServicioError("Las horas deben ser mayores que cero")

        if precio_hora <= 0:
            raise ServicioError("Precio inválido")

        self.horas = horas
        self.precio_hora = precio_hora

    def calcular_costo(self, impuesto=0):

        total = self.horas * self.precio_hora

        return total + (total * impuesto)

    def descripcion(self):

        return (
            f"Reserva Sala: {self.nombre} "
            f"| Horas: {self.horas}"
        )


# =========================================
# ALQUILER EQUIPO
# =========================================

class AlquilerEquipo(Servicio):

    def __init__(self, nombre, dias, precio_dia):

        super().__init__(nombre)

        if dias <= 0:
            raise ServicioError("Los días deben ser mayores que cero")

        if precio_dia <= 0:
            raise ServicioError("Precio inválido")

        self.dias = dias
        self.precio_dia = precio_dia

    def calcular_costo(self, descuento=0):

        total = self.dias * self.precio_dia

        return total - descuento

    def descripcion(self):

        return (
            f"Alquiler Equipo: {self.nombre} "
            f"| Días: {self.dias}"
        )


# =========================================
# ASESORÍA
# =========================================

class Asesoria(Servicio):

    def __init__(self, nombre, horas, tarifa):

        super().__init__(nombre)

        if horas <= 0:
            raise ServicioError("Horas inválidas")

        if tarifa <= 0:
            raise ServicioError("Tarifa inválida")

        self.horas = horas
        self.tarifa = tarifa

    def calcular_costo(self, bono=0):

        return (self.horas * self.tarifa) + bono

    def descripcion(self):

        return (
            f"Asesoría: {self.nombre} "
            f"| Horas: {self.horas}"
        )


# =========================================
# CLASE RESERVA
# =========================================

class Reserva:

    def __init__(self, cliente, servicio):

        self.cliente = cliente
        self.servicio = servicio
        self.estado = "Pendiente"

    def confirmar(self):

        if self.estado == "Confirmada":
            raise ReservaError("La reserva ya fue confirmada")

        self.estado = "Confirmada"

    def cancelar(self):

        if self.estado == "Cancelada":
            raise ReservaError("La reserva ya fue cancelada")

        self.estado = "Cancelada"

    def procesar(self):

        if self.estado != "Confirmada":

            raise ReservaError(
                "La reserva debe confirmarse primero"
            )

        return self.servicio.calcular_costo()

    def mostrar(self):

        return (
            f"Cliente: {self.cliente.get_nombre()} | "
            f"{self.servicio.descripcion()} | "
            f"Estado: {self.estado}"
        )


# =========================================
# LISTAS DEL SISTEMA
# =========================================

clientes = []
servicios = []
reservas = []


# =========================================
# REGISTRAR CLIENTE
# =========================================

def registrar_cliente():

    try:

        nombre = input("Ingrese nombre: ")
        correo = input("Ingrese correo: ")
        telefono = input("Ingrese teléfono: ")

        cliente = Cliente(
            nombre,
            correo,
            telefono
        )

        clientes.append(cliente)

        print("\nCliente registrado correctamente")

        registrar_log(
            f"Cliente registrado: {nombre}"
        )

    except Exception as e:

        print("ERROR:", e)

        registrar_log(f"ERROR cliente -> {e}")


# =========================================
# CREAR SERVICIO
# =========================================

def crear_servicio():

    try:

        print("\n1. Reserva Sala")
        print("2. Alquiler Equipo")
        print("3. Asesoría")

        opcion = input("Seleccione servicio: ")

        nombre = input("Nombre del servicio: ")

        if opcion == "1":

            horas = int(input("Horas: "))
            precio = float(input("Precio por hora: "))

            servicio = ReservaSala(
                nombre,
                horas,
                precio
            )

        elif opcion == "2":

            dias = int(input("Días: "))
            precio = float(input("Precio por día: "))

            servicio = AlquilerEquipo(
                nombre,
                dias,
                precio
            )

        elif opcion == "3":

            horas = int(input("Horas: "))
            tarifa = float(input("Tarifa: "))

            servicio = Asesoria(
                nombre,
                horas,
                tarifa
            )

        else:

            raise ServicioError("Opción inválida")

        servicios.append(servicio)

        print("\nServicio creado correctamente")

        registrar_log(
            f"Servicio creado: {nombre}"
        )

    except Exception as e:

        print("ERROR:", e)

        registrar_log(f"ERROR servicio -> {e}")


# =========================================
# MOSTRAR CLIENTES
# =========================================

def mostrar_clientes():

    if not clientes:

        print("\nNo hay clientes registrados")
        return

    print("\n===== CLIENTES =====")

    for i, cliente in enumerate(clientes):

        print(f"{i + 1}. {cliente.mostrar_info()}")


# =========================================
# MOSTRAR SERVICIOS
# =========================================

def mostrar_servicios():

    if not servicios:

        print("\nNo hay servicios registrados")
        return

    print("\n===== SERVICIOS =====")

    for i, servicio in enumerate(servicios):

        print(f"{i + 1}. {servicio.descripcion()}")


# =========================================
# CREAR RESERVA
# =========================================

def crear_reserva():

    try:

        if not clientes:

            raise ReservaError(
                "Debe registrar clientes primero"
            )

        if not servicios:

            raise ReservaError(
                "Debe crear servicios primero"
            )

        mostrar_clientes()

        indice_cliente = int(
            input("\nSeleccione cliente: ")
        ) - 1

        mostrar_servicios()

        indice_servicio = int(
            input("\nSeleccione servicio: ")
        ) - 1

        cliente = clientes[indice_cliente]
        servicio = servicios[indice_servicio]

        reserva = Reserva(
            cliente,
            servicio
        )

        reserva.confirmar()

        reservas.append(reserva)

        print("\nReserva creada correctamente")

        print(
            "Costo:",
            reserva.procesar()
        )

        registrar_log(
            f"Reserva creada para {cliente.get_nombre()}"
        )

    except Exception as e:

        print("ERROR:", e)

        registrar_log(f"ERROR reserva -> {e}")


# =========================================
# MOSTRAR RESERVAS
# =========================================

def mostrar_reservas():

    if not reservas:

        print("\nNo hay reservas registradas")
        return

    print("\n===== RESERVAS =====")

    for i, reserva in enumerate(reservas):

        print(f"{i + 1}. {reserva.mostrar()}")


# =========================================
# CANCELAR RESERVA
# =========================================

def cancelar_reserva():

    try:

        if not reservas:

            raise ReservaError(
                "No existen reservas"
            )

        mostrar_reservas()

        indice = int(
            input("\nSeleccione reserva a cancelar: ")
        ) - 1

        reservas[indice].cancelar()

        print("\nReserva cancelada")

        registrar_log(
            "Reserva cancelada"
        )

    except Exception as e:

        print("ERROR:", e)

        registrar_log(f"ERROR cancelación -> {e}")


# =========================================
# MENÚ PRINCIPAL
# =========================================

def menu():

    while True:

        print("\n================================")
        print(" SISTEMA SOFTWARE FJ ")
        print("================================")

        print("1. Registrar cliente")
        print("2. Crear servicio")
        print("3. Mostrar clientes")
        print("4. Mostrar servicios")
        print("5. Crear reserva")
        print("6. Mostrar reservas")
        print("7. Cancelar reserva")
        print("8. Salir")

        opcion = input("\nSeleccione una opción: ")

        try:

            if opcion == "1":

                registrar_cliente()

            elif opcion == "2":

                crear_servicio()

            elif opcion == "3":

                mostrar_clientes()

            elif opcion == "4":

                mostrar_servicios()

            elif opcion == "5":

                crear_reserva()

            elif opcion == "6":

                mostrar_reservas()

            elif opcion == "7":

                cancelar_reserva()

            elif opcion == "8":

                print("\nSaliendo del sistema...")
                registrar_log("Sistema finalizado")
                break

            else:

                print("\nOpción inválida")

        except Exception as e:

            print("ERROR GENERAL:", e)

            registrar_log(
                f"ERROR GENERAL -> {e}"
            )


# =========================================
# EJECUTAR SISTEMA
# =========================================

menu()
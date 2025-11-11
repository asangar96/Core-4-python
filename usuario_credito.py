from creditos import TarjetaCredito

class Usuario:
    def __init__(self, nombre, apellido, email):
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.tarjeta = TarjetaCredito(0, 20000, 1.015)

    def hacer_compra(self, monto):  
        self.tarjeta.compra(monto)
        
        return self
    def pagar_tarjeta(self, monto):

        self.tarjeta.pago(monto)
        return self

    def mostrar_saldo_usuario(self):
        self.tarjeta.mostrar_info_tarjeta()
        return self


alan_brito = Usuario("alan","brito","abrito@gmail.com")

alan_brito.hacer_compra(1000)
alan_brito.mostrar_saldo_usuario()


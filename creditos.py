class TarjetaCredito:
    #Incluye en este método valores por default
    def __init__(self, saldo_pagar, limite_credito, intereses):
        #TU CODIGO (Aquí va los atributos de instancia y sus asignaciones de valor)
        self.saldo_pagar=saldo_pagar
        self.limite_credito=limite_credito
        self.intereses = intereses

    def compra(self, monto):
        #TU CODIGO
        if self.saldo_pagar + monto<= self.limite_credito:
            self.saldo_pagar+=monto
            print("Has realizado una compra por: $"+str(monto))
        else:
            print("Tarjeta Rechazada, has alcanzado tu límite de crédito.") 
        return self
    def pago(self, monto):
        #TU CODIGO
        self.saldo_pagar-=monto
        print("Has pagado: $"+ str(monto))
        return self

    def mostrar_info_tarjeta(self):
        #TU CODIGO 
        if self.saldo_pagar>self.limite_credito:
            print("Tu saldo actual es :$0")
        else:
            print("Tu saldo actual es: $"+str(self.limite_credito-(self.saldo_pagar*self.intereses)))
        return self

    def cobrar_interes(self):
        #TU CODIGO
        tota_facturado=(self.saldo_pagar*self.intereses)
        print("Tu total facturado este mes es: $"+str(tota_facturado))
        return self
class Cliente:
    def __init__(self, rut, nombre, correo, telefono):
        self.rut = rut
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono
    
    def getRut(self):
        return self.rut
    
    def getNombre(self):
        return self.nombre
    
    def getCorreo(self):
        return self.correo
    
    def getTelefono(self):
        return self.telefono
    
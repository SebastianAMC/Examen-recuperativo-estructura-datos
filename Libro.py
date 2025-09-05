class Libro:
    def __init__(self, codigo, titulo, autor, precio, stock):
        self.codigo = codigo
        self.autor = autor
        self.titulo = titulo
        self.precio = precio
        self.stock = stock

    def getCodigo(self):
        return self.codigo
    
    def getAutor(self):
        return self.autor
    
    def getTitulo(self):
        return self.titulo
    
    def getPrecio(self):
        return self.precio
    
    def getStock(self):
        return self.stock
    
    def setPrecio(self, precio):
        self.precio = precio
    
    def setStock(self, stock):
        self.stock = stock
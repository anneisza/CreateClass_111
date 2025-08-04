class PersegiPanjang:
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar
    
    def keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def luas(self):
        return self.panjang * self.lebar
    
    def __str__(self):
        return f"Persegi panjang, panjang {self.panjang} cm, dan lebar {self.lebar} cm"
    

try:
    panjang_input = int(input("Masukkan panjang (cm): "))
    lebar_input = int(input("Masukkan lebar (cm): "))

    pp = PersegiPanjang(panjang_input, lebar_input)
    print("Keliling:", pp.keliling(), "cm")
    print("Luas:", pp.luas(), "cm")

except ValueError:
    print("Input harus berupa angka.")

#Buatlah kelas dengan persegi panjang yang mempunyai properti panjang dan lebar!
#Buatlah konstruktor nya!
#Buatlah fungsi untuk menghitung keliling nya!
#Buatlah fungsi untuk menghitung luas nya!
#Buatlah fungsi __str__ nya sehingga bisa menampilkan string objectnya! contoh: persegi panjang, panjang 3 cm, dan lebar 2 cm    
    
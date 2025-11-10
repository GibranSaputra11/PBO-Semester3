class BankAccount:
    def init(self, saldo_awal=0):
        # Atribut private (disembunyikan)
        self.__balance = saldo_awal
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposit: {amount}, Saldo sekarang: {self.__balance}")
        else:
            print("Jumlah deposit harus lebih dari 0")
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Penarikan: {amount}, Saldo sekarang: {self.__balance}")
        else:
            print("Saldo tidak cukup atau jumlah tidak valid")
    
    def get_balance(self):
        return self.__balance


# Contoh penggunaan
akun = BankAccount(1000)
akun.deposit(500)      # Saldo sekarang: 1500
akun.withdraw(200)     # Saldo sekarang: 1300
print(akun.get_balance())  # Akses saldo lewat method

# akses langsung akun.__balance --> ERROR (tersembunyi)
class BankAccount:
    def __init__(self, account_no, owner, balance):
        self.account_no = account_no
        self.owner = owner
        self.__balance = balance        # ขีดล่างสองตัว = private

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True                 # ฝากสำเร็จ
        return False

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            return True                 # ถอนสำเร็จ
        return False
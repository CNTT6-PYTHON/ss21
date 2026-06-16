import logging

logging.basicConfig(
    filename="momo_transactions.log",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def menu():
    print("""
========== VÍ MOMO GIẢ LẬP ==========

1. Nạp tiền vào ví

2. Chuyển tiền

3.  Xem số dư hiện tại

4. Thoát chương trình 

===============================================\n""")
    
def deposit(balance):
    try:
        amount = int(input("Nhập vào số tiền cần nạp: ")) 
        if amount <= 0:
            print("Số tiền không được phép âm!")
            raise ValueError(f"InvalidAmountError: Attempted to process {amount} VND.")
        balance += amount
        logging.info(f"Deposit successful: + {amount} VND. Current Balance: {balance}")
        print(f"Nạp tiền thành công, số dư mới là {balance}")

        
    except Exception as e:
        error_mess = str(e)
        if "invalid literal for int()" in error_mess:
            print("Nhập số tiền không hợp lệ!")
        else:
            logging.error(f"Lỗi: {e}")

    
def main():
    balance = 0
    while True:
        menu()
        choice = input("Nhập vào lựa chọn của bạn: ")

        match choice:
            case "1":
                deposit(balance)
            case "4":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()
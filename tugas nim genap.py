def fibonacci(n):
    a, b = 0, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()

def perkalian(m, n):
    hasil = m * n
    print(f"Hasil {m} x {n} = {hasil}")

while True:
    print("\nMenu Pilihan")
    print("1. Barisan Fibonacci")
    print("2. M Kali N")
    print("0. Keluar")

    pilih = int(input("Pilih Menu: "))

    if pilih == 1:
        n = int(input("Masukkan jumlah bilangan Fibonacci: "))
        print("Barisan Fibonacci:")
        fibonacci(n)

    elif pilih == 2:
        m = int(input("Masukkan nilai M: "))
        n = int(input("Masukkan nilai N: "))
        perkalian(m, n)

    elif pilih == 0:
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")
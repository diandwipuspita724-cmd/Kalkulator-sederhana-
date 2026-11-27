import math

print("=== Kalkulator Python ===")
print("Pilihan operator: +, -, *, /, %, sin, cos, tan")

# Menggunakan float agar bisa menerima angka desimal
try:
    bil1 = float(input("bil 1 = "))
    opr = input("opr (+ - * / % sin cos tan) = ").strip().lower()

    if opr == "sin":
        hasil = math.sin(math.radians(bil1))
        print("sin(", bil1, " derajat) =", hasil)
    elif opr == "cos":
        hasil = math.cos(math.radians(bil1))
        print("cos(", bil1, " derajat) =", hasil)
    elif opr == "tan":
        hasil = math.tan(math.radians(bil1))
        print("tan(", bil1, " derajat) =", hasil)
    else:
        bil2 = float(input("bil 2 = "))
        if opr == "+":
            print(bil1, "+", bil2, "=", bil1 + bil2)
        elif opr == "-":
            print(bil1, "-", bil2, "=", bil1 - bil2)
        elif opr == "*" or opr == "x":
            print(bil1, "x", bil2, "=", bil1 * bil2)
        elif opr == "/":
            if bil2 == 0:
                print("Error: Tidak bisa membagi dengan angka nol (0)!")
            else:
                print(bil1, "/", bil2, "=", bil1 / bil2)
        elif opr == "%":
            print(bil1, "%", bil2, "=", bil1 % bil2)
        else:
            print("Error: Operator yang kamu pilih tidak dikenali!")
except ValueError:
    print("Error: Masukkan angka yang valid, jangan huruf atau teks kosong!")
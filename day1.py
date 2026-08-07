kilowat = int(input("หน่วยไฟฟ้าที่ Kwh:"))
if kilowat<=100:
    rate = 3.50
else:
    rate = 4.20
total = kilowat*rate+20

print("ค่าไฟ", total, "บาท")

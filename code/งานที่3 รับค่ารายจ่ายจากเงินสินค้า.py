#งานที่ 3
print ("เริ่มโปรเเกรม")
print ("คำนวนรายรับรายจ่าย")
print ("จบ")

# รับค่ารายรับ
income1 = float(input("รายรับจากการขายสินค่า : "))
income2 = float(input("รายรับอื่นๆ : "))


#รับค่ารายจ่าย
expense1 = float(input("รายจ่ายวัตถุดิบ"))
expense2 = float(input("รายจ่ายอื่นๆ"))

# คำนวณรายรับรวมเเละรายจ่ายรวม
totalincome = income1 + income2
totalExpense = expense1 + expense2
# คำนวณยอดคงเหลือ
balance = totalincome - totalExpense

# เเสดงผลทศนิยม 2 ตำเเหน่ง
print(f"รายรับรวม : {totallncome:,.2f} บาท")
print(f"รายจ่ายรวม :{totalExpense:,.2f} บาท")
print(f"ยอดคงเหลือ : {balance:,.2f} บาท")
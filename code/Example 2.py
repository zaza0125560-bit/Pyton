##22 ธันวาคม 2569
#qty = 12
#unit_price = 2.5
#unm1 = 1250
#unm2= 500
#print (unm1/unm2) # หารปกติ
#print (unm1//unm2) # หารปัดเศษ
#print (unm1%unm2) # หารเอาเศษ

#pages = 1250
#per_ream = 500
#print (f"{(pages / per_ream):.2f}")
#print (pages // per_ream)
#print (pages % per_ream)


##customer = input("ชื่อลูกค้า : ")
##page_count = int(input("จำนวนหน้ากระดาษ :"))
##print = float(input("ราคา : "))

bw_rate = 1.50
color_rate = 8.00
binding_rate = 35.00
bw_qty = int(input("จำนวนหน้าขาวดำ :"))
color_qty = int(input("จำนวนหน้าสำ :"))
binding_qty = int(input("จำที่เข้าเล่ม :"))

bw_cost = bw_rate * bw_qty
color_cost = color_rate * color_qty
binding_cost = binding_rate * binding_qty
cost = bw_cost + color_cost + binding_cost

print (f"ขาวดำแผ่น {bw_rate:.2f}" )
print (f"สีแผ่นละ {color_rate:.2f}" )
print (f"เข้าเล่ม เล่มละ {binding_rate:.2f}")
print (f"ราคาหน้าขาวดำทั้งหมดที่ต้องจ่าย {bw_cost}")
print (f"ราคาหน้าสีทั้งหมดที่ต้องจ่าย {color_cost}")
print (f"ราคราเข้าเล่มทั้งหมดที่ต้องจ่าย {binding_cost}")
print (f"ราคาทั้งหมดที่ต้องจ่าย {cost}")


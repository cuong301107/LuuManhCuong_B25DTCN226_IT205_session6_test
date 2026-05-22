
price = int(input('nhập đơn giá sản phẩm:'))
quantity = int(input('nhập số lượng sản phẩm: '))
total_bill = price * quantity
if total_bill >= 1000000:
    total_bill = total_bill *0.9
print (f'tổng đơn hàng:: {total_bill}')



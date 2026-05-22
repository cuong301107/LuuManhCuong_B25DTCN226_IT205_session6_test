count_of_product =int(1)
total_product =int(0)
while True:
    input_product = int(input(f'nhập số lượng thùng {count_of_product}, 0 để thoát: '))
    if input_product < 0: 
        print('số lượng không hợp lệ, bỏ qua thùng này!')
        continue
    elif input_product > 0:
        count_of_product += 1
        total_product += input_product  
    else:
        break
print(f'số lượng sản phẩm: {count_of_product}')
print(f'tổng số lượng sản phẩm là: {total_product}')


    
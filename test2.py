for i in range(3):
    password = input('nhập mật khẩu: ')
    if password == '123456':
        print('đăng nhập thành công!')
        exit()
    else:
        print('sai mật khẩu, vui lòng nhập lại')
print('tài khoản đã bị khóa!')
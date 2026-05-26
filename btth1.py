while True:
    print('\n+' + '='* 45 + '+')
    print('|      HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK       |')
    print('+' + '='* 45 + '+')
    print('| 1. Nhập tên và phân tích thông tin video    |')
    print('| 2. Chuẩn hoá tên tài khoản                  |')
    print('| 3. Kiểm tra tính hợp lệ của hastag          |')
    print('| 4. Tìm kiếm và thay thế từ khoá trong mô tả |')
    print('| 5. Thoát chương trình                       |')
    print('+' + '='* 45 + '+')

    choice = input('Lựa chọn chức năng: ')
    match choice:
        case '1':
            while True:
                user_name = input('Nhập tên tài khoản: ').strip()
                if user_name == '':
                    print('[CẢNH BÁO] -> Tên tài khoản không được để trống')
                    continue
                else: 
                    break
            title = input('Nhập tiêu đề video: ').strip().title()
            while True:
                describe = input('Nhập mô tả: ').strip()
                if describe == '':
                    print('[CẢNH BÁO] -> Mô tả video không được để trống')
                else:
                    break
            hastag = input('Nhập hastag (phân cách nhau bởi dấu phẩy): ').strip()
                
            print('|====== Thống kê thông tin video ======|')
            print(f'Người đăng: {user_name}')
            print(f'Tiêu đề: {title}')
            print(f'Mô tả: {describe}')      
            print(f'Hastag: {hastag}')
            
            print('|====== Phân tích thông tin video ======|')
            list_hastag = hastag.split(',')
            describe_length = describe.replace(' ', '')
            print('Độ dài mô tả: ', len(describe))
            print('Số lượng chữ trong mô tả: ', len(describe_length))
            print('Số lượng hastag: ', len(list_hastag))
            print(f'Chữ thường: {describe.lower()}')
            print(f'Chữ hoa: {describe.upper()}')
        case '2':
            try:
                standardization_name = ('@' + user_name.lower().replace(' ', '_'))
                print(f'Tên tài khoản được chuẩn hoá: {standardization_name}')
            except NameError:
                print('[CẢNH BÁO] -> Chưa có thông tin tài khoản')
        case '3':
            while True:
                add_hastag = input('Nhập hastag: ').strip()
                if add_hastag == '':
                    print('[CẢNH BÁO] -> Hashtag không được rỗng')
                elif add_hastag[0] != '#':
                    print('[CẢNH BÁO] -> Hastag phải bắt đầu bằng ký tự #')
                elif ' ' in add_hastag:
                    print('[CẢNH BÁO] -> Hashtag không được chứa khoảng trắng')
                elif len(add_hastag) < 2:
                    print('[CẢNH BÁO] -> Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #')
                else:
                    print('=> Hastag hợp lệ')
                    break
        case '4':
            try: 
                search_key = input('Nhập từ khoá tìm kiếm: ').strip()
                result = describe.find(search_key)
                if result == -1:
                    print('Không tìm thấy từ khoá cần tìm trong mô tả')
                    continue
                replace_key = input('Nhập từ khoá thay thế: ')
                describe = describe.replace(search_key,replace_key)
                print('Số lần từ khoá xuất hiện: ', len(result))
                print(f'Mô tả: {describe}')
            except NameError:
                print('[CẢNH BÁO] -> Chưa có mô tả')
        case '5':
            print('Kết thúc chường trình')
            break
        case _:
            print('\nLựa chọn không hợp lệ')

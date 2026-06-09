# Hiển thị danh sách đặt lịch
def display_booking(list_booking):
    if list_booking == []:
        print('Danh sách hiện chưa có lịch đặt!')
        return
    
    template = ('{booking_id:<6} | {room_name:<20} | {deparment:<20} | {start_time:<14} | {end_time:<14} | {total_time:<18} | {type}')
    
    print('-- Danh sách đặt lịch --')
    print(f'{'Mã':<6} | {'Tên phòng':<20} | {'Tên/Phòng đặt':<20} | {'Giờ bắt đầu':<14} | {'Giờ kết thúc':<14} | {'Tổng thời lượng':<18} | {'Phân loại'}')

    for b in list_booking:
        print(template.format_map(b))


def type_time(total_time):
    if total_time >= 6:
        return 'Quá tải'
    elif total_time >= 4:
        return 'Dài'
    elif total_time >= 2:
        return 'Tiêu chuẩn'
    else:
        return 'Ngắn'

# Đăng ký lịch đặt phòng mới
def add_booking(list_booking):
    input_id = input('Nhập mã phòng: ').strip().upper()
    if input_id == '':
        print('Mã phòng không được trống!')
        return
    
    for b in list_booking:
        if b['booking_id'] == input_id:
            print('Mã này đã tồn tại!')
            return
        
    input_room = input('Nhập tên phòng họp: ').strip()
    if input_room == '':
        print('Tên phòng họp không được để trống!')
        return
    
    input_department = input('Nhập tên hoặc tên phòng ban đặt: ').strip()
    if input_department == '':
        print('Tên/Phòng ban đặt không được để trống!')
        return
    
    while True:
        try:
            input_start = int(input('Nhập giờ bắt đầu: ').strip())

            if input_start > 24 or input_start < 0:
                print('Nhập giờ không hợp lệ, vui lòng nhập trong (Mốc giờ 24h)')
                continue
        except:
            print('Vui lòng nhập giờ là số nguyên!')
            continue
        break

    while True:
        try:
            input_end = int(input('Nhập giờ kết thúc: ').strip())

            if input_end > 24 or input_end < 0:
                print('Nhập giờ không hợp lệ, vui lòng nhập trong (Mốc giờ 24h)')
                continue

            if input_end < input_start:
                print('Giờ kết thúc phải lớn hơn giờ bắt đầu!')
                continue
        except:
            print('Vui lòng nhập giờ là số nguyên!')
            continue
        break

    total_time = input_end - input_start
    type = type_time(total_time)

    new_booking = {
        'booking_id': input_id,
        'room_name': input_room, 
        'deparment': input_department, 
        'start_time': input_start, 
        'end_time': input_end, 
        'total_time': total_time, 
        'type': type
    }
    list_booking.append(new_booking)
    print('Đặt lịch thành công!')


# Cập nhật thông tin lịch hẹn
def edit_info_booking(list_booking):
    if list_booking == []:
        print('Danh sách lịch đặt hiện đang trống không thể cập nhật!')
        return

    input_id = input('Nhập mã lịch đặt cần cập nhật: ').strip().upper()
    if input_id == '':
        print('Mã không được để trống!')
        return
    
    found = False

    for b in list_booking:
        if b['booking_id'] == input_id:
            found = True
            
            input_room = input('Nhập tên phòng họp: ').strip()
            if input_room == '':
                print('Tên phòng họp không được để trống!')
                return
            
            input_department = input('Nhập tên hoặc tên phòng ban đặt: ').strip()
            if input_department == '':
                print('Tên/Phòng ban đặt không được để trống!')
                return
            
            while True:
                try:
                    input_start = int(input('Nhập giờ bắt đầu: ').strip())

                    if input_start > 24 or input_start < 0:
                        print('Nhập giờ không hợp lệ, vui lòng nhập trong (Mốc giờ 24h)')
                        continue
                except:
                    print('Vui lòng nhập giờ là số nguyên!')
                    continue
                break

            while True:
                try:
                    input_end = int(input('Nhập giờ kết thúc: ').strip())

                    if input_end > 24 or input_end < 0:
                        print('Nhập giờ không hợp lệ, vui lòng nhập trong (Mốc giờ 24h)')
                        continue

                    if input_end < input_start:
                        print('Giờ kết thúc phải lớn hơn giờ bắt đầu!')
                        continue
                except:
                    print('Vui lòng nhập giờ là số nguyên!')
                    continue
                break

            total_time = input_end - input_start
            type = type_time(total_time)

            b['room_name'] = input_room
            b['start_time'] = input_start
            b['end_time'] = input_end
            b['total_time'] = total_time
            b['type'] = type

            print('Đã cập nhật lại thông tin lịch đặt thành công!')
            break

    if not found:
        print('Mã này đã tồn tại!')
        return


# Hủy/Xóa lịch đặt
def delete_booking(list_booking):
    if list_booking == []:
        print('Danh sách lịch đặt hiện đang trống không thể xóa!')
        return

    input_id = input('Nhập mã booking cần xóa: ').strip().upper()
    if input_id == '':
        print('Mã cần xóa không được để trống!')
        return
    
    found = False

    for b in list_booking:
        if b['booking_id'] == input_id:
            found = True
            
            confirm = input('Bạn có chắc chắn muốn xóa không (y/n)?: ').strip().lower()

            if confirm == 'y':
                list_booking.remove(b)
                print(f'Đã xóa {input_id} thành công!')
                break
            else:
                break
            
    if not found:
        print(f'Không tìm thấy mã {input_id} để xóa!')


# TODO: Tìm kiếm lịch đặt




def main():
    list_booking = [
        {
        'booking_id': 'BK001',
        'room_name': 'Phòng Thảo Luận A', 
        'deparment': 'Phòng Marketing', 
        'start_time': 9, 
        'end_time': 12, 
        'total_time': 3, 
        'type': 'Tiêu chuẩn'
        }
    ]

    while True:
        try:
            choice = int(input('''\n-- MENU --
1. Hiển thị ds đặt lịch
2. Đăng ký lịch đặt phòng mới
3. Cập nhật thông tin lịch hẹn
4. Hủy/Xóa lịch đặt phòng
5. Tìm kiếm lịch đặt phòng
6. Thống kê mật độ sử dụng
7. Phân loại khung giờ tự động
8. Thoát chương trình

Nhập chọn chức năng: '''))
            print()
        except:
            print('Nhập chức năng không hợp lệ!')
            continue

        match choice:
            case 1:              
                display_booking(list_booking)

            case 2:
                print('-- Đăng ký đặt lịch --')
                add_booking(list_booking)

            case 3:
                print('-- Cập nhật thông tin lịch đặt phòng --')
                edit_info_booking(list_booking)

            case 4:
                print('-- Xóa lịch đặt phòng --')
                delete_booking(list_booking)

            case 8:
                print('Tạm biệt! Chương trình đã thoát.')
                break

            case _:
                print('Chức năng không hợp lệ, vui lòng chọn (1-8)!')

main()
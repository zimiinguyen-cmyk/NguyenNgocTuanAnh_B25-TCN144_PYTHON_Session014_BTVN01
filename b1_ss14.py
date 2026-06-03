# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)

# Giá trị 15000 đang được gán cho tham số discount
# Giá trị 0.1 đang được gán cho tham số shipping_fee

# Chuyền sai số
# discount = 15000
# shipping_fee = 0.1
# Nên phép tính thành 100000 - (100000 * 15000) + 0.1 ra số âm lớn

# final_payment = order_total + 5000 lỗi vì order_total ko chứa số

# Biến order_total có giá trị là None vì hàm calculate_final_price() không có lệnh return nên tự động trả về None khi hàm kết thúc

#Sự khác nhau giữa print(total) và return total
#print(total):
#Chỉ hiển thị dữ liệu ra màn hình
#Không lưu được kết quả để tính tiếp	
#Hàm vẫn trả về None nếu không có return
#return total
#Trả kết quả về nơi gọi hàm
#Có thể gán vào biến và tiếp tục xử lý
#Hàm trả về giá trị thực sự

# Cần sửa thành 
# def calculate_final_price(price, discount, shipping_fee):
#    total = price - (price * discount) + shipping_fee
#    return total
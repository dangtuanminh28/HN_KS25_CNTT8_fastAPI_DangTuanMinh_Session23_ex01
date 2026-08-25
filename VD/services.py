'''
khi 1 user muốn gọi API mà server muốn biết ai là người gọi API đấy, có bao nhiêu cách? /users/profile hiện trang cá nhân của Đạt.
C1: khi người dùng đăng nhập thành công thì lưu user_id vào client, mỗi request + user_id
VẤN ĐỀ: dễ bị giả mạo
localstorage.setItem("user_id",1)
C2: dùng JWT
+ Đăng nhập thành công
+ Server sẽ tạo ra JWT --> trả về client lưu lại
+ Mỗi lần gọi API + JWT
+ Thành phần JWT:
    p1. header thông tin thuật toán
    p2. payload (user_id:1, role:user)
    p3. signature (chữ ký)
    Nếu bị lộ JWT : thì người khác sẽ truy cập được tất cả API của người dùng Nhưng không cập nhật được payload nhờ signature. Nên chúng ta phải set hạn cho JWT (token)
    Nếu hạn 1 ngày:
    Nếu để hạn 15p: đăng nhập 8h45 thì 9:01 truy cập không được--> refresh token Còn nếu lộ signature thì hacker sẽ thay đổi được payload
C3: lưu session vào server
khi đăng nhập thành công
lưu trên server sau đó --> trả về client lưu lại

btvn đăng ký thành công mã hóa mật khẩu --> đăng nhập thành công tạo token --> refresh token
'''
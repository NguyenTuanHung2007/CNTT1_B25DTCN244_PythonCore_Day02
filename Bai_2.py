students = [
    {"id": "SV01", "name": "  Nguyen Van An  ", "email": "an.nguyen@rikkei.edu.vn", "phone": "0987654321"},
    {"id": "SV02", "name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"id": "SV03", "name": " Le Hoang Cuong ", "email": "cuong@gmail.com", "phone": "09876abcde"},
    {"id": "SV04", "name": "Pham Minh Dung", "email": "dung@gmail.com", "phone": "0355667788"}
]

for sv in students:
    name = sv["name"].strip()
    email = sv["email"].strip()
    phone = sv["phone"].strip()
    
    errors = []
    
    if email.count('@') != 1:
        errors.append("Thieu @")
    elif not (email.endswith(".com") or email.endswith(".edu.vn")):
        errors.append("Email sai dinh dang")
        
    if len(phone) != 10 or not phone.startswith('0') or not phone.isdigit():
        if not phone.isdigit():
            errors.append("SDT chua chu")
        else:
            errors.append("SDT sai quy cach")

    status = ""
    if not errors:
        status = "HO SO HOP LE"
    else:
        status = f"KHONG HOP LE ({', '.join(errors)})"
        
    print(f"[{sv['id']}] {name} | Email: {email} | SDT: {phone} -> {status}")

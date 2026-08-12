raw_products = [
    {"product_code": "P301", "name": "Laptop Dell XPS", "price": 25000000, "stock": 10, "status": "available"},
    {"product_code": " p101 ", "name": "Chuột Logitech", "price": 500000, "stock": 50, "status": "available"},
    {"product_code": "P202", "name": "Màn hình LG 27", "price": 6000000, "stock": 0, "status": "out_of_stock"},
    {"product_code": "P102", "name": "Bàn phím Cơ", "price": 1200000, "stock": 15, "status": "available"},
    {"product_code": "P302", "name": "Tai nghe Sony", "price": 3500000, "stock": 8, "status": "available"}
]

raw_orders = [
    {"order_code": "ORD001", "customer": "Nguyễn Văn A", "amount": 15000000, "status": "COMPLETED"},
    {"order_code": "ORD002", "customer": "Trần Thị B", "amount": 2500000, "status": "COMPLETED"},
    {"order_code": "ORD003", "customer": "Lê Văn C", "amount": 8000000, "status": "PENDING"},
    {"order_code": "ORD004", "customer": "Phạm Văn D", "amount": 45000000, "status": "COMPLETED"}
]

def clean_and_validate_products(products):
    valid_product = []

    for product in products:
        clean_code = product.get("product_code").strip().upper()

        if len(clean_code) > 4 and clean_code[0] == "P" and clean_code[1:].isdigit():
            update_product = product.copy()
            update_product["product_code"] = clean_code
            valid_product.append(update_product)

    return valid_product  
        
def binary_search_product(products, target_code):
    target = target_code.strip().upper()

    left = 0
    right = len(products) - 1

    while left <= right:
        mid = (left + right) // 2

        current_code = products[mid].get("product_code").strip().upper()

        if current_code == target:
            return products[mid]
        elif current_code < target:
            left = mid + 1
        else:
            right = mid - 1
    return None

def merge_sort(products):
    if len(products) <= 1:
        return products
    
    mid = len(products) // 2
    left_half = merge_sort(products[:mid])
    right_half = merge_sort(products[mid:])
    
    return merge(left_half, right_half)  

def merge(left, right):
    sorted_list = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i]["price"] >= right[j]["price"]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1
            
    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    
    return sorted_list

def sort_products_by_price_desc(products):
    return merge_sort(products)

def analyze_order_stats(orders):
    if not orders:
        return {"total_revenue": 0.0, "max_order": None}
    
    total_revenue = 0.0
    
    max_order = max(orders, key=lambda x: x["amount"])
    
    for order in orders:
        if order["status"] == "COMPLETED":
            total_revenue += order["amount"]
            
    return {
        "total_revenue": total_revenue,
        "max_order": max_order
    }
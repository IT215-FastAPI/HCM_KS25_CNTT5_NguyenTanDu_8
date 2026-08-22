raw_dishes = [ 
    {"name": "Phở Bò Special", "price": 120000, "status": "available"}, 
    {"name": " bún chả ", "price": 45000, "status": "available"}, 
    {"name": "Lẩu Thái Hải Sản", "price": 250000, "status": "out_of_stock"}, 
    {"name": "Gỏi Cuốn Tôm Thịt", "price": 60000, "status": "discontinued"}, 
    {"name": "Cơm Tấm Sườn Nướng", "price": 150000, "status": "available"} 
] 

def clean_and_validate_dishes(dishes:list[dict]) -> list:
    clean_dishes = []

    for dish in dishes:
        item = dish.get("name","")
        clean = item.strip().title()

        if len(clean) >= 2:
            dish["name"] = clean
            clean_dishes.append(dish)
    return clean_dishes

def search_dishes(dishes:list[dict], max_price = int , status = None) -> list:
    search_list = []
    for dish in dishes:
        search_price = dish.get("price","")

        if status is not None and search_price<= max_price:
            search_list.append(dish)
        if search_price <= max_price:
            search_list.append(dish)

    return search_list

# def sort_dishes_by_price_desc(dishes:list[dict]) -> list:
#     sort_list = dishes.copy
#     tempt = 0
#     for i in sort_list:
#         for j in sort_list-i:
#             if i["price"] < j["price"]:
#                 tempt = i["price"]
#                 i["price"] = j["price"]
#                 j["price"] = tempt

#     return sort_list
    

if __name__ == "__main__":
    print("Danh sách món ăn sau khi được chuẩn hóa:")
    for i in clean_and_validate_dishes(raw_dishes):
        print(f"{i}\n")

    max_price = int(input("Nhập giá món ăn cần tìm: "))
    status = input("Nhập trạng thái món ăn cần tìm: ")
    print("Danh sách các món ăn cần tìm:")
    for i in search_dishes(raw_dishes, max_price, status):
        print(f"{i}\n")

    # print("Danh sách sau khi được sắp xếp là: ")
    # for i in sort_dishes_by_price_desc(raw_dishes):
    #     print(f"{i}\n")
    
   
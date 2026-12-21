def field(items, *keys):
    if not keys:
        raise ValueError("Укажите хотя бы один ключ")
    for item in items:
        selected = {key: item[key] for key in keys if item.get(key) is not None}
        if selected:
            yield selected[keys[0]] if len(keys) == 1 else selected


if __name__ == "__main__":
    goods = [{"title": "Ковёр", "price": 2000},
             {"title": "Диван", "price": None}, {}]
    print(list(field(goods, "title")))
    print(list(field(goods, "title", "price")))

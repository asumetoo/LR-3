def field(items, *args):
    assert len(args) > 0
    for item in items:
        if len(args) == 1:
            key = args[0]
            value = item.get(key)
            if value is not None:
                yield value
        else:
            d = {k: item.get(k) for k in args if item.get(k) is not None}
            if len(d) > 0:
                yield d


if __name__ == '__main__':
    goods = [
        {'title': 'Ковер', 'price': 2000, 'color': 'green'},
        {'title': 'Диван', 'color': 'black'}
    ]

    print(list(field(goods, 'title')))
    print(list(field(goods, 'title', 'price')))

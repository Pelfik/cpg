def dec_to_bin(cislo):
    # funkce prevede cislo na binarni reprezentaci (cislo muze byt str i int!!!)
    # 7 -> "111"
    # 5 -> "101"

    int_value = int(cislo)
    if int_value < 0:
        raise ValueError("Cislo musi byt nezaporne")
    elif int_value == 0:
        return "0"

    result = ""
    while int_value > 0:
        mod = int_value % 2
        rest = int_value // 2

        # 0 nebo 1
        result = str(mod) + result
        int_value = rest

    return result


def test_dec_to_bin():
    assert dec_to_bin("0") == "0"
    assert dec_to_bin(1) == "1"
    assert dec_to_bin("100") == "1100100"
    assert dec_to_bin(101) == "1100101"
    assert dec_to_bin(127) == "1111111"
    assert dec_to_bin("128") == "10000000"
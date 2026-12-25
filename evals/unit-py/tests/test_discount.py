from shop.discount import discount_rate


def test_new_member_with_a_small_order_gets_nothing():
    assert discount_rate(0, 10) == 0

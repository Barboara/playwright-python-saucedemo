from playwright.sync_api import expect


def test_six_products_are_displayed(logged_in):
    expect(logged_in.items).to_have_count(6)


def test_sort_name_z_to_a(logged_in):
    logged_in.sort_by("za")
    names = logged_in.names()
    assert names == sorted(names, reverse=True)


def test_sort_price_low_to_high(logged_in):
    logged_in.sort_by("lohi")
    prices = logged_in.prices()
    assert prices == sorted(prices)


def test_sort_price_high_to_low(logged_in):
    logged_in.sort_by("hilo")
    prices = logged_in.prices()
    assert prices == sorted(prices, reverse=True)

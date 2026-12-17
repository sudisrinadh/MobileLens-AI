import pytest

from services.url_validator import validate_url


def test_valid_url():

    url = (
        "https://www.flipkart.com/example-phone"
        "/p/itm123?pid=MOB123"
    )

    assert validate_url(url) == "MOB123"


def test_invalid_domain():

    with pytest.raises(ValueError):

        validate_url(
            "https://example.com/p/itm123?pid=MOB123"
        )


def test_missing_product_id():

    with pytest.raises(ValueError):

        validate_url(
            "https://www.flipkart.com/phone/p/itm123"
        )
from cdn.geo_utils import calculate_distance, LOCATIONS


def test_same_location():

    location = LOCATIONS["jaipur"]

    distance = calculate_distance(location, location)

    assert distance == 0


def test_distance_between_jaipur_and_delhi():

    distance = calculate_distance(
        LOCATIONS["jaipur"],
        LOCATIONS["delhi"]
    )

    assert 230 < distance < 240


def test_distance_is_symmetric():

    distance1 = calculate_distance(
        LOCATIONS["jaipur"],
        LOCATIONS["mumbai"]
    )

    distance2 = calculate_distance(
        LOCATIONS["mumbai"],
        LOCATIONS["jaipur"]
    )

    assert distance1 == distance2


def test_delhi_is_closer_than_london():

    delhi_distance = calculate_distance(
        LOCATIONS["jaipur"],
        LOCATIONS["delhi"]
    )

    london_distance = calculate_distance(
        LOCATIONS["jaipur"],
        LOCATIONS["london"]
    )

    assert delhi_distance < london_distance
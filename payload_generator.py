def generate_boundary_payloads(minimum, maximum):

    payloads = [
        minimum - 1,
        minimum,
        minimum + 1,
        maximum - 1,
        maximum,
        maximum + 1
    ]

    return payloads


def generate_type_payloads():

    return ["hello", None, [], {}, True, 19.5]


if __name__ == "__main__":

    print(generate_boundary_payloads(18, 120))
    print(generate_type_payloads())
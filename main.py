def threshold(x):
    if x < 0:
        return 0
    return 1

def neuron(inputs, weights, bias):
    total = 0

    for i in range(len(inputs)):
        total += inputs[i] * weights[i]

    total += bias

    return threshold(total)

def network(a, b):
    h1 = neuron([a, b], [1, 1], -0.5)
    h2 = neuron([a, b], [-1, -1], 1.5)

    output = neuron([h1, h2], [1, 1], -1.5)

    return output

print(network(1, 0))
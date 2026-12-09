def add(a, b):
  return a + b


def difference(a, b):
  return abs(a - b)


def test_calculator():
  assert difference(1, 5) == 4
  assert add(1, 5) == 6
  assert add(-3, 2) == -1

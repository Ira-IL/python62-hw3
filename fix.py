def greet(name, lang = 'en'):
    return f"Hello, {name}, {lang}"

print(greet(name="Ann"))

print('=' * 20)

def total(*args):
    return sum(args)

def wrapper(values):
    return total(*values)

print(wrapper([1, 2, 3]))

print('=' * 20)

def greet(name, punctuation="!"):
    return "Hi, " + name + punctuation


def greet_with_options(name, **kwargs):
    return greet(name, **kwargs)


print(greet_with_options("Bob", punctuation="???"))

print('=' * 20)

def show(kwargs1, **kwargs):
    print(kwargs)

show(2, name='Ira')

print('=' * 20)

def add_item(x, items=None):
    if items is None:
        items = []

    items.append(x)
    return items

print(add_item(1))
print(add_item(2))

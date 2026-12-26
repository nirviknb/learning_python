def f(*args, **kwargs):
    print("Positional: ", args)
    print("Named: ", kwargs)

f(10, 20, 30)
f(galleons=100, sickeles=50, knuts=25)
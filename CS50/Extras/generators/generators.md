generators:
function that produces a sequence of values lazily.
One item at a time on deman
instead of building and returning an entire list in memory all at once

YIELD instead of 'return'
# Normal function: builds the whole list in memory
def squares_list(n):
    result = []
    for i in range(n):
        result.append(i * i)
    return result

# Generator function: yields one value at a time
def squares_gen(n):
    for i in range(n):
        yield i * i
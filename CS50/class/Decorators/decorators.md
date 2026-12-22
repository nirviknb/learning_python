Decorators change how an attribute or method is accessed

@property: It wraps a methos. It runs when you read an obj.attr. It is used to compute values on the fly or expose a backing field cleanly

@<name>.setter wraps a method. It runs when you assign obj.attr=value. it is used to validate, normalise or guard writes

@classmethod: wraps a method. Runs when  you calll cls.method(...) or obj.method. It is alternative constructor or class-wide logic

@property:
Computed or guarded  read
It lets you call a method like a normal attribute--no parentheses
e.g.:
class Circle:
    def __init__(self, radius):
        self.radius=radius
    @property
    def area(self):
        return 3.14159 * self.radius **2

c=Circle(2)
print(c.area)

#Use it when: a value depends on other attributes, should not be cached stale, or might later need a setter without breaking caller

2. @<name>.setter(Validation on write)
Paired with @property, it intercepts assignments(obj.attr=...), including inside __init__. If you assign self.attr=... there

e.g.
class Student:
    ALLOWED={"Gryffindor", "Hufflepuff"}
    def __init__(self, name, house):
        self.name=name
        self.house=house

    @property
    def house(self):
        return self._house

    @house.setter
    def house(self, value)
        if value not in self.ALLOWED:
            raise ValueError(f"Invalid house: {value}")
            self._house=value


# use when you need invariants(ranges, allowed sets, trimming whitespace) on assignment

3. @classmethod (Class-aware method)
Instead of receivin g the instance (self), it receives the class itself(cls)
e.g.
class Student:
    def __init__(self, name, house):
        self.name=name
        self.housee=house

    @classmethod
    def from_csv_line(cls, line):
        name, house=[part.strip() for part in line.split(",")]
        return cls(name, house)

s=Student.from_csv_line("Harry, Gryffindor)

# use it when you want alternative constructors(from_json, from_dict, from_env)

# use it when you are updating class-level state or calling cls(...) so subclasses automatically construct their own type

--> How they fit together
Regular method(def great(self)): needs an existing instance; operates on that instance's data
@property+@<name>.setter: controls one instance's attribute on read/write
@classmethod: operates at the class level, often to create an instance in the first place
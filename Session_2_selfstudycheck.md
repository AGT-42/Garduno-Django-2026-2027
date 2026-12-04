#What I learned in session 1.

##Pillars of OOP:

Encapsulation, Polymorphism, Inheritance, & Abstraction.

>Encapsulation: Keeping the data and methods together in a single class and then controlling the access to it. (organizaing)

>Abstraction: Hiding details and onyl showing whats needed(focus on what obj does)

>Inheritance: One class to resuse stuff from another.

>Polymorphism: Diff classes can use same method but behave diff


##I. encapsulation: 
>using methods to get or change data safely

    _var : treated as protected value
    __var : name manggling so u cant fiddle with it accidentally

##II. Abstraction

    abc module : make abstract classes
    abstract class cant directly be initialized
    @abstractmethod requires a subclass to use specific method

##III. Inheritance

    >Parent & child concepts
    method overriding, so replacing an inherited method but replace it w a custom ver that works the same way\
    super() calls the next class's method in the inheritance order.

##IV. Polymorphism

    Duck typing is an obj used on what it can do, not limited to a class
    method override again
    same interface: diff objs can respond to same method call

##V. Dunder
 
   Dunder methods are special Python methods that start and end with double underscores (__).

##VI. MEthods
    __init__()	Initializes an object when created.
__str__()	Controls what appears when you print an object.
__repr__()	Representing
__eq__()	Defines how objects are compared using ==.
__lt__()	object comparing using <.
__add__()	objects working with +.
__next__()	Gets the next item during iteration.

##VII. Class, static, and instance methods

    self = individual obj
    cls = whole class
    @staticmethod = func in a class that doesn't need (self) or (cls) 
    alternative constructor = special class method that gives u diff way to create obj

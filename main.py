class Animal:
    id_counter = 1
    animals = []

    # Constructor: Automatically executes when an object is created.
    def __init__(self, name, gender, sound):

        # Instance ttributes
        self.id = Animal.id_counter
        self.name = name
        self.gender = gender
        self.sound = sound

        # Increment the ID counter for the next animal.
        Animal.id_counter += 1

        # Append the newly created object to the animals list.
        self.animals.append(self)

        print(f"{self.name} is created successfully.")

    # Dunder Method: REPRESENTANTION
    def __repr__(self):
        return self.name

    # Instance Method: Operates on a specific animal instance.
    def speak(self):
        print(f"{self.name} says {self.sound}")

    # Class Method: Operates on the class itself.
    @classmethod
    def remove(cls, id):

        # next() retrieves the first matching animal from the iterator.
        # x represents each animal in the animals list.
        # if x.id == id checks whether the animal's ID matches the given ID.
        # None is returned if no matching animal is found.
        animal = next((x for x in cls.animals if x.id == id), None)

        # Check if the animal was not found.
        if animal is None:
            print(f"Animal id {id} does not exist.")
            return

        # Remove the specific animal object from the animals list.
        cls.animals.remove(animal)

        # animal.name accesses the name attribute of the removed object.
        print(f"Animal id {id} named {animal.name} is removed successfully.")


# Creating Animal instances.
dog1 = Animal('Browny', 'Male', 'Arp!')
dog2 = Animal('Blacky', 'Female', 'Woof!')
cat = Animal('Garfield', 'Female', 'Meow!')

# Display all animals currently stored in the class list.
print(Animal.animals)

# Remove an animal using its ID.
Animal.remove(2)

# Display the updated animals list.
print(Animal.animals)

# Call instance methods.
dog1.speak()
dog2.speak()
cat.speak()
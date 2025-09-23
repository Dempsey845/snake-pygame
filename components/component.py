class Component:
    _id_counter = 1

    def __init__(self, component_type):
        self.id = Component._id_counter
        Component._id_counter += 1
        self.component_type = component_type
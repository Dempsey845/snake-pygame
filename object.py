class Object:
    def __init__(self):
        self.components = {"image": None, "rect_transform": None}

    def get_component(self, component_type: str):
        return self.components[component_type]

    def add_component(self, component_type: str, component):
        self.components[component_type] = component
        return component

    def remove_component(self, component_type: str):
        del self.components[component_type]

    def has_component(self, component_type: str):
        return component_type in self.components

    def update(self):
        pass
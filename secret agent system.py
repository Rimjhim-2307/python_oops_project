class Agent:
    def __init__(self, name, agent_id, salary):
        self.name = name
        self.agent_id = agent_id
        self.__salary = salary

    def mission(self):
        print(self.name, "is on a mission")


class PoliceAgent(Agent):
    def mission(self):
        print(self.name, "is solving a case")


class RescueAgent(Agent):
    def mission(self):
        print(self.name, "is saving people")


agents = [
    PoliceAgent("Rahul", 101, 30000),
    RescueAgent("Aman", 102, 35000)
]

for agent in agents:
    agent.mission()
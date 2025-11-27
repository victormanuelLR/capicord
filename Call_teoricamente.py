class Call:
    def __init__(self):
        self.possible_events = {
            "join_call": self.join_call,
            "leave_call": self.leave_call,
            "mute_member": self.mute_member,
            "unmute_member": self.unmute_member,

        }

        self.members_in_call = {}

    def join_call(self, member):
        pass

    def leave_call(self, member):
        pass

    def mute_member(self, member):
        pass

    def unmute_member(self, member):
        pass

    def response(self):
        print("resposta")

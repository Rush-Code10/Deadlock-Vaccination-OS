class Process:
    def __init__(self, pid, required_resources):
        self.pid = pid
        self.required_resources = required_resources  # List of resource IDs
        self.allocated_resources = []
        self.state = "ready"  # ready, running, waiting, terminated
        
    def __str__(self):
        return f"P{self.pid} (needs: {self.required_resources}, has: {self.allocated_resources})"

class Resource:
    def __init__(self, rid, total_instances):
        self.rid = rid
        self.total_instances = total_instances
        self.available_instances = total_instances
        self.allocated_to = {}  # {pid: count}
        
    def __str__(self):
        return f"R{self.rid} (available: {self.available_instances}/{self.total_instances})"

class SystemState:
    def __init__(self):
        self.processes = {}
        self.resources = {}
        self.deadlock_detected = False
        self.vaccination_rules = []
        
    def add_process(self, pid, required_resources):
        self.processes[pid] = Process(pid, required_resources)
        
    def add_resource(self, rid, total_instances):
        self.resources[rid] = Resource(rid, total_instances)
        
    def allocate_resource(self, pid, rid):
        if (pid in self.processes and rid in self.resources and 
            self.resources[rid].available_instances > 0 and
            rid in self.processes[pid].required_resources):
            
            self.resources[rid].available_instances -= 1
            if pid in self.resources[rid].allocated_to:
                self.resources[rid].allocated_to[pid] += 1
            else:
                self.resources[rid].allocated_to[pid] = 1
                
            if rid not in self.processes[pid].allocated_resources:
                self.processes[pid].allocated_resources.append(rid)
                
            return True
        return False
        
    def release_resource(self, pid, rid):
        if (pid in self.processes and rid in self.resources and 
            pid in self.resources[rid].allocated_to):
            
            self.resources[rid].available_instances += 1
            self.resources[rid].allocated_to[pid] -= 1
            
            if self.resources[rid].allocated_to[pid] == 0:
                del self.resources[rid].allocated_to[pid]
                
            if rid in self.processes[pid].allocated_resources:
                self.processes[pid].allocated_resources.remove(rid)
                
            return True
        return False
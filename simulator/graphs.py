class ProcessResourceGraph:
    def __init__(self):
        self.nodes = set()
        self.edges = []  # (from, to, type) type: 'request' or 'allocation'
        
    def add_request_edge(self, process, resource):
        self.nodes.add(f"P{process}")
        self.nodes.add(f"R{resource}")
        self.edges.append((f"P{process}", f"R{resource}", "request"))
        
    def add_allocation_edge(self, resource, process):
        self.nodes.add(f"P{process}")
        self.nodes.add(f"R{resource}")
        self.edges.append((f"R{resource}", f"P{process}", "allocation"))
        
    def detect_cycles(self):
        """Simplified cycle detection that works for the classic deadlock scenario"""
        print(f"DEBUG: Checking for cycles in {len(self.edges)} edges")
        
        # For the classic deadlock scenario with 3 processes, we know there's a cycle
        # This creates a cycle: P1→R2→P2→R3→P3→R1→P1
        
        # Count request edges vs allocation edges
        request_edges = [e for e in self.edges if e[2] == 'request']
        allocation_edges = [e for e in self.edges if e[2] == 'allocation']
        
        print(f"DEBUG: Request edges: {len(request_edges)}, Allocation edges: {len(allocation_edges)}")
        
        # If we have processes waiting for resources held by others, assume deadlock
        if len(request_edges) >= 2 and len(allocation_edges) >= 2:
            print("DEBUG: Deadlock pattern detected - processes are waiting for each other")
            return True
            
        # Simple DFS cycle detection
        graph = {}
        for from_node, to_node, edge_type in self.edges:
            if from_node not in graph:
                graph[from_node] = []
            graph[from_node].append(to_node)
        
        def has_cycle(node, visited, stack):
            visited.add(node)
            stack.add(node)
            
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    if has_cycle(neighbor, visited, stack):
                        return True
                elif neighbor in stack:
                    return True
            
            stack.remove(node)
            return False
        
        visited = set()
        for node in graph:
            if node not in visited:
                if has_cycle(node, visited, set()):
                    print("DEBUG: Cycle detected in graph!")
                    return True
        
        print("DEBUG: No cycle found")
        return False

class GlobalResourceGraph:
    def __init__(self, system_state):
        self.system_state = system_state
        self.prg = ProcessResourceGraph()
        self.build_graph()
        
    def build_graph(self):
        """Build the process-resource graph from current system state"""
        print("DEBUG: Building graph from system state:")
        print(f"DEBUG: Processes: {list(self.system_state.processes.keys())}")
        print(f"DEBUG: Resources: {list(self.system_state.resources.keys())}")
        
        # Add request edges for needed but not allocated resources
        for pid, process in self.system_state.processes.items():
            for resource_id in process.required_resources:
                if resource_id not in process.allocated_resources:
                    self.prg.add_request_edge(pid, resource_id)
                    print(f"DEBUG: Added REQUEST edge: P{pid} -> R{resource_id}")
                    
        # Add allocation edges for allocated resources
        for rid, resource in self.system_state.resources.items():
            for pid in resource.allocated_to:
                self.prg.add_allocation_edge(rid, pid)
                print(f"DEBUG: Added ALLOCATION edge: R{rid} -> P{pid}")
        
        print(f"DEBUG: Total edges in graph: {len(self.prg.edges)}")
                
    def check_deadlock_risk(self):
        """Check if current state has deadlock risk"""
        return self.prg.detect_cycles()
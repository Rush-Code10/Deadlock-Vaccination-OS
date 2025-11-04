from simulator.graphs import GlobalResourceGraph

class DeadlockVaccinator:
    def __init__(self, system_state):
        self.system_state = system_state
        self.rules_applied = []
        
    def analyze_and_vaccinate(self):
        """Analyze system and apply minimal rules to prevent deadlock"""
        grg = GlobalResourceGraph(self.system_state)
        
        # DEBUG: Print current state
        print("=== DEBUG SYSTEM STATE ===")
        for pid, process in self.system_state.processes.items():
            print(f"P{pid}: needs {process.required_resources}, has {process.allocated_resources}")
        for rid, resource in self.system_state.resources.items():
            print(f"R{rid}: allocated_to {resource.allocated_to}")
        
        risk_detected = grg.check_deadlock_risk()
        
        if risk_detected:
            print("Deadlock risk detected! Applying vaccination rules...")
            rules = self.generate_vaccination_rules(grg)
            self.apply_rules(rules)
            return True, rules
        return False, []
        
    def generate_vaccination_rules(self, grg):
        """Generate minimal rules to prevent deadlock"""
        rules = []
        
        # Rule 1: Resource ordering - enforce a total order on resource acquisition
        resource_ids = list(self.system_state.resources.keys())
        if len(resource_ids) > 1:
            rules.append({
                'type': 'resource_ordering',
                'description': f'Processes must acquire resources in order: {sorted(resource_ids)}',
                'resources': sorted(resource_ids)
            })
            
        # Rule 2: Pre-allocate critical resources for high-risk processes
        risky_processes = self.find_risky_processes(grg)
        for pid in risky_processes:
            process = self.system_state.processes[pid]
            if process.required_resources:
                critical_resource = min(process.required_resources)
                rules.append({
                    'type': 'pre_allocation',
                    'description': f'Pre-allocate R{critical_resource} for P{pid}',
                    'process': pid,
                    'resource': critical_resource
                })
                
        # Rule 3: Limit concurrent allocations
        if len(self.system_state.processes) > 1:
            rules.append({
                'type': 'concurrency_limit',
                'description': 'Limit to 2 processes accessing critical resources simultaneously',
                'max_concurrent': 2
            })
            
        return rules
        
    def find_risky_processes(self, grg):
        """Find processes that are part of potential deadlocks"""
        # Simple heuristic: processes that need multiple resources
        risky = []
        for pid, process in self.system_state.processes.items():
            if len(process.required_resources) > 1:
                risky.append(pid)
        return risky[:2]  # Return at most 2 risky processes
        
    def apply_rules(self, rules):
        """Apply vaccination rules to the system"""
        self.rules_applied.extend(rules)
        print(f"Applied {len(rules)} vaccination rules")
        
    def get_vaccination_status(self):
        return {
            'rules_applied': self.rules_applied,
            'total_rules': len(self.rules_applied),
            'protected': len(self.rules_applied) > 0
        }
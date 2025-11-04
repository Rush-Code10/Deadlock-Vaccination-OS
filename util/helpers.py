def validate_system_state(system_state):
    """Validate if the system state is consistent"""
    issues = []
    
    # Check if all required resources exist
    for pid, process in system_state.processes.items():
        for rid in process.required_resources:
            if rid not in system_state.resources:
                issues.append(f"Process P{pid} requires non-existent resource R{rid}")
                
    # Check resource allocations
    for rid, resource in system_state.resources.items():
        total_allocated = sum(resource.allocated_to.values())
        if total_allocated > resource.total_instances:
            issues.append(f"Resource R{rid} over-allocated: {total_allocated}/{resource.total_instances}")
            
    return issues

def format_system_report(system_state):
    """Create a formatted report of the system state"""
    report = []
    report.append("=== SYSTEM STATE REPORT ===")
    
    report.append("\nPROCESSES:")
    for pid, process in system_state.processes.items():
        report.append(f"  P{pid}: Needs {process.required_resources}, Has {process.allocated_resources}")
        
    report.append("\nRESOURCES:")
    for rid, resource in system_state.resources.items():
        report.append(f"  R{rid}: {resource.available_instances}/{resource.total_instances} available")
        if resource.allocated_to:
            report.append(f"    Allocated to: {resource.allocated_to}")
            
    return "\n".join(report)
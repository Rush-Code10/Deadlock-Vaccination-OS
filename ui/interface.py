import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from simulator.core import SystemState
from simulator.vaccinator import DeadlockVaccinator

class DeadlockVaccinationApp:
    def __init__(self):
        self.system_state = SystemState()
        self.vaccinator = DeadlockVaccinator(self.system_state)
        self.setup_gui()
        
    def setup_gui(self):
        self.root = tk.Tk()
        self.root.title("Deadlock Vaccination Simulator")
        self.root.geometry("900x700")
        
        # Create notebook for tabs
        notebook = ttk.Notebook(self.root)
        
        # System Setup Tab
        setup_frame = ttk.Frame(notebook)
        self.setup_system_tab(setup_frame)
        
        # Simulation Tab
        sim_frame = ttk.Frame(notebook)
        self.setup_simulation_tab(sim_frame)
        
        # Analysis Tab
        analysis_frame = ttk.Frame(notebook)
        self.setup_analysis_tab(analysis_frame)
        
        notebook.add(setup_frame, text="System Setup")
        notebook.add(sim_frame, text="Simulation")
        notebook.add(analysis_frame, text="Analysis")
        notebook.pack(expand=True, fill='both', padx=10, pady=10)
        
    def setup_preset_scenarios(self, parent):
        """Add preset scenarios dropdown"""
        preset_frame = ttk.LabelFrame(parent, text="Preset Scenarios", padding=10)
        preset_frame.pack(fill='x', pady=5)
        
        # Preset scenarios dictionary
        self.presets = {
            "Select a scenario...": {"processes": [], "resources": []},
            "Classic Deadlock (3 Processes)": {
                "resources": [
                    {"id": 1, "instances": 1},
                    {"id": 2, "instances": 1},
                    {"id": 3, "instances": 1}
                ],
                "processes": [
                    {"id": 1, "needs": [1, 2]},
                    {"id": 2, "needs": [2, 3]},
                    {"id": 3, "needs": [3, 1]}
                ]
            },
            "Simple Two-Process Deadlock": {
                "resources": [
                    {"id": 1, "instances": 1},
                    {"id": 2, "instances": 1}
                ],
                "processes": [
                    {"id": 1, "needs": [1, 2]},
                    {"id": 2, "needs": [2, 1]}
                ]
            },
            "Safe System (No Deadlock)": {
                "resources": [
                    {"id": 1, "instances": 2},
                    {"id": 2, "instances": 2}
                ],
                "processes": [
                    {"id": 1, "needs": [1]},
                    {"id": 2, "needs": [2]},
                    {"id": 3, "needs": [1, 2]}
                ]
            },
            "Resource Starvation": {
                "resources": [
                    {"id": 1, "instances": 1},
                    {"id": 2, "instances": 1},
                    {"id": 3, "instances": 1}
                ],
                "processes": [
                    {"id": 1, "needs": [1, 2, 3]},
                    {"id": 2, "needs": [1, 2, 3]},
                    {"id": 3, "needs": [1, 2, 3]}
                ]
            },
            "Dining Philosophers (5 Processes)": {
                "resources": [
                    {"id": 1, "instances": 1},
                    {"id": 2, "instances": 1},
                    {"id": 3, "instances": 1},
                    {"id": 4, "instances": 1},
                    {"id": 5, "instances": 1}
                ],
                "processes": [
                    {"id": 1, "needs": [1, 2]},
                    {"id": 2, "needs": [2, 3]},
                    {"id": 3, "needs": [3, 4]},
                    {"id": 4, "needs": [4, 5]},
                    {"id": 5, "needs": [5, 1]}
                ]
            }
        }
        
        # Scenario dropdown
        ttk.Label(preset_frame, text="Load Preset:").grid(row=0, column=0, padx=5, sticky='w')
        self.scenario_var = tk.StringVar(value="Select a scenario...")
        scenario_combo = ttk.Combobox(preset_frame, textvariable=self.scenario_var, 
                                     values=list(self.presets.keys()), state="readonly", width=30)
        scenario_combo.grid(row=0, column=1, padx=5, sticky='w')
        
        # Load button
        ttk.Button(preset_frame, text="Load Scenario", 
                   command=self.load_preset_scenario).grid(row=0, column=2, padx=10)
        
        # Auto-setup deadlock button for quick testing
        ttk.Button(preset_frame, text="Quick Deadlock Setup", 
                   command=self.quick_deadlock_setup).grid(row=1, column=0, columnspan=3, pady=5)
        
        # Clear system button
        ttk.Button(preset_frame, text="Clear System", 
                   command=self.clear_system).grid(row=2, column=0, columnspan=3, pady=5)

    def setup_system_tab(self, parent):
        # Add preset scenarios at the top
        self.setup_preset_scenarios(parent)
        
        # Process Management
        process_frame = ttk.LabelFrame(parent, text="Process Management", padding=10)
        process_frame.pack(fill='x', pady=5)
        
        ttk.Label(process_frame, text="Process ID:").grid(row=0, column=0, padx=5)
        self.process_id_entry = ttk.Entry(process_frame)
        self.process_id_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(process_frame, text="Required Resources (comma-separated):").grid(row=1, column=0, padx=5)
        self.process_resources_entry = ttk.Entry(process_frame, width=30)
        self.process_resources_entry.grid(row=1, column=1, padx=5)
        
        ttk.Button(process_frame, text="Add Process", 
                  command=self.add_process).grid(row=2, column=0, columnspan=2, pady=5)
        
        # Resource Management
        resource_frame = ttk.LabelFrame(parent, text="Resource Management", padding=10)
        resource_frame.pack(fill='x', pady=5)
        
        ttk.Label(resource_frame, text="Resource ID:").grid(row=0, column=0, padx=5)
        self.resource_id_entry = ttk.Entry(resource_frame)
        self.resource_id_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(resource_frame, text="Total Instances:").grid(row=1, column=0, padx=5)
        self.resource_instances_entry = ttk.Entry(resource_frame)
        self.resource_instances_entry.grid(row=1, column=1, padx=5)
        
        ttk.Button(resource_frame, text="Add Resource", 
                  command=self.add_resource).grid(row=2, column=0, columnspan=2, pady=5)
        
        # System Status
        status_frame = ttk.LabelFrame(parent, text="Current System State", padding=10)
        status_frame.pack(fill='both', expand=True, pady=5)
        
        self.system_status_text = scrolledtext.ScrolledText(status_frame, height=10)
        self.system_status_text.pack(fill='both', expand=True)
        
    def setup_simulation_tab(self, parent):
        # Quick test buttons
        quick_frame = ttk.LabelFrame(parent, text="Quick Tests", padding=10)
        quick_frame.pack(fill='x', pady=5)
        
        ttk.Button(quick_frame, text="Test Deadlock Detection", 
                  command=self.test_deadlock_detection).pack(side='left', padx=5)
        ttk.Button(quick_frame, text="Test Vaccination", 
                  command=self.test_vaccination).pack(side='left', padx=5)
        
        # Resource Operations
        ops_frame = ttk.LabelFrame(parent, text="Resource Operations", padding=10)
        ops_frame.pack(fill='x', pady=5)
        
        ttk.Label(ops_frame, text="Process ID:").grid(row=0, column=0, padx=5)
        self.sim_process_entry = ttk.Entry(ops_frame)
        self.sim_process_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(ops_frame, text="Resource ID:").grid(row=0, column=2, padx=5)
        self.sim_resource_entry = ttk.Entry(ops_frame)
        self.sim_resource_entry.grid(row=0, column=3, padx=5)
        
        ttk.Button(ops_frame, text="Allocate Resource", 
                  command=self.allocate_resource).grid(row=1, column=0, columnspan=2, pady=5, padx=5)
        ttk.Button(ops_frame, text="Release Resource", 
                  command=self.release_resource).grid(row=1, column=2, columnspan=2, pady=5, padx=5)
        
        # Vaccination Control
        vaccine_frame = ttk.LabelFrame(parent, text="Deadlock Vaccination", padding=10)
        vaccine_frame.pack(fill='x', pady=5)
        
        ttk.Button(vaccine_frame, text="Check for Deadlock Risk", 
                  command=self.check_deadlock_risk).pack(pady=5)
        ttk.Button(vaccine_frame, text="Apply Vaccination", 
                  command=self.apply_vaccination).pack(pady=5)
        
        # Simulation Log
        log_frame = ttk.LabelFrame(parent, text="Simulation Log", padding=10)
        log_frame.pack(fill='both', expand=True, pady=5)
        
        self.simulation_log = scrolledtext.ScrolledText(log_frame, height=15)
        self.simulation_log.pack(fill='both', expand=True)
        
    def setup_analysis_tab(self, parent):
        analysis_frame = ttk.LabelFrame(parent, text="Vaccination Analysis", padding=10)
        analysis_frame.pack(fill='both', expand=True)
        
        self.analysis_text = scrolledtext.ScrolledText(analysis_frame, height=20)
        self.analysis_text.pack(fill='both', expand=True)
        
    def load_preset_scenario(self):
        """Load the selected preset scenario"""
        scenario_name = self.scenario_var.get()
        if scenario_name == "Select a scenario...":
            return
        
        scenario = self.presets[scenario_name]
        
        # Clear current system
        self.system_state = SystemState()
        self.vaccinator = DeadlockVaccinator(self.system_state)
        
        # Add resources
        for resource in scenario["resources"]:
            self.system_state.add_resource(resource["id"], resource["instances"])
        
        # Add processes  
        for process in scenario["processes"]:
            self.system_state.add_process(process["id"], process["needs"])
        
        self.log_message(f"📋 Loaded preset: {scenario_name}")
        self.log_message(f"   - Resources: {[f'R{r['id']}({r['instances']})' for r in scenario['resources']]}")
        self.log_message(f"   - Processes: {[f'P{p['id']}{p['needs']}' for p in scenario['processes']]}")
        
        self.update_system_status()
        self.scenario_var.set("Select a scenario...")  # Reset dropdown

    def quick_deadlock_setup(self):
        """Quickly set up the classic deadlock scenario and create the deadlock"""
        # Load the classic deadlock scenario
        self.scenario_var.set("Classic Deadlock (3 Processes)")
        self.load_preset_scenario()
        
        # Automatically create the deadlock
        self.log_message("🔨 Automatically creating deadlock...")
        
        # Allocate resources to create deadlock
        allocations = [
            (1, 1),  # P1 gets R1
            (2, 2),  # P2 gets R2
            (3, 3)   # P3 gets R3
        ]
        
        for pid, rid in allocations:
            if self.system_state.allocate_resource(pid, rid):
                self.log_message(f"  ✅ Allocated R{rid} to P{pid}")
            else:
                self.log_message(f"  ❌ Failed to allocate R{rid} to P{pid}")
        
        # Try to allocate the remaining resources (this will fail and create deadlock)
        deadlock_attempts = [
            (1, 2),  # P1 tries to get R2 (held by P2)
            (2, 3),  # P2 tries to get R3 (held by P3)
            (3, 1)   # P3 tries to get R1 (held by P1)
        ]
        
        for pid, rid in deadlock_attempts:
            success = self.system_state.allocate_resource(pid, rid)
            if not success:
                self.log_message(f"  ❌ P{pid} cannot get R{rid} (held by another process)")
        
        self.log_message("✅ Classic deadlock scenario created!")
        self.log_message("   Click 'Check for Deadlock Risk' to verify")
        
        self.update_system_status()

    def clear_system(self):
        """Clear the entire system"""
        self.system_state = SystemState()
        self.vaccinator = DeadlockVaccinator(self.system_state)
        self.log_message("🗑️  System cleared! All processes and resources removed.")
        self.update_system_status()
        self.update_analysis_tab()

    def test_deadlock_detection(self):
        """Quick test for deadlock detection"""
        self.log_message("🧪 Testing deadlock detection...")
        self.check_deadlock_risk()

    def test_vaccination(self):
        """Quick test for vaccination system"""
        self.log_message("🧪 Testing vaccination system...")
        self.check_deadlock_risk()
        self.apply_vaccination()
        
    def add_process(self):
        try:
            pid = int(self.process_id_entry.get())
            resources = [int(r.strip()) for r in self.process_resources_entry.get().split(',')]
            
            self.system_state.add_process(pid, resources)
            self.log_message(f"Added process P{pid} requiring resources: {resources}")
            self.update_system_status()
            
            # Clear entries
            self.process_id_entry.delete(0, tk.END)
            self.process_resources_entry.delete(0, tk.END)
            
        except ValueError:
            messagebox.showerror("Error", "Invalid input for process")
            
    def add_resource(self):
        try:
            rid = int(self.resource_id_entry.get())
            instances = int(self.resource_instances_entry.get())
            
            self.system_state.add_resource(rid, instances)
            self.log_message(f"Added resource R{rid} with {instances} instances")
            self.update_system_status()
            
            # Clear entries
            self.resource_id_entry.delete(0, tk.END)
            self.resource_instances_entry.delete(0, tk.END)
            
        except ValueError:
            messagebox.showerror("Error", "Invalid input for resource")
            
    def allocate_resource(self):
        try:
            pid = int(self.sim_process_entry.get())
            rid = int(self.sim_resource_entry.get())
            
            if self.system_state.allocate_resource(pid, rid):
                self.log_message(f"✅ Allocated R{rid} to P{pid}")
            else:
                self.log_message(f"❌ Failed to allocate R{rid} to P{pid}")
                
            self.update_system_status()
            
        except ValueError:
            messagebox.showerror("Error", "Invalid process or resource ID")
            
    def release_resource(self):
        try:
            pid = int(self.sim_process_entry.get())
            rid = int(self.sim_resource_entry.get())
            
            if self.system_state.release_resource(pid, rid):
                self.log_message(f"✅ Released R{rid} from P{pid}")
            else:
                self.log_message(f"❌ Failed to release R{rid} from P{pid}")
                
            self.update_system_status()
            
        except ValueError:
            messagebox.showerror("Error", "Invalid process or resource ID")
            
    def check_deadlock_risk(self):
        from simulator.graphs import GlobalResourceGraph
        grg = GlobalResourceGraph(self.system_state)
        risk_detected = grg.check_deadlock_risk()
        
        if risk_detected:
            self.log_message("🚨 DEADLOCK RISK DETECTED! System may enter deadlock state.")
            messagebox.showwarning("Deadlock Risk", "Potential deadlock detected! Apply vaccination.")
        else:
            self.log_message("✅ No deadlock risk detected. System is safe.")
            
    def apply_vaccination(self):
        risk_detected, rules = self.vaccinator.analyze_and_vaccinate()
        
        if risk_detected:
            self.log_message("💉 Applying deadlock vaccination rules...")
            for rule in rules:
                self.log_message(f"  - {rule['description']}")
            messagebox.showinfo("Vaccination Applied", 
                              f"Applied {len(rules)} rules to prevent deadlock")
            self.update_analysis_tab()
        else:
            self.log_message("✅ No vaccination needed - system is safe")
            
    def update_system_status(self):
        self.system_status_text.delete(1.0, tk.END)
        
        self.system_status_text.insert(tk.END, "=== PROCESSES ===\n")
        for pid, process in self.system_state.processes.items():
            self.system_status_text.insert(tk.END, f"{process}\n")
            
        self.system_status_text.insert(tk.END, "\n=== RESOURCES ===\n")
        for rid, resource in self.system_state.resources.items():
            self.system_status_text.insert(tk.END, f"{resource}\n")
            
    def update_analysis_tab(self):
        self.analysis_text.delete(1.0, tk.END)
        
        status = self.vaccinator.get_vaccination_status()
        self.analysis_text.insert(tk.END, "=== VACCINATION STATUS ===\n")
        self.analysis_text.insert(tk.END, f"Protected: {'Yes' if status['protected'] else 'No'}\n")
        self.analysis_text.insert(tk.END, f"Rules Applied: {status['total_rules']}\n\n")
        
        self.analysis_text.insert(tk.END, "=== APPLIED RULES ===\n")
        for i, rule in enumerate(status['rules_applied'], 1):
            self.analysis_text.insert(tk.END, f"{i}. {rule['description']}\n")
            
    def log_message(self, message):
        self.simulation_log.insert(tk.END, f"{message}\n")
        self.simulation_log.see(tk.END)
        
    def run(self):
        self.update_system_status()
        self.root.mainloop()
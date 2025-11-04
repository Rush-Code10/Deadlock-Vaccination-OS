# Deadlock Vaccination Simulator

A sophisticated deadlock prevention system that uses predictive analysis and targeted "vaccination" rules to prevent deadlocks before they occur.

## Overview

Traditional deadlock prevention methods often impose global restrictions that limit system performance. This project introduces a **vaccination approach** that:

- **Predicts** deadlock risks through static analysis
- **Applies minimal rules** only to risky processes
- **Maintains high concurrency** when safe
- **"Immunizes"** the system against specific deadlock patterns

## Features

- **Process-Resource Graph (PRG) Analysis** - Predictive insight into resource needs
- **Global Resource Graph (GRG) Monitoring** - Real-time system state tracking
- **Cycle Detection Algorithm** - Identifies potential deadlock patterns
- **Smart Vaccination Rules** - Targeted, minimal-intervention prevention
- **Interactive Tkinter GUI** - Visual simulation and testing
- **Preset Scenarios** - Quick testing of common deadlock patterns

## Installation

### Prerequisites
- Python 3.8 or higher
- Tkinter (usually included with Python)

### Setup
```bash
# Clone or download the project
git clone <repository-url>
cd deadlock_vaccination

# Run the simulator
python main.py
```

## How to Use

### Quick Start
1. **Launch the application**: `python main.py`
2. **Go to System Setup tab**
3. **Select a preset scenario** (e.g., "Classic Deadlock")
4. **Click "Load Scenario"**
5. **Click "Quick Deadlock Setup"** to automatically create the deadlock
6. **Go to Simulation tab**
7. **Click "Check for Deadlock Risk"** to see detection in action
8. **Click "Apply Vaccination"** to see prevention rules

### Manual Testing
1. **Add Resources**: Specify resource IDs and instance counts
2. **Add Processes**: Define processes and their resource requirements
3. **Simulate Operations**: Allocate and release resources
4. **Monitor System**: Watch real-time state changes
5. **Apply Vaccination**: Let the system prevent deadlocks proactively

## Sample Scenarios

### Classic Deadlock (Dining Philosophers)
```
Processes: P1[1,2], P2[2,3], P3[3,1]
Resources: R1(1), R2(1), R3(1)
Deadlock: P1→R2→P2→R3→P3→R1→P1
```

### Two-Process Deadlock
```
Processes: P1[1,2], P2[2,1]
Resources: R1(1), R2(1)
Deadlock: P1→R2→P2→R1→P1
```

### Safe System
```
Processes: P1[1], P2[2], P3[1,2]
Resources: R1(2), R2(2)
Result: No deadlock possible
```

## How It Works

### Detection Phase
1. **Build Process Resource Graph (PRG)** - Static analysis of resource requirements
2. **Build Global Resource Graph (GRG)** - Dynamic system state monitoring
3. **Cycle Detection** - Identify circular wait patterns using DFS algorithm

### Vaccination Phase
4. **Risk Analysis** - Determine which processes/resources are involved
5. **Rule Generation** - Create minimal prevention rules:
   - **Resource Ordering** - Enforce acquisition sequences
   - **Pre-allocation** - Reserve critical resources
   - **Concurrency Limits** - Control simultaneous access
6. **Rule Application** - Apply targeted protection without global restrictions

### Technical Architecture
```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Process       │    │   Global         │    │   Deadlock      │
│   Resource      │───▶│   Resource       │───▶│   Vaccinator    │
│   Graph (PRG)   │    │   Graph (GRG)    │    │                 │
└─────────────────┘    └──────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                          ┌─────────────┐
                          │   Cycle     │
                          │  Detection  │
                          └─────────────┘
```

## Project Structure

```
deadlock_vaccination/
├── main.py                 # Application entry point
├── simulator/
│   ├── core.py            # Process, Resource, SystemState classes
│   ├── graphs.py          # PRG, GRG, and cycle detection
│   └── vaccinator.py      # Vaccination rule generation and application
├── ui/
│   └── interface.py       # Tkinter GUI implementation
└── utils/
    └── helpers.py         # Utility functions
```

## Key Components

### Core Classes
- **`Process`**: Represents system processes with resource requirements
- **`Resource`**: Manages resource instances and allocations
- **`SystemState`**: Tracks overall system state and operations

### Graph Analysis
- **`ProcessResourceGraph`**: Models process-resource relationships
- **`GlobalResourceGraph`**: Combines PRG with current allocations
- **Cycle Detection**: Uses DFS to find circular waits

### Vaccination Engine
- **`DeadlockVaccinator`**: Analyzes risks and generates prevention rules
- **Rule Types**: Ordering constraints, pre-allocation, concurrency limits

## GUI Features

- **System Setup Tab**: Process/resource management and preset scenarios
- **Simulation Tab**: Real-time operations and vaccination controls
- **Analysis Tab**: Rule application history and system protection status
- **Visual Feedback**: Color-coded success/failure indicators
- **Detailed Logging**: Step-by-step operation tracking

## Algorithm Details

### Cycle Detection
```python
def detect_cycles(self):
    # Build adjacency list from graph edges
    # Perform DFS with recursion stack tracking
    # Return True if any node is revisited in the same DFS path
```

### Vaccination Rule Generation
```python
def generate_vaccination_rules(self, grg):
    # 1. Resource ordering based on sorted resource IDs
    # 2. Pre-allocation for high-risk processes  
    # 3. Concurrency limits for critical sections
```

## Performance Benefits

| Metric | Traditional Approach | Vaccination Approach |
|--------|---------------------|---------------------|
| **Overhead** | Constant restrictions | Only when needed |
| **Concurrency** | Limited by global rules | Maximized when safe |
| **Detection** | Reactive (after deadlock) | Predictive (before deadlock) |
| **Flexibility** | One-size-fits-all | Customized per scenario |

## Future Enhancements

- [ ] **Machine Learning** - Pattern recognition for deadlock prediction
- [ ] **Distributed Systems** - Multi-node deadlock prevention
- [ ] **Performance Metrics** - Quantitative analysis of vaccination effectiveness
- [ ] **Visual Graph Display** - Real-time graph visualization
- [ ] **Advanced Scenarios** - More complex deadlock patterns

## Contributing

We welcome contributions! Please feel free to submit pull requests or open issues for:
- New deadlock scenarios
- Algorithm improvements
- UI enhancements
- Documentation updates

## License

This project is open source and available under the [MIT License](LICENSE).

## Educational Value

This simulator is perfect for:
- **Operating Systems courses** - Deadlock prevention techniques
- **Distributed Systems studies** - Resource management patterns
- **Algorithm design** - Graph theory applications
- **System design** - Concurrency control strategies

---

**Experience intelligent deadlock prevention!** Start the simulator and watch how targeted vaccination outperforms traditional brute-force approaches.
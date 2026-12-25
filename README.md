# Contiguous Memory Allocation Simulator

## 1. Project Description
This project simulates contiguous memory allocation techniques in Operating Systems. It demonstrates how processes are assigned to available memory blocks using three allocation algorithms.

## 2. Algorithms Implemented

### First Fit
Allocates a process to the first available memory block that is large enough.

### Best Fit
Allocates a process to the smallest available memory block that can accommodate it.

### Worst Fit
Allocates a process to the largest available memory block that can accommodate it.

## 3. Technologies Used
- Python 3
- JSON for input data
- Matplotlib for graphical visualization
- Unittest for testing

## 4. Input Data
The program reads memory block sizes and process sizes from `sample_input.json`.

Example:
```json
{
    "memory_blocks": [100, 500, 200, 300, 600],
    "processes": [212, 417, 112, 426]
}
```

## 5. How to Run the Program

Install Matplotlib:

```bash
python -m pip install matplotlib
```

Run the program:

```bash
python memory_allocation.py
```

## 6. Testing

Run the unit tests using:

```bash
python -m unittest test_memory_allocation.py -v
```

The tests cover First Fit, Best Fit, Worst Fit, exact-fit allocation and processes that are too large for available memory.

## 7. Output
The program displays:
- Process allocation details.
- Remaining memory in each block.
- Number of allocated and unallocated processes.
- A comparison table of the three algorithms.
- A graphical comparison chart.

## 8. Conclusion
The simulator demonstrates how First Fit, Best Fit and Worst Fit allocate memory differently. Their performance depends on the sizes of available memory blocks and incoming processes.
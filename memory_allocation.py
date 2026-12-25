
# OPERATING SYSTEMS GROUP PROJECT
# OPTION 4: PROCESSES AND MEMORY
# MEMBER 2: CONTIGUOUS MEMORY ALLOCATION
# Algorithms: First Fit, Best Fit and Worst Fit

import json
import matplotlib.pyplot as plt


# FIRST FIT ALGORITHM
def first_fit(blocks, processes):
    memory = blocks.copy()
    allocation = [-1] * len(processes)

    for i, process in enumerate(processes):
        for j in range(len(memory)):
            if memory[j] >= process:
                allocation[i] = j
                memory[j] -= process
                break

    return allocation, memory


# BEST FIT ALGORITHM
def best_fit(blocks, processes):
    memory = blocks.copy()
    allocation = [-1] * len(processes)

    for i, process in enumerate(processes):
        suitable = [
            j for j in range(len(memory))
            if memory[j] >= process
        ]

        if suitable:
            best = min(suitable, key=lambda j: memory[j])
            allocation[i] = best
            memory[best] -= process

    return allocation, memory


# WORST FIT ALGORITHM
def worst_fit(blocks, processes):
    memory = blocks.copy()
    allocation = [-1] * len(processes)

    for i, process in enumerate(processes):
        suitable = [
            j for j in range(len(memory))
            if memory[j] >= process
        ]

        if suitable:
            worst = max(suitable, key=lambda j: memory[j])
            allocation[i] = worst
            memory[worst] -= process

    return allocation, memory


# DISPLAY RESULTS
def display_results(name, blocks, processes, result):
    allocation, remaining = result

    allocated = sum(1 for x in allocation if x != -1)
    failed = len(processes) - allocated

    print("\n" + "=" * 55)
    print(name)
    print("=" * 55)

    print(f"{'Process':<12}{'Size (MB)':<15}{'Memory Block'}")

    for i, process in enumerate(processes):
        if allocation[i] == -1:
            block = "Not allocated"
        else:
            block = f"Block {allocation[i] + 1}"

        print(f"P{i+1:<11}{process:<15}{block}")

    print("\nRemaining memory:")
    for i, size in enumerate(remaining):
        print(f"Block {i+1}: {size} MB")

    print("\nPerformance Summary")
    print("Processes allocated:", allocated)
    print("Processes not allocated:", failed)
    print("Total free memory:", sum(remaining), "MB")

    return allocated, failed, sum(remaining), remaining


# COMPARISON TABLE
def comparison_table(results):
    print("\n\n")
    print("=" * 75)
    print("COMPARISON OF MEMORY ALLOCATION ALGORITHMS")
    print("=" * 75)

    print(f"{'Algorithm':<15}{'Allocated':<15}{'Failed':<12}{'Free Memory'}")

    for name, data in results.items():
        allocated, failed, free, remaining = data
        print(f"{name:<15}{allocated:<15}{failed:<12}{free} MB")

    print("=" * 75)


# VISUAL DISPLAY
def show_chart(results):
    names = list(results.keys())
    free_memory = [data[2] for data in results.values()]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(names, free_memory)

    plt.title("Comparison of Memory Allocation Algorithms")
    plt.xlabel("Allocation Algorithm")
    plt.ylabel("Remaining Free Memory (MB)")

    for bar, value in zip(bars, free_memory):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            str(value) + " MB",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()
    plt.savefig("memory_comparison.png")
    plt.show()


# MAIN PROGRAM
def main():

    print("=" * 55)
    print("CONTIGUOUS MEMORY ALLOCATION SIMULATOR")
    print("OPERATING SYSTEMS GROUP PROJECT")
    print("=" * 55)

    # Read memory blocks and processes from JSON file
    try:
        with open("sample_input.json", "r") as file:
            data = json.load(file)

        blocks = data["memory_blocks"]
        processes = data["processes"]

    except FileNotFoundError:
        print("Error: sample_input.json was not found.")
        return

    except (json.JSONDecodeError, KeyError, TypeError):
        print("Error: Check the format of sample_input.json.")
        return

    if (not isinstance(blocks, list) or
            not isinstance(processes, list) or
            not blocks or not processes or
            any(type(x) is not int or x <= 0 for x in blocks + processes)):
        print("Error: Enter positive whole-number memory sizes.")
        return

    print("\nMemory Blocks:", blocks)
    print("Process Sizes:", processes)

    results = {}

    results["First Fit"] = display_results(
        "FIRST FIT", blocks, processes,
        first_fit(blocks, processes)
    )

    results["Best Fit"] = display_results(
        "BEST FIT", blocks, processes,
        best_fit(blocks, processes)
    )

    results["Worst Fit"] = display_results(
        "WORST FIT", blocks, processes,
        worst_fit(blocks, processes)
    )

    comparison_table(results)

    print("\nGenerating comparison chart...")

    try:
        show_chart(results)
        print("Chart saved as memory_comparison.png")
    except Exception as error:
        print("Chart could not be displayed:", error)


if __name__ == "__main__":
    main()

from solve import solve
from plot import plot_all

def main():
    print("=" * 50)
    print("   VPP Economic Dispatch Optimizer")
    print("=" * 50)

    results = solve()

    if results:
        print("\nGenerating plots...")
        plot_all(results)
        print("\nDone. Check vpp_results.png in this folder.")
    else:
        print("\nOptimization failed. Check your constraints in model.py.")

if __name__ == "__main__":
    main()

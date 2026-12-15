import sys
import importlib


if __name__ == "__main__":
    missing = []
    modules = {}
    installed = {}

    descriptions = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
        "matplotlib": "Visualization ready",
    }

    for name in ["pandas", "numpy", "matplotlib"]:
        try:
            module = importlib.import_module(name)
            modules[name] = module
            installed[name] = module.__version__
            print(f"[OK] {name} {module.__version__} - {descriptions[name]}")
        except ImportError:
            print(f"[MISSING] {name}")
            missing.append(name)

    if missing:
        print("Install with pip: pip install -r requirements.txt")
        print("Or with Poetry: poetry install")
        sys.exit(1)

    def compare_versions(installed: dict[str, str],
                         required: dict[str, str]) -> None:
        print("\nComparing versions:")
        for name, wanted in required.items():
            found = installed[name]
            if found == wanted:
                print(f"[OK] {name}: {found}")
            else:
                print(f"[DIFFERENT] {name}: "
                      f"required {wanted}, installed {found}")

    compare_versions(installed, {
        "pandas": "3.1.2",
        "numpy": "2.5.5",
        "matplotlib": "3.11.2",
    })

    pd = modules["pandas"]
    np = modules["numpy"]
    plt = importlib.import_module("matplotlib.pyplot")
    rng = np.random.default_rng(42)

    data = {
        "Grades": rng.normal(50, 10, 1000),
        "Gpa": np.round(rng.normal(3, 1, 1000), 1)
    }

    df = pd.DataFrame(data)
    df["Age"] = rng.integers(18, 70, 1000)
    print(df)
    print(df.describe())

    plt.plot(df["Age"], df["Gpa"])
    plt.xlabel("Age")
    plt.ylabel("GPA")
    plt.savefig("matrix_analysis.png")
    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")
    plt.close()

    print("\n=== pip vs Poetry ===")
    print("pip:")
    print("dependencies listed in requirements.txt")
    print("install with: pip install -r requirements.txt")
    print("you create and activate the virtual env yourself")
    print("Poetry:")
    print("dependencies listed in pyproject.toml")
    print("exact versions locked in poetry.lock")
    print("install with: poetry install")
    print("creates and manages the virtual env for you")
    print("run with: poetry run python loading.py")

import sys
import importlib


if __name__ == "__main__":

    missing = []

    for name in ["pandas", "numpy", "matplotlib"]:
        try:
            np = importlib.import_module("numpy")
            pd = importlib.import_module("pandas")
            plt = importlib.import_module("matplotlib.pyplot")
            matplot = importlib.import_module("matplotlib")

        except ImportError:
            print(f"[MISSING] {name}")
            missing.append(name)

    if missing:
        print("Install with pip: pip install -r requirements.txt")
        print("Or with Poetry: poetry install")
        sys.exit(1)
    if ("pandas" not in missing):
        print(f"[OK] pandas {pd.__version__} - Data manipulation ready")
    if ("numpy" not in missing):
        print(f"[OK] numpy {np.__version__} - Numerical computation ready")
    if ("matplotlib" not in missing):
        print(f"[OK] matplotlib {matplot.__version__} - Visualization ready\n")
    rng = np.random.default_rng(42)

    data = {
        "Grades": rng.normal(50, 10, 100),
        "Gpa": np.round(rng.normal(3, 1, 100), 1)
    }

    df = pd.DataFrame(data)
    df["Age"] = rng.integers(18, 70, 100)
    print(df)

    plt.plot(df["Age"], df["Gpa"])
    plt.xlabel("Age")
    plt.ylabel("GPA")
    plt.savefig("matrix_analysis.png")
    plt.close()

    print("Results saved to: matrix_analysis.png")

    print("***[difference between pip and Poetry dependency management]***\n")
    print("pip is a simple package manager how to it works ")
    print("pip can read from files that contain dependencies ")
    print("by the command pip install -r [file_name.txt]")
    print("it install all packages with their versions\n")

    print("poetry is more advanced it gives you more options to save ")
    print("your packages versions through the lock file and creates ")
    print("for you a number of files like Readme.md,"
          " test, src, pyproject.toml")

    print("it creates for you a VE(Virtual Environment)")
    print("it dependencies exit in a list inside the pyproject.toml file")
    print("the file is written in the toml f"
          "ormat [Tom's Obvious Minimal Language]")

    print("it also contains sections for the project properties such as")
    print("name, version, author etc")

    print("to use it creates a toml file using [poetry init]")
    print("then after configring the info like dependencies")
    print("write [poetry install] this will creates"
          "the VE and insatll the packages")
    print("simple put its more advanced")

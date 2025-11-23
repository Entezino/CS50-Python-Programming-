def main():
    greeting = input("Greeting: ")
    print(f"${value(greeting)}")

def value(greeting: str) -> int:
    g = greeting.strip().lower()
    if g.startswith("hello"):
        return 0
    if g.startswith("h"):
        return 20
    return 100

if __name__ == "__main__":
    main()

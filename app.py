import os
import platform
import sys


def greet_user(name: str) -> str:
  return f"Hello, {name}! Python {platform.python_version()} is running on GitHub."


def main():
  # Pull the GitHub actor's username if running inside GitHub Actions
  actor = os.getenv("GITHUB_ACTOR", "Developer")
  print(greet_user(actor))

  # Simple check that exits with an error code if something fails
  expected = 4
  actual = 2 + 2
  if actual != expected:
    print(f"Error: Expected {expected}, got {actual}", file=sys.stderr)
    sys.exit(1)

  print("All checks passed successfully!")


if __name__ == "__main__":
  main()

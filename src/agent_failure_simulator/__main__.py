from .core import Step, run_scenario
def main():
    print(run_scenario([Step("retrieval", 1, 2), Step("model", 3, 1, "template")]))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

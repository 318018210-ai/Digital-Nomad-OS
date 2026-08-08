import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from runtime.router import Router


def main():

    print("MAIN START")

    router = Router()

    result = router.dispatch({
        "agent": "core",
        "task": "Build Digital Nomad AI system",
        "context": {
            "source": "cli"
        }
    })

    print(result)


if __name__ == "__main__":
    main()
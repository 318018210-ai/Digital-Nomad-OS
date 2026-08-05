from runtime.router import Router


def main():
    router = Router()

    result = router.dispatch(
        "Build Digital Nomad AI system"
    )

    print(result)


if __name__ == "__main__":
    main()
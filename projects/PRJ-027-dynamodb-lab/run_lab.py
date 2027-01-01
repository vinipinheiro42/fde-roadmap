from store import put_once


def main() -> None:
    first = put_once("DSP-001", "aberta")
    second = put_once("DSP-001", "fechada")
    if first != "aberta" or second != "aberta":
        raise SystemExit(f"inesperado: {first} {second}")
    print("dynamodb_lab_ok", second)


if __name__ == "__main__":
    main()

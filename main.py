ENTRY = "Bitcoin grinds higher next: momentum is holding above the week's range, so I expect a push toward the recent high before any pullback — invalid if it closes back below the range low."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

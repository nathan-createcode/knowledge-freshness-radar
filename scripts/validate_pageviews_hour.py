import argparse
import gzip

ENGLISH_WIKIPEDIA_DOMAINS = ("en", "en.m")
EXPECTED_FIELD_COUNT = 4
MAX_DIFFERENCE_PERCENT = 0.1


def sum_views(file_path, domain_codes):
    totals = {domain_code: 0 for domain_code in domain_codes}
    malformed_count = 0

    with gzip.open(
        file_path, "rt", encoding="utf-8", errors="replace", newline="\n"
    ) as lines:
        for line in lines:
            fields = line.rstrip("\n").split(" ")
            domain_code = fields[0]

            if domain_code not in totals:
                continue

            if len(fields) != EXPECTED_FIELD_COUNT or not fields[2].isdecimal():
                malformed_count += 1
                print(f"Malformed line: {line!r}")
                continue

            totals[domain_code] += int(fields[2])

    return totals, malformed_count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file_path")
    parser.add_argument("api_views", type=int)
    args = parser.parse_args()

    if args.api_views <= 0:
        parser.error("api_views must be greater than 0")

    totals, malformed_count = sum_views(args.file_path, ENGLISH_WIKIPEDIA_DOMAINS)
    grand_total = sum(totals.values())
    difference_percent = abs(grand_total - args.api_views) / args.api_views * 100
    result = "PASS" if difference_percent <= MAX_DIFFERENCE_PERCENT else "FAIL"

    for domain_code, total in totals.items():
        print(f"{domain_code}: {total}")

    print(f"Grand total: {grand_total}")
    print(f"Malformed lines: {malformed_count}")
    print(f"Difference: {difference_percent:.4f}%")
    print(result)


if __name__ == "__main__":
    main()
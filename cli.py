import argparse

from matcher import write_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze JD and resume match.")
    parser.add_argument("--jd", default="samples/sample_jd.txt")
    parser.add_argument("--resume", default="samples/sample_resume.txt")
    parser.add_argument("--output", default="outputs/match_report.md")
    args = parser.parse_args()
    write_report(args.jd, args.resume, args.output)
    print(f"Report written to {args.output}")


if __name__ == "__main__":
    main()

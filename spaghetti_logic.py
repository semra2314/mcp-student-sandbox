def calculate_totals(data, tax_rate=0.15):
    """Return price totals with tax applied."""
    return [round(d * (1 + tax_rate), 2) for d in data]


def format_totals(totals):
    """Format total values for display."""
    return [f"Total: {val:.2f}" for val in totals]


def log_totals(totals, filename="log.txt"):
    """Append totals to a log file."""
    with open(filename, "a", encoding="utf-8") as f:
        f.write(str(totals) + "\n")


def process_data(data, tax_rate=0.15):
    """Process raw data end-to-end and return totals."""
    totals = calculate_totals(data, tax_rate)
    for line in format_totals(totals):
        print(line)
    log_totals(totals)
    return totals


if __name__ == "__main__":
    # Example usage
    data = [100, 200, 50]
    process_data(data)

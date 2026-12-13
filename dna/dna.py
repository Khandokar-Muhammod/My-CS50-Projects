import csv
import sys


def main():
    # Check for command-line usage
    if len(sys.argv) != 3:
        sys.exit("Usage: python dna.py data.csv sequence.txt")

    # Read database file into a variable
    database = []
    with open(sys.argv[1], "r") as database_file:
        reader = csv.DictReader(database_file)
        for row in reader:
            database.append(row)

    # Read DNA sequence file into a variable
    with open(sys.argv[2], "r") as sequence_file:
        sequence = sequence_file.read()

    # Find longest match of each STR in DNA sequence
    str_counts = {}
    # Get the list of STRs from the dictionary keys (excluding 'name')
    subsequences = list(database[0].keys())[1:]
    for subsequence in subsequences:
        str_counts[subsequence] = longest_match(sequence, subsequence)

    # Check database for matching profiles
    for person in database:
        match = True
        for subsequence in subsequences:
            if int(person[subsequence]) != str_counts[subsequence]:
                match = False
                break

        if match:
            print(person["name"])  # FIXED: Changed () to []
            return

    print("No match")


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    for i in range(sequence_length):
        count = 0
        while True:
            start = i + count * subsequence_length
            end = start + subsequence_length
            if sequence[start:end] == subsequence:
                count += 1
            else:
                break
        longest_run = max(longest_run, count)

    return longest_run


if __name__ == "__main__":
    main()


import pandas as pd

# Load the book data
books = pd.read_csv("data/books.csv")

# Total number of books
total_books = len(books)

# Average page count
average_pages = books["pages"].mean()

# Count books by reading status
status_counts = books["status"].value_counts()

# Find the most frequently listed authors
author_counts = books["author"].value_counts()

# Display the results
print("READING NOOK INSIGHTS")
print("---------------------")

print(f"Total books: {total_books}")
print(f"Average pages: {average_pages:.1f}")

print("\nBooks by reading status:")
print(status_counts)

print("\nMost frequently listed authors:")
print(author_counts.head(5))


import os
import matplotlib.pyplot as plt

# Create a folder for our charts
os.makedirs("charts", exist_ok=True)


# Chart 1: Books by reading status
plt.figure(figsize=(8, 5))
ax = status_counts.plot(kind="bar")

plt.title("Books by Reading Status")
plt.xlabel("Reading Status")
plt.ylabel("Number of Books")
plt.xticks(rotation=0)
plt.yticks(range(0, int(status_counts.max()) + 2))

for bar in ax.patches:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.1,
        int(bar.get_height()),
        ha="center"
    )

plt.tight_layout()
plt.savefig("charts/books_by_status.png")
plt.close()


# Chart 2: Top five authors
top_authors = author_counts.head(5)

plt.figure(figsize=(8, 5))
ax = top_authors.plot(kind="bar")

plt.title("Top Five Authors in the Collection")
plt.xlabel("Author")
plt.ylabel("Number of Books")
plt.xticks(rotation=30, ha="right")
plt.yticks(range(0, int(top_authors.max()) + 2))

for bar in ax.patches:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.1,
        int(bar.get_height()),
        ha="center"
    )

plt.tight_layout()
plt.savefig("charts/top_authors.png")
plt.close()

print("\nCharts successfully saved in the charts folder!")

# Generate a written analysis report

most_common_count = author_counts.max()
most_common_authors = author_counts[
    author_counts == most_common_count
].index.tolist()

report = []

report.append("READING NOOK INSIGHTS REPORT")
report.append("=" * 35)
report.append("")

report.append(f"Total books analyzed: {total_books}")
report.append(f"Average book length: {average_pages:.1f} pages")
report.append("")

report.append("BOOKS BY READING STATUS")
report.append("-" * 25)

for status, count in status_counts.items():
    report.append(f"{status}: {count}")

report.append("")
report.append("MOST FREQUENTLY LISTED AUTHORS")
report.append("-" * 30)

for author, count in author_counts.head(5).items():
    book_word = "book" if count == 1 else "books"
    report.append(f"{author}: {count} {book_word}")

report.append("")
report.append("COLLECTION HIGHLIGHTS")
report.append("-" * 22)
report.append(
    f"Most frequently listed author(s): "
    f"{', '.join(most_common_authors)}"
)
report.append(
    f"Each appears {most_common_count} times."
)

# Save the report
with open("reading_report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

print("\nWritten report successfully created!")


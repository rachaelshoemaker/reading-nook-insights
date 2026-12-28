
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

Add initial book collection analysis

import pandas as pd

# Read genres
genres = []

with open("u.genre", "r") as file:
    for line in file:
        if "|" in line:
            genres.append(line.split("|")[0])

print("=" * 50)
print("MOVIE RECOMMENDATION SYSTEM")
print("=" * 50)

print("\nAvailable Genres:")
print(", ".join(genres))

# Read movie data
movies = pd.read_csv(
    "u.item",
    sep="|",
    encoding="latin-1",
    header=None
)

movie_names = movies[1].tolist()

print("\nTotal Movies:", len(movie_names))

print("\nFirst 10 Movies:")
for i in range(10):
    print(f"{i+1}. {movie_names[i]}")

while True:
    search = input("\nEnter movie name: ")

    results = []

    for movie in movie_names:
        if search.lower() in movie.lower():
            results.append(movie)

    if results:
        print("\nRecommended Movies:")
        for movie in results[:5]:
            print("-", movie)
    else:
        print("\nMovie not found!")

    again = input("\nSearch another movie? (y/n): ")

    if again.lower() != "y":
        print("\nThank you for using Movie Recommendation System!")
        break
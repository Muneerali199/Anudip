class Movie:
    def __init__(self, movie_id, title, genre, year):
        self.movie_id = movie_id
        self.title = title
        self.genre = genre
        self.year = year
        self.ratings = []

    def add_rating(self, rating):
        if 1 <= rating <= 5:
            self.ratings.append(rating)
            return True
        return False

    def average_rating(self):
        return sum(self.ratings) / len(self.ratings) if self.ratings else 0

    def get_num_ratings(self):
        return len(self.ratings)


class MovieRatingSystem:
    def __init__(self):
        self.movies = {}

    def add_movie(self, movie_id, title, genre, year):
        self.movies[movie_id] = Movie(movie_id, title, genre, year)
        print(f"Movie '{title}' added!")

    def rate_movie(self, movie_id, rating):
        if movie_id in self.movies:
            if self.movies[movie_id].add_rating(rating):
                print(f"Rating {rating} added to '{self.movies[movie_id].title}'!")
            else:
                print("Rating must be between 1 and 5!")
        else:
            print("Movie not found!")

    def show_movie_details(self, movie_id):
        if movie_id in self.movies:
            m = self.movies[movie_id]
            print(f"\n--- Movie Details ---")
            print(f"ID: {m.movie_id}")
            print(f"Title: {m.title}")
            print(f"Genre: {m.genre}")
            print(f"Year: {m.year}")
            print(f"Number of Ratings: {m.get_num_ratings()}")
            if m.ratings:
                print(f"Average Rating: {m.average_rating():.2f}/5.0")
                print(f"Rating Distribution: {m.ratings}")
            else:
                print("No ratings yet!")
        else:
            print("Movie not found!")

    def show_all_movies(self):
        print(f"\n{'ID':<6} {'Title':<25} {'Genre':<15} {'Year':<6} {'Avg Rating':<12} {'Ratings':<10}")
        print("-" * 80)
        for m in self.movies.values():
            avg = f"{m.average_rating():.2f}" if m.ratings else "N/A"
            print(f"{m.movie_id:<6} {m.title:<25} {m.genre:<15} {m.year:<6} {avg:<12} {m.get_num_ratings():<10}")

    def show_top_rated(self):
        rated_movies = [m for m in self.movies.values() if m.ratings]
        if rated_movies:
            top = max(rated_movies, key=lambda m: m.average_rating())
            print(f"\nTop Rated Movie: {top.title} ({top.average_rating():.2f}/5.0)")
        else:
            print("No rated movies yet!")

    def show_by_genre(self, genre):
        results = [m for m in self.movies.values() if m.genre.lower() == genre.lower()]
        if results:
            print(f"\n--- Movies in {genre} ---")
            for m in results:
                avg = f"{m.average_rating():.2f}" if m.ratings else "N/A"
                print(f"{m.title}: {avg}")
        else:
            print("No movies found in this genre!")

    def show_highest_rated_by_genre(self):
        genres = set(m.genre for m in self.movies.values())
        print("\n--- Highest Rated by Genre ---")
        for genre in genres:
            movies_in_genre = [m for m in self.movies.values() if m.genre == genre and m.ratings]
            if movies_in_genre:
                top = max(movies_in_genre, key=lambda m: m.average_rating())
                print(f"{genre}: {top.title} ({top.average_rating():.2f})")

    def run(self):
        while True:
            print("\n=== Movie Rating System ===")
            print("1. Add Movie")
            print("2. Rate Movie")
            print("3. View Movie Details")
            print("4. View All Movies")
            print("5. Show Top Rated")
            print("6. Filter by Genre")
            print("7. Highest by Genre")
            print("8. Exit")
            
            choice = input("Enter choice: ")
            
            if choice == '1':
                mid = input("Movie ID: ")
                title = input("Title: ")
                genre = input("Genre: ")
                try:
                    year = int(input("Year: "))
                    self.add_movie(mid, title, genre, year)
                except ValueError:
                    print("Invalid year!")
            elif choice == '2':
                mid = input("Movie ID: ")
                try:
                    rating = int(input("Rating (1-5): "))
                    self.rate_movie(mid, rating)
                except ValueError:
                    print("Invalid rating!")
            elif choice == '3':
                mid = input("Movie ID: ")
                self.show_movie_details(mid)
            elif choice == '4':
                self.show_all_movies()
            elif choice == '5':
                self.show_top_rated()
            elif choice == '6':
                genre = input("Enter genre: ")
                self.show_by_genre(genre)
            elif choice == '7':
                self.show_highest_rated_by_genre()
            elif choice == '8':
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    system = MovieRatingSystem()
    system.run()

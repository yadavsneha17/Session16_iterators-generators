#------Session 16 iterators & generator

# TASK 1
movies = ["Saiyaara", "War 2", "Coolie", "Housefull 5", "Maa"]
movie_iter = iter(movies)
print(next(movie_iter))
print(next(movie_iter))
print(next(movie_iter))
print(next(movie_iter))
print(next(movie_iter))

# TASK 2
songs = ["Kesariya", "Heeriye", "Apna Bana Le", "Tum Hi Ho", "Raataan Lambiyan", "Kesariya Remix"]
for i, song in enumerate(songs, start=1):
    print(f"{i}. {song}")


# TASK 3
foods = ["Pizza", "Burger", "Pasta", "Sandwich"]
prices = [250, 150, 200, 120]
for food, price in zip(foods, prices):
    print(f"{food} - ₹{price}")


# TASK 4
def insta_posts_generator(posts):
    for post in posts:
        yield post
posts = ["Trip to Goa", "Morning Coffee", "Workout Done"]
post_gen = insta_posts_generator(posts)
try:
    while True:
        print(next(post_gen))
except StopIteration:
    print("No more posts.")

# TASK 5
def cashback_generator(transactions):
    for amount in transactions:
        yield amount * 0.05
transactions = [500, 1000, 2000, 750]
for cashback in cashback_generator(transactions):
    print("Cashback: ₹", cashback)
from books_app.models import Author, Book, Genre

# Task2 

books = Book.objects.all()
for book in books:
    print("Title:", book.title)
    print("Author:", book.author.name)

    for genre in book.genres.all():
        print("Genre:", genre.name)

    print()

# პასუხი:
# ეს მიდგომა ნელია, რადგან თითოეული წიგნისთვის ავტორისა და ჟანრების მისაღებად დამატებითი მოთხოვნები სრულდება მონაცემთა ბაზაში.
# ბევრი წიგნის შემთხვევაში მოთხოვნების რაოდენობა იზრდება და კოდი ნელდება.ამ პრობლემას N+1 პრობლემა ეწოდება.


# Task3 

# select_related გამოიყენება ForeignKey კავშირისთვის,ანუ Book და Author მოდელებს შორის.
# prefetch_related გამოიყენება ManyToMany კავშირისთვის,ანუ Book და Genre მოდელებს შორის.
books = Book.objects.select_related("author").prefetch_related("genres")

for book in books:
    print("Title:", book.title)
    print("Author:", book.author.name)

    for genre in book.genres.all():
        print("Genre:", genre.name)

    print()


# პასუხი:
# select_related("author") ავტორის მონაცემებს წიგნებთან ერთად იღებს ერთი SQL მოთხოვნით.
#
# prefetch_related("genres") ჟანრებს ცალკე მოთხოვნით იღებს და შესაბამის წიგნებს უკავშირებს.
#
# შედეგად, ბაზასთან მოთხოვნების რაოდენობა მცირდება  და კოდი უფრო სწრაფად მუშაობს.




# Task4 

author = Author.objects.get(name="George Orwell")
books = author.books.all()
for book in books:
    print(book.title)


# პასუხი:
# related_name="books" საშუალებას გვაძლევს, Author მოდელიდან მივიღოთ მისი ყველა წიგნი.
# author.books.all() აბრუნებს ამ ავტორის ყველა წიგნს.
# ამისთვის არ ვიყენებთ:
# Book.objects.filter(author=author)
from django.shortcuts import render
from django.views import generic
from .models import Book, Author, BookInstance, Genre

def index(request):
    """View function for home page of site."""
    num_books = Book.objects.all().count()
    num_instances = BookInstance.objects.all().count()
    num_instances_available = BookInstance.objects.filter(status__exact='a').count()
    num_authors = Author.objects.count()

    context = {
        'num_books': num_books,
        'num_instances': num_instances,
        'num_instances_available': num_instances_available,
        'num_authors': num_authors,
    }

    return render(request, 'catalog/index.html', context=context)

class BookListView(generic.ListView):
    model = Book
    paginate_by = 10

    def get_queryset(self):
        queryset = Book.objects.all()
        
        # Search Filter
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                title__icontains=query
            ) | queryset.filter(
                author__first_name__icontains=query
            ) | queryset.filter(
                author__last_name__icontains=query
            )
            
        # Status Filter
        status = self.request.GET.get('status')
        if status == 'a':
            queryset = queryset.filter(bookinstance__status__exact='a').distinct()
            
        return queryset

class BookDetailView(generic.DetailView):
    model = Book

class AuthorListView(generic.ListView):
    model = Author
    paginate_by = 10

class AuthorDetailView(generic.DetailView):
    model = Author

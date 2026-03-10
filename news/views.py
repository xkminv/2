from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Post, Author
from .filters import PostFilter
from .forms import PostForm

class PostList(ListView):
    model = Post
    ordering = '-created_at'
    template_name = 'news_list.html'
    context_object_name = 'posts'
    paginate_by = 10

class PostSearch(ListView):
    model = Post
    template_name = 'search.html'
    context_object_name = 'posts'
    def get_queryset(self):
        queryset = super().get_queryset()
        self.filterset = PostFilter(self.request.GET, queryset)
        return self.filterset.qs
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filterset'] = self.filterset
        return context

class PostDetail(DetailView): model = Post; template_name = 'post_detail.html'; context_object_name = 'post'

class NewsCreate(LoginRequiredMixin, CreateView):
    model = Post; form_class = PostForm; template_name = 'post_edit.html'
    def form_valid(self, form):
        p = form.save(commit=False); p.post_type = 'NW'
        a, _ = Author.objects.get_or_create(user=self.request.user)
        p.author = a; return super().form_valid(form)

class ArticleCreate(LoginRequiredMixin, CreateView):
    model = Post; form_class = PostForm; template_name = 'post_edit.html'
    def form_valid(self, form):
        p = form.save(commit=False); p.post_type = 'AR'
        a, _ = Author.objects.get_or_create(user=self.request.user)
        p.author = a; return super().form_valid(form)

class PostUpdate(LoginRequiredMixin, UpdateView): model = Post; form_class = PostForm; template_name = 'post_edit.html'
class PostDelete(LoginRequiredMixin, DeleteView): model = Post; template_name = 'post_delete.html'; success_url = reverse_lazy('post_list')

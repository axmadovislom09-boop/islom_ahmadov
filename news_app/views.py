from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, UpdateView, DeleteView, CreateView

from .models import News, Category
from .forms import ContactForm


def news_list(request):
    # Faqat nashr etilganlarini filtrlaymiz
    news = News.published.all()
    return render(request, 'news/news_list.html', {'news': news})


def news_detail(request, id):
    # Nashr etilmagan xabarni detail sahifasini ko'rib bo'lmasligi kerak
    news = get_object_or_404(News, id=id, status=News.Status.PUBLISHED)
    context = {'news': news}
    return render(request, 'news/news_detail.html', context)


def HomePageView(request):
    # 'published' menejerini emas, hamma yangilikni olib ko'ramiz
    # Agar shunda yangilik chiqsa, demak muammo statusda bo'lgan
    all_news = News.objects.all().order_by('-publish_time')
    local_news = News.published.all().filter(category__name='Mahalliy')
    sport_news = News.published.all().filter(category__name='Sport')
    texno_news = News.published.all().filter(category__name='Texnologiyalar')
    xorij_news = News.published.filter(category__name='Xorij')

    categories = Category.objects.all()
    context = {
        'latest_news': all_news,  # 'news' emas, aynan 'latest_news' deb yuboring
        'categories': categories,
        'local_news': local_news,
        'sport_news': sport_news,
        'texno_news': texno_news,
        'xorij_news': xorij_news
    }
    return render(request, 'news/home.html', context)


def contactPageView(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            # Plain text o'rniga chiroyli xabar yoki redirect ishlatgan ma'qul
            return HttpResponse("<h2>Biz bilan bog'langaningiz uchun rahmat!</h2>")
    else:
        form = ContactForm()

    context = {
        'form': form,
    }
    return render(request, 'news/contact.html', context)


class SportNewsView(ListView):
    model = News
    template_name = 'news/sport.html'
    context_object_name = 'sport_yangiliklar'

    def get_queryset(self):
        news = self.model.published.all().filter(category__name='Sport')
        return news


class TechnologyNewsView(ListView):
    model = News
    template_name = 'news/texnologiyalar.html'
    context_object_name = 'texnologiya_yangiliklar'

    def get_queryset(self):
        news = self.model.published.all().filter(category__name='Texnologiyalar')
        return news


class ForeignNewsView(ListView):
    model = News
    template_name = 'news/xorij.html'
    context_object_name = 'xorij_yangiliklar'

    def get_queryset(self):
        news = self.model.published.all().filter(category__name='Xorij')
        return news


class LocalNewsView(ListView):
    model = News
    template_name = 'news/mahalliy.html'
    context_object_name = 'mahalliy_yangiliklar'

    def get_queryset(self):
        news = self.model.published.all().filter(category__name='Mahalliy')
        return news


class NewsUpdateView(UpdateView):
    model = News
    fields = ['title', 'body', 'image', 'category', 'status']
    template_name = 'crud/news_edit.html'
    # MANA SHU QATORNI QO'SHING:
    pk_url_kwarg = 'id'

class NewsDeleteView(DeleteView):
    model = News
    template_name = 'crud/news_delete.html'
    success_url = reverse_lazy('home_page')
    # MANA SHU QATORNI QO'SHING:
    pk_url_kwarg = 'id'

class NewsCreateView(CreateView):
    model = News
    template_name = 'crud/news_create.html'
    # 'slug' olib tashlandi
    fields = ['title', 'body', 'image', 'category', 'status']
    success_url = reverse_lazy('home_page')
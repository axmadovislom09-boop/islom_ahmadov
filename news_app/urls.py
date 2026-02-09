from django.urls import path
from .views import news_list, news_detail, HomePageView, contactPageView, LocalNewsView, TechnologyNewsView, SportNewsView, ForeignNewsView, NewsUpdateView, NewsDeleteView, NewsCreateView

urlpatterns = [
    path('', HomePageView, name='home_page'),
    path('news/', news_list, name='news_list'),
    path('news/create/', NewsCreateView.as_view(), name='news_create'),
    path('news/<int:id>/', news_detail, name='news_detail_page'),
    path('news/<int:id>/edit/', NewsUpdateView.as_view(), name='news_update'),
    path('news/<int:id>/delete/', NewsDeleteView.as_view(), name='news_delete'),
    # Mana bu qatorni qo'shing:
    path('contact/', contactPageView, name='contact_page'),
    path('local/', LocalNewsView.as_view(), name='local_news_page'),
    path('technology/', TechnologyNewsView.as_view(), name='technology_news_page'),
    path('sport/', SportNewsView.as_view(), name='sport_news_page'),
    path('foreign/', ForeignNewsView.as_view(), name='foreign_news_page'),

]
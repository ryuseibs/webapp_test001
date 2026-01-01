from django.urls import path
from . import views

#URLパターンを逆引き
app_name = "blog"

#URLパターンを登録するための変数
#リクエストされたURLのページへのフルパス部分がなしにマッチングした場合
#viewsモージュルのIndexViewクラスをインスタンス化
urlpatterns = [
    path(
        "",
        views.IndexView.as_view(),
        name="index"
        ),
    
    path(
        #リクエストされたURL「blog-detail/id」
        'blog-detail/<int:pk>',
        #ViewモジュールのBlogDetailの実行
        views.BlogDetail.as_view(),
        #URLパターンの名前を'blog_detail'
        name='blog_detail'
        ),
    path(
        #scienceの一覧ページ
        'science-list',
        #ViewモジュールのScienceの実行
        views.ScienceView.as_view(),
        #URLパターンの名前を'science_list'
        name='science_list'
        ),
    path(
        #Dailylifeの一覧ページ
        'dailylife-list',
        #ViewモジュールのDailylifeの実行
        views.DailylifeView.as_view(),
        #URLパターンの名前を'dailylife_list'
        name='dailylife_list'
        ),
    path(
        #Musicの一覧ページ
        'music-list',
        #ViewモジュールのMusicの実行
        views.MusicView.as_view(),
        #URLパターンの名前を'dailylife_list'
        name='music_list'
        ),
    ]
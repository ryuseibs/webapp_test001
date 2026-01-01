from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import BlogPost
# Create your views here.

class IndexView(ListView):
    """
    トップページのビュー
    テンプレートのレンダリングに特化したTemplateViewを継承
    
    Attributes:
        template_name:レンダリングするテンプレート
        context_object_name:bject_nameキーの別名を設定
        queryset:データベースのクエリ
    """
    template_name = "index.html"
    
    # object_list
    context_object_name = 'orderby_records'
    
    #BlogPost
    queryset = BlogPost.objects.order_by('-posted_at')
    
    #１ページに表示するレコード件数
    paginate_by = 2
        
class BlogDetail(DetailView):
        '''
        詳細ページのビュー
        投稿記事の詳細を表示するのでDetailViewを継承
        template_name:
        Model:
        '''
        #post.htmlのレンダリング
        template_name = 'post.html'
        #クラス変数modelにモデルBlogPosts設定
        model = BlogPost

class ScienceView(ListView):
        #science_list.htmlのレンダリング
        template_name = 'science_list.html'
        #クラス変数modelにモデルBlogPosts設定
        model = BlogPost
        #object_listキーの別名設定
        context_object_name = 'science_records'
        queryset = BlogPost.objects.filter(
            category='science').order_by('-posted_at')
        #1ページに表示するレコード件数
        paginate_by = 2
        
class DailylifeView(ListView):
        #dailylife_list.htmlのレンダリング
        template_name = 'dailylife_list.html'
        #クラス変数modelにモデルBlogPosts設定
        model = BlogPost
        #object_listキーの別名設定
        context_object_name = 'dailylife_records'
        queryset = BlogPost.objects.filter(
            category='dailylife').order_by('-posted_at')
        #1ページに表示するレコード件数
        paginate_by = 2
        
class MusicView(ListView):
        #music_list.htmlのレンダリング
        template_name = 'music_list.html'
        #クラス変数modelにモデルBlogPosts設定
        model = BlogPost
        #object_listキーの別名設定
        context_object_name = 'music_records'
        queryset = BlogPost.objects.filter(
            category='music').order_by('-posted_at')
        #1ページに表示するレコード件数
        paginate_by = 2
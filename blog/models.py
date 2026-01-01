from django.db import models

# Create your models here.
class BlogPost(models.Model):
    '''モデルクラス
    '''
    # カテゴリに設定する項目を入れこのタブルとして定義
    # 最初の要素はモデルがしようる値、２番目の要素は選択メニューに表示する文字列
    CATEGORY = (('science','科学のこと'),('dailylife','日常のこと'),('music','音楽のこと'))
    
    # タイトル用のフィールド
    title = models.CharField(
        verbose_name = 'タイトル',
        max_length= 200
        )
    
    #本文用のフィールド
    content = models.TextField(
        verbose_name = '本文'
        )
    
    #投稿日時のフィールド
    posted_at = models.DateTimeField(
        verbose_name = '投稿日時',
        auto_now_add = True
        )
    
    #カテゴリのフィールド
    category = models.CharField(
        verbose_name = 'カテゴリ',
        max_length = 50,
        choices = CATEGORY
        )
    
    
    def __str__(self):
        '''オブジェクトを文字列に変換
        Returns(str):投稿記事
        '''
        return self.title
    
from django.shortcuts import render, get_object_or_404
# Vue pour afficher la liste des posts
def post_list(request):
posts = Post.objects.all().order_by('-published_date')
return render(request, 'blog/post_list.html', {'posts': posts})
# Vue pour afficher les détails d'un post
def post_detail(request, post_id):
post = get_object_or_404(Post, id=post_id)
return render(request, 'blog/post_detail.html', {'post': post})
from flask import render_template
from app.main import bp
from app.models import Post

@bp.route('/')
def index():
    posts = Post.query.all()
    return render_template('main/index.html', posts=posts)

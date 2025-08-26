from flask import Flask, request, render_template
from testapp.__init__ import app
from testapp.__init__ import Post


@app.route('/')
def itirann1():
    my_dict = {
        'insert_something1': '映画１',
        'insert_something2': '映画２',
        'test_titles': ['title1', 'title2', 'title3']
    }
    return render_template('testapp/index.html', my_dict=my_dict)


@app.route('/test')
def other1():
    return render_template('testapp/index2.html')


@app.route('/tr')
def list():

    message = 'Hello paiza memo'
    posts = Post.query.all()

    return render_template('testapp/list.heml', message=message, posts=posts)

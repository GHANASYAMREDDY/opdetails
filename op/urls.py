from django.urls import path, re_path
from op import views
from .views import (

    logout_view,
    home,
    register_op,
    today_ops,
    tomorrow_ops,
    print_op
)

urlpatterns = [
    # path("", login_view, name="root"),
    path("home", home, name="home"),

    # path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),

    path("register/", register_op, name="register_op"),
    path("today/", today_ops, name="today_ops"),
    path("tomorrow/", tomorrow_ops, name="tomorrow_ops"),

    path("print/<int:pk>/", print_op, name="print_op"),

]

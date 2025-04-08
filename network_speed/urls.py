from django.urls import path
from .views import speedtest_view, run_speedtest, recommend_cable

app_name = "network_speed"

urlpatterns = [
    path("", speedtest_view, name="speedtest"),
    path("run/", run_speedtest, name="run_speedtest"),
    path("recommend-cable/", recommend_cable, name="recommend_cable"),

]

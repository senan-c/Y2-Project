import speedtest
from django.http import JsonResponse
from django.shortcuts import render

def speedtest_view(request):
    return render(request, "network_test.html")

def run_speedtest(request):
    try:
        st = speedtest.Speedtest()
        st.get_best_server()  # Manually retrieve a server
        download_speed = round(st.download() / 1_000_000, 2)
        upload_speed = round(st.upload() / 1_000_000, 2)
        ping = round(st.results.ping, 2)

        return JsonResponse({
            "download": download_speed,
            "upload": upload_speed,
            "ping": ping
        })

    except speedtest.ConfigRetrievalError:
        return JsonResponse({"error": "Speedtest servers are unreachable. Try again later."}, status=500)

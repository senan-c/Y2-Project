import speedtest
from django.http import JsonResponse
from django.shortcuts import render

# View to render the template and show available servers
def speedtest_view(request):
    try:
        st = speedtest.Speedtest()
        servers = st.get_servers()  # Get a dictionary of available servers
        available_servers = []

        for server_group in servers.values():
            for server in server_group:
                available_servers.append({
                    'id': server['id'],
                    'name': server['host'],
                    'country': server['country'],
                })

        return render(request, "network_test.html", {'servers': available_servers})

    except speedtest.ConfigRetrievalError:
        # Could not fetch server list — show page with error message
        return render(request, "network_test.html", {
            'servers': [],
            'error': "Speedtest servers are unreachable. Please try again later."
        })

    except Exception as e:
        return render(request, "network_test.html", {
            'servers': [],
            'error': f"An unexpected error occurred: {str(e)}"
        })


# View to run the actual speed test
def run_speedtest(request):
    try:
        server_id = request.GET.get('server_id')
        st = speedtest.Speedtest()

        if server_id:
            st.get_servers([int(server_id)])
        else:
            st.get_best_server()

        download_speed = round(st.download() / 1_000_000, 2)
        upload_speed = round(st.upload() / 1_000_000, 2)
        ping = round(st.results.ping, 2)

        return JsonResponse({
            "download": download_speed,
            "upload": upload_speed,
            "ping": ping
        })

    except speedtest.ConfigRetrievalError:
        return JsonResponse(
            {"error": "Speedtest servers are unreachable. Try again later."},
            status=500
        )

    except Exception as e:
        return JsonResponse(
            {"error": f"An unexpected error occurred: {str(e)}"},
            status=500
        )

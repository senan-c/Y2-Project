import speedtest
from .models import SpeedTestResult
from django.http import JsonResponse
from django.shortcuts import render
from shop.models import CableProduct
from django.contrib.auth.decorators import login_required

# View to render the template and show available servers
def speedtest_view(request):
    try:
        # Initialize speedtest
        st = speedtest.Speedtest()
        servers = st.get_servers()  # Get a dictionary of available servers
        available_servers = []

        # Get a list of available servers
        for server_group in servers.values():
            for server in server_group:
                available_servers.append({
                    'id': server['id'],
                    'name': server['host'],
                    'country': server['country'],
                })


        top_servers = available_servers[:5]

        st.get_best_server()  # This uses the top server from the sorted list
        download_speed = round(st.download() / 1_000_000, 2)  # Speed in Mbps

        # Recommend a cable based on the download speed
        cable = CableProduct.objects.filter(max_speed__gte=download_speed).order_by('max_speed').first()

        # If no suitable cable found
        if not cable:
            cable_info = {'error': 'No suitable cable found'}
        else:
            cable_info = {
                'name': cable.name,
                'max_speed': cable.max_speed,
                'shielding': cable.shielding,
                'price': str(cable.price),
                'img_url': cable.img.url if cable.img else None,
            }

        # Render the template with available servers and cable recommendation
        return render(request, "network_test.html", {
            'servers': top_servers,  # Only pass the top 5 servers
            'cable_info': cable_info,  # Pass the cable info to the template
            'download_speed': download_speed  # Pass the download speed to the template
        })

    except speedtest.ConfigRetrievalError:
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
@login_required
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

        speed_test_result = SpeedTestResult.objects.create(
            user=request.user,
            download_speed=download_speed,
            upload_speed=upload_speed,
            ping=ping,
        )

        return JsonResponse({
            "download": download_speed,
            "upload": upload_speed,
            "ping": ping,
            "timestamp": speed_test_result.timestamp.strftime('%Y-%m-%d %H:%M:%S')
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
        
def recommend_cable(request):
    try:
        # Get the download speed from the query parameter
        download_speed = float(request.GET.get('download', 0))

        # Find the first cable where max_speed is greater than or equal to the download speed
        cable = CableProduct.objects.filter(max_speed__gte=download_speed).order_by('max_speed').first()

        if not cable:
            return JsonResponse({'error': 'No suitable cable found'}, status=404)

        # Return the relevant data in a JSON response
        return JsonResponse({
            'name': cable.name,
            'max_speed': cable.max_speed,
            'shielding': cable.shielding,
            'price': str(cable.price),
            'img_url': cable.img.url if cable.img else None,
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
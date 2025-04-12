from django.contrib import admin
from .models import SpeedTestResult


class SpeedTestResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'download_speed', 'upload_speed', 'ping', 'server_name', 'server_country', 'timestamp')
    list_filter = ('user', 'server_country')
    search_fields = ('user__username', 'server_name')


admin.site.register(SpeedTestResult, SpeedTestResultAdmin)
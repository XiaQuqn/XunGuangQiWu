from django.http import JsonResponse


def ping(request):
    """健康检查端点，用于确认 API 服务可用。"""
    return JsonResponse({'status': 'ok', 'service': 'xunguang', 'app': 'plants'})

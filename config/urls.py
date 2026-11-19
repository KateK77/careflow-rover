from django.urls import path, re_path
from clinical import views

urlpatterns = [
    path('health/',views.health),path('login/',views.sign_in),path('logout/',views.sign_out),
    path('api/bootstrap/',views.bootstrap),path('api/patients/<int:pk>/',views.chart),
    path('api/action/',views.action),path('api/chat/',views.chat),path('api/chat/write/',views.chat_write),
    path('api/handoffs/',views.handoffs),path('api/audit/',views.audit_log),
    path('api/patients/<int:pk>/images/',views.upload_image),path('api/images/<int:pk>/',views.image_file),
    path('api/patients/<int:pk>/barcode/<str:kind>/<int:record>/',views.barcode_image),
    re_path(r'^(?P<path>(?:patients(?:/\d+/(?:summary|mar|flowsheets|orders|notes|handoff|lda|images|blood|timeline|operations))?|brain|scan|chat(?:/(?:[0-9]+|unavailable))?|more|notifications|handoffs|admin|guide)?)/?$',views.shell),
]

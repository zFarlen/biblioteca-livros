from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # ✅ Linha de transferência: repassa qualquer rota /api/ para o app livros
    path('api/', include('livros.urls')),
]

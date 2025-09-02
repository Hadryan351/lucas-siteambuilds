from django.shortcuts import render
from home.models import Produto  # Certifique-se de que o caminho para o modelo Produto esteja correto

# Create your views here.
def pc_build(request):
    return render(request, "pc_build/index.html")

def pecas(request):
    context = {
        'processadores': Produto.objects.filter(tipoDeProduto="Processador"),
        'placas_mae': Produto.objects.filter(tipoDeProduto="Placa Mãe"),
        'memoria_ram': Produto.objects.filter(tipoDeProduto="Memória RAM"),
        'armazenamento': Produto.objects.filter(tipoDeProduto="SSD"),
        'placas_de_video': Produto.objects.filter(tipoDeProduto="Placa de Vídeo"),
        'fontes_de_alimentacao': Produto.objects.filter(tipoDeProduto="Fonte"),
        'gabinetes': Produto.objects.filter(tipoDeProduto="Gabinete"),
        'coolers': Produto.objects.filter(tipoDeProduto="Cooler"),
        'monitores': Produto.objects.filter(tipoDeProduto="Monitor"),
        'teclados': Produto.objects.filter(tipoDeProduto="Teclado"),
        'mouses': Produto.objects.filter(tipoDeProduto="Mouse"),
    }
    return render(request, 'pc_build/pecas.html', context)
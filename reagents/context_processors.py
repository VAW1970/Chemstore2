from .models import Reagent


def estatisticas_reagentes(request):
    reagentes = Reagent.objects.all()
    total = reagentes.count()
    vencidos = sum(1 for r in reagentes if r.status_validade == 'vencido')
    vencendo = sum(1 for r in reagentes if r.status_validade == 'aviso')
    return {
        'total_reagentes': total,
        'vencendo_reagentes': vencendo,
        'vencidos_reagentes': vencidos,
    }

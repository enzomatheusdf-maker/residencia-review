"""Modelo de referência e testes locais. Não acessa a planilha."""
from pathlib import Path
from datetime import date, timedelta

AQUI = Path(__file__).resolve().parent
LIMITES = {'breve': (5, 3), 'padrão': (8, 4), 'estendida': (12, 5)}
DIAS = {'CORRIGIDA': 3, 'REPARAR': 1, 'R1': 7, 'R2': 21}

def encerrar(modo, perguntas, minutos=None, demonstrou=False, fechar=False):
    tempo, teto = LIMITES[modo]
    return fechar or demonstrou or perguntas >= teto or (minutos is not None and minutos >= tempo - 1)

def reteste(etapa, resultado, posterior, novo, ajuda=False):
    if etapa in ('VERIFICAR', 'MAPEAR') or not posterior or not novo:
        return etapa
    if resultado in ('ERRO', 'COM PISTA'):
        return 'REPARAR'
    if resultado != 'AUTÔNOMO' or ajuda:
        return etapa
    return {'CORRIGIDA':'R1','REPARAR':'R1','R1':'R2','R2':'FECHADA','FECHADA':'FECHADA'}[etapa]

def data(etapa, hoje, manual=None):
    if etapa in ('VERIFICAR','FECHADA'):
        return None
    return manual or (hoje + timedelta(days=DIAS[etapa]) if etapa in DIAS else None)

if __name__ == '__main__':
    for arq in ['README','AGENTS','TUTOR','BANCO','ESTUDO']:
        texto = (AQUI / (arq+'.md')).read_text(encoding='utf-8')
        assert 'docs.google.com/' not in texto and 'drive.google.com/' not in texto
    tutor = (AQUI / 'TUTOR.md').read_text(encoding='utf-8')
    for modo, (minutos, teto) in LIMITES.items():
        assert f'{minutos} minutos e {teto} perguntas' in tutor
        assert encerrar(modo,teto) and encerrar(modo,0,minutos-1)
        assert not encerrar(modo,0) and encerrar(modo,0,fechar=True)
        assert encerrar(modo,1,demonstrou=True)
    d = date(2026,1,1)
    assert data('MAPEAR',d) is None and data('VERIFICAR',d,d) is None
    assert data('CORRIGIDA',d) == date(2026,1,4)
    assert reteste('R1','AUTÔNOMO',False,True)=='R1'
    assert reteste('R1','AUTÔNOMO',True,False)=='R1'
    assert reteste('R2','COM PISTA',True,True)=='REPARAR'
    assert reteste('R2','SEM TESTE',True,True)=='R2'
    assert reteste('FECHADA','ERRO',True,True)=='REPARAR'
    e = 'CORRIGIDA'
    for alvo in ['R1','R2','FECHADA']:
        e = reteste(e,'AUTÔNOMO',True,True)
        assert e == alvo
    assert data(e,d) is None
    print("OK | arquivos, limites e retestes")

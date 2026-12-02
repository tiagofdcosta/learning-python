                    # DATAS
    # trabalhar com datas e horas
        # # https://docs.python.org/3/library/datetime.html


from datetime import datetime, timedelta

    # Data e Hora actual
now = datetime.now()
print(f"Date e Hora agora: {now}")



    # Criar data e hora especifica
specific_date = datetime(1988, 4, 16)        
print(specific_date)                                    # 1988-04-16 00:00:00

specific_date = datetime(1988, 4, 16, 4, 40, 20)        # 1988-04-16 04:40:20    
print(specific_date)     



    # Formatar Datas. strftime() 
    # passa o objeto datetime e o formato desejado 
format_date = now.strftime("%d/%m/%Y")                   # %d = dia com 2 dig    %m = mes com 2 dig    %Y = ano com 4 dig    / = separador (pode ser kk separador)
print(format_date)

format_date = now.strftime("%d/%m/%Y %H:%M:$S")          # %H =hora de 00 a 23    %M = minutos    %S = segundos    : = separador
print(format_date)



    # Operaçoes com Datas - Somar/Resto dias, minutos, horas, meses
yesterday = datetime.now() - timedelta(days=1)           # timedelta(days=1) representa duraçao de 1 dia
print(f"Dia de ontem = {yesterday}")

tomorrow = datetime.now() + timedelta(days=1) 
print(f"Dia de ontem = {tomorrow}")

one_hour_after = datetime.now() + timedelta(hours=1)           # timedelta(days=1) representa duraçao de 1 hora
print(f"Dia de ontem = {one_hour_after}")



    # Obter componentes individuais de uma data
year = now.year
print(year)

month = now.month
print(month)


    # Diferença entre duas datas
date1 = datetime.now()
date2 = datetime(2026, 2, 12, 15, 30)
dif = date2 - date1
print(f"A diferença entre datas = {dif}")



    # Configurar datas para aparecer o dia em Portugues ou outra lingua
import locale
locale.setlocale(locale.LC_TIME, 'pt_PT.ISO8859-1')         # No terminal: locale -a e verificar o codigo do pais (Portugal = pt_PT.ISO8859-1)
now = datetime.now()
format_date = now.strftime("%A, %d/%B/%Y")                   # %A = dia da semana neste caso em portugues
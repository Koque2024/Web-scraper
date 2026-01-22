import bs4
import requests

url_base = 'https://books.toscrape.com/catalogue/page-{}.html'

lista_libros_4e = []

for pagina in range(1,51):
      
    #ordenar con bs4 las paginas
    nro_pagina = url_base.format(pagina)
    resultados = requests.get(nro_pagina)
    sopa = bs4.BeautifulSoup(resultados.text, 'lxml')
    
    #datos de libros
    libros = sopa.select('.product_pod')
    
    #iterar libros
    for libro in libros:
        
        #libros 4 o 5 estrellas
        if len(libro.select('.star-rating.Four')) != 0 or len(libro.select('.star-rating.Five')) != 0:
            
            #guardar titulos de los libros
            titulo = libro.select('a')[1]['title']
            
            #guardar libros en lista
            lista_libros_4e.append(titulo)
            
#mostrar lista con libros de 4 o 5 estrellas           
for t in lista_libros_4e:
    print(t)          



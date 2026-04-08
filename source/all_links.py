all_links = []

from get_links import get_links
import time

for page in range(1, 6): #6 páginas porque cada página tiene 25 juegos.
    print("Página:", page)
    
    links = get_links(page)
    
    if not links:
        break
    
    all_links.extend(links)
    
    if len(all_links) >= 100:
        break
    
    time.sleep(2)  #Esto evita el bloqueo

#Limitamos a 100 juegos
    all_links = all_links[:100]

    print("Total juegos:", len(all_links))
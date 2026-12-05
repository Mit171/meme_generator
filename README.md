# Meme Generator

Meme Generator je spletna aplikacija, ki omogoča
nalaganje slike, dodajanje zgornjega in spodnjega
besedila ter generiranje mema.

## Uporabljene tehnologije

- Python
- Flask
- Pillow
- HTML in CSS
- Docker

## Funkcionalnosti

- Nalaganje slike
- Vnos zgornjega in spodnjega besedila
- Generiranje mema
- Prikaz mema v spletnem brskalniku

## Zagon z Dockerjem

1. Gradnja Docker slike:

   docker build -t meme_generator .

2. Zagon Docker kontejnerja:

   docker run -p 5000:5000 meme_generator

3. Odpiranje aplikacije v brskalniku:

   http://localhost:5000

## Preverjanje delovanja kontejnerja

    docker ps

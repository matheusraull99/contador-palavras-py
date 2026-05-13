#!/usr/bin/env python3
import re, sys
from collections import Counter

def analisar(texto):
    palavras = re.findall(r'\b\w+\b', texto.lower())
    frases   = re.split(r'[.!?]+', texto)
    frases   = [f.strip() for f in frases if f.strip()]
    top10    = Counter(palavras).most_common(10)
    return {
        "chars_total":  len(texto),
        "chars_sem_esp":len(texto.replace(" ","")),
        "palavras":     len(palavras),
        "unicas":       len(set(palavras)),
        "frases":       len(frases),
        "paragrafos":   len([p for p in texto.split("\n\n") if p.strip()]),
        "top10":        top10,
    }

def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            texto = f.read()
    else:
        print("Cole o texto (Enter duas vezes para finalizar):")
        linhas = []
        while True:
            linha = input()
            if linha == "" and linhas and linhas[-1] == "":
                break
            linhas.append(linha)
        texto = "\n".join(linhas)

    r = analisar(texto)
    print(f"\nCaracteres (total):      {r['chars_total']}")
    print(f"Caracteres (sem espaço):  {r['chars_sem_esp']}")
    print(f"Palavras:                 {r['palavras']} ({r['unicas']} únicas)")
    print(f"Frases:                   {r['frases']}")
    print(f"Parágrafos:               {r['paragrafos']}")
    print("\nTop 10 palavras:")
    for w, c in r["top10"]:
        bar = "█" * c
        print(f"  {w:20} {c:4}  {bar}")

if __name__ == "__main__":
    main()

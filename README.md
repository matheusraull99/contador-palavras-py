# Contador de Palavras

> 🟢 Júnior — Análise de texto: palavras, frases, top 10 mais frequentes

## Diagrama

```mermaid
flowchart TD
    A([Entrada]) --> B{Arquivo ou stdin?}
    B -->|Arquivo| C[Ler arquivo]
    B -->|stdin| D[Ler do teclado]
    C & D --> E[Tokenizar palavras e frases]
    E --> F[Contar com Counter]
    F --> G[Exibir estatísticas]
    G --> H[Exibir top 10 com barra]
```

## Tecnologias

- Python 3.11+
- re + collections (stdlib)

## Como usar

```bash
# Interativo:
python main.py
# Com arquivo:
python main.py texto.txt
```

## Estrutura

```
contador-palavras-py/
└── main.py
```

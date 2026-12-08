# PRIME WARS — Nova Fronteira

Jogo independente de estratégia em tempo real inspirado nas mecânicas de Social Wars, desenvolvido por Abner Luiz. Protótipo v0.1, sem vínculo com o jogo original.

## Como jogar

![Guia visual: baixar, extrair e iniciar o jogo](docs/como-jogar.svg)

1. Clique em **Code → Download ZIP** neste repositório.
2. Extraia o ZIP e abra `index.html` no Chrome ou Edge.
3. Clique em **Iniciar operação**.

Se o navegador restringir o armazenamento local, execute na pasta do projeto (com Python instalado):

```bash
python -m http.server 8000
```

Acesse http://localhost:8000 no navegador.

## Mecânicas

- Mapa isométrico, construção de base e expansão territorial.
- Produção e coleta de ouro, madeira, aço e petróleo.
- Recrutamento de unidades, movimentação e combate em tempo real.
- Campanha com missões, recompensas e melhorias.
- Salvamento local no navegador, quando disponível.

## Tecnologias

HTML5, CSS3, JavaScript e Canvas 2D. Sem dependências externas.

## Status

Protótipo single-player. Multiplayer, contas online e hospedagem pública ainda não implementados.

# PRIME WARS — Nova Fronteira

Jogo independente de estratégia em tempo real inspirado nas mecânicas de Social Wars, desenvolvido por Abner Luiz. Protótipo v0.2, sem vínculo com o jogo original.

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

## Versão 0.2 — Expansão Militar

- 5 setores, mapa 20 × 20 e 13 missões de campanha.
- 16 tipos de construção (incluindo o comando inicial) e 10 unidades recrutáveis.
- Depósito, alojamento, hospital, laboratório, bateria de defesa e oficina.
- Pesquisas de armamento, produção e mobilidade, cada uma com 3 níveis.
- Coleta automática, retorno à defesa, recuperação de unidades e zoom do mapa.
- Dificuldade progressiva por setor.
- Compatibilidade prevista com o salvamento local da versão 0.1.

As pesquisas exigem um laboratório. Tropas avançadas exigem instalações específicas e melhorias. O hospital recupera infantaria e a oficina recupera veículos próximos.

## Tecnologias

HTML5, CSS3, JavaScript e Canvas 2D. Sem dependências externas.

## Status

Protótipo single-player. Multiplayer, contas online e hospedagem pública ainda não implementados.

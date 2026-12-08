# PRIME WARS — Nova Fronteira | v0.5

Jogo independente de estratégia em tempo real de Abner Luiz, inspirado nas mecânicas de Social Wars. Referência de preservação: [AcidCaos/socialwarriors](https://github.com/AcidCaos/socialwarriors) (GPL-3.0). As novas mecânicas foram implementadas em HTML5 sem importar os arquivos Flash, sprites, sons ou código do jogo original.

## Atualização visual v0.5

Interface azul-marinho e dourada, abas de Base/Exército/Comando, ícones de catálogo, terreno com montanhas, água, vegetação e bordas elevadas, e construções redesenhadas em Canvas. O servidor Python Flask fornece as rotas de conta e salvamento, além de `/api/game-info` e `/health`. Os gráficos são procedurais, não imagens do Social Wars original.

## Modos de jogo

| Modo | Objetivo |
| --- | --- |
| Campanha | 13 missões e 5 setores |
| Sobrevivência | Ondas inimigas progressivas após eliminar a força rival |
| Modo livre | 25.000 unidades de cada recurso no início, reposição automática e nenhum inimigo inicial |

Abra o menu **Modos de jogo** para iniciar uma partida. Trocar de modo inicia um novo progresso local após confirmação. Exporte a partida antes de trocar, se quiser preservá-la.

## Como jogar offline

![Guia visual](docs/como-jogar.svg)

Baixe o ZIP pelo botão Code, extraia e abra index.html no navegador. A conta online exige o servidor Python.

## Como iniciar o servidor Python

Requisitos: Python 3.10 ou superior.

```bash
git clone https://github.com/Abnerrum/SOCIAL-WARS.git
cd SOCIAL-WARS
python -m pip install -r requirements.txt
python server.py
```

Abra http://127.0.0.1:5055. No jogo, use **Conta online** para criar um usuário, entrar, salvar ou carregar o progresso. O salvamento online é manual.

## Docker

```bash
docker compose up --build -d
```

Abra http://localhost:5055. O volume prime_data preserva o banco SQLite e a chave da sessão. Para publicar na internet, configure HTTPS, SECRET_KEY persistente e COOKIE_SECURE=1, além de limitação de requisições e backups.

## Mecânicas

- Mapa isométrico 20 × 20; 18 tipos de construção, 12 unidades recrutáveis.
- Mercado, inventário, treinamento em fila, heróis, coleções, recompensas, pesquisa e poderes.
- Combate, recuperação de tropas, expansão, ondas inimigas, pausa e modos de jogo.
- Salvamento local, exportação/importação JSON e salvamento online por conta.
- Senhas armazenadas com hash; sessões por cookie e progresso em SQLite.

## Arquitetura

HTML5/CSS/JavaScript/Canvas 2D → Flask API → SQLite.
Servidor de produção: Waitress com Docker.

## Status e limites

Single-player: a simulação acontece no navegador. O servidor gerencia contas e saves, não é um servidor autoritativo de combate. Não há multiplayer em tempo real, ranking competitivo ou integração direta com o cliente Flash. A sintaxe e mecânicas dos modos foram verificadas com ambiente JavaScript simulado; a execução integrada do servidor e a interface em navegador real ainda precisam ser testadas.

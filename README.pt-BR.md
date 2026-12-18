<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1402" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1402" width="120"></p>

# ARA 1402 — Observatório de Chuvas de Meteoros

**As oito grandes chuvas de meteoros anuais, ordenadas para o seu céu de hoje — radiante, pico, ZHR e plano de observação, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1402/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1402 cataloga as principais chuvas de meteoros anuais — Quadrântidas, Líridas, Eta Aquáridas, Perseidas, Oriônidas, Leônidas, Gemínidas e Úrsidas — cada uma com constelação do radiante, data do pico, janela ativa, ZHR, velocidade de entrada e corpo pai. Dada uma data, a sua latitude e uma iluminação lunar opcional, ele calcula para cada chuva: dias até o próximo pico, um fator de atividade (distância do pico dentro da janela ativa), a altitude máxima do radiante na sua latitude e uma taxa visível estimada por hora. Depois ordena as chuvas para aquela noite e monta um plano de observação: melhores horários, para que lado o radiante culmina e conselhos práticos (local escuro, reclinar-se, olhar a ~45° do radiante, adaptar os olhos, proteger-se de uma Lua brilhante).

A estimativa é transparente: `visíveis/h = ZHR × atividade × fator de altitude do radiante × fator lunar × 0,6` (fator de observador típico frente à definição ideal do ZHR).

- Interface de campo de rastros cadentes cuja densidade segue a taxa estimada da noite; clique num cartão para fixar a chuva
- Gráfico anual de ZHR por data de pico gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, zero dependências (só biblioteca padrão do Python)

## Interface

![ARA 1402](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1402 demo
./bin/ara1402 demo --lang pt        # também: --lang es
./bin/ara1402 plan exemplo/observacao.json
./bin/ara1402 grafico assets/grafico.svg
./bin/ara1402 serve   # http://127.0.0.1:14020
make check
```

## Demo determinística

Data de referência fixa 2026-12-13, latitude −23,5, iluminação lunar 0,2 — véspera do pico das Gemínidas:

```text
ARA 1402 — Observatório de Chuvas de Meteoros (demo, 2026-12-13)
date 2026-12-13 · latitude -23.5 · Moon 0.2 · ativas 1/8
- Gemínidas        peak 12-14  ZHR 150  visíveis est./h  37.8  (good, radiant Gêmeos)
- Úrsidas          peak 12-22  ZHR  10  visíveis est./h   0.0  (inactive, radiant Ursa Menor)
- Quadrântidas     peak 01-03  ZHR 110  visíveis est./h   0.0  (inactive, radiant Boieiro)
- Líridas          peak 04-22  ZHR  18  visíveis est./h   0.0  (inactive, radiant Lira)
- Eta Aquáridas    peak 05-06  ZHR  50  visíveis est./h   0.0  (inactive, radiant Aquário)
- Perseidas        peak 08-13  ZHR 100  visíveis est./h   0.0  (inactive, radiant Perseu)
- Oriônidas        peak 10-21  ZHR  20  visíveis est./h   0.0  (inactive, radiant Órion)
- Leônidas         peak 11-17  ZHR  15  visíveis est./h   0.0  (inactive, radiant Leão)
melhor hoje: Gemínidas 37.8/h · próximo pico: Gemínidas em 1 dias (2026-12-14)
```

## Exemplo de entrada

Veja [`exemplo/observacao.json`](exemplo/observacao.json):

```json
{
  "date": "2026-12-13",
  "latitude": -23.5,
  "moon_illumination": 0.2
}
```

`moon_illumination` é opcional (0 = Lua nova, 1 = Lua cheia; padrão 0).

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1402","porta":14020}` |
| GET | `/api/demo` | plano demo determinístico (2026-12-13) |
| POST | `/api/plan` | plano para `{"date":"2026-12-13","latitude":-23.5,"moon_illumination":0.2}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

Os testes cobrem o catálogo, as janelas ativas (incluindo a janela das Quadrântidas que cruza o ano novo), efeitos de latitude e Lua, ordenação, faixas de classificação, casos de erro, determinismo do gráfico e a página/READMEs trilíngues (mesmo conjunto de chaves i18n em EN/PT/ES).

## Privacidade

Roda só em `127.0.0.1:14020`, offline, sem telemetria, sem CDN e sem nuvem. Sua data e latitude nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

O ZHR é um valor de **céu ideal**: supõe o radiante no zênite sob um céu escuro perfeito de magnitude 6,5, então quase ninguém vê o ZHR cheio. As taxas reais variam com nuvens, poluição luminosa, altura do radiante, fase da Lua, o humor da chuva ano a ano (as Leônidas, famosamente, só viram tempestade em anos raros) e pura sorte. As datas de pico mudam cerca de um dia de ano para ano, e este planejador usa valores típicos de catálogo, não uma efeméride ao vivo nem previsão do tempo. Trate a estimativa como guia de planejamento, não promessa — e confira um almanaque atual antes de dirigir longe até um local escuro.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).

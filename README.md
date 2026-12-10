# Previsão de carga horária do ONS

Quanta carga esperar a cada hora do dia seguinte? O programa compara duas previsões sazonais. Uma repete a mesma hora de sete dias atrás. A outra calcula a média da mesma hora nas quatro semanas anteriores. A saída de avaliação mostra o erro absoluto médio de cada método em MWmed e a hora de maior erro da média.

## Teste com dados públicos

A reexecução com o CSV anual do ONS confirmou os **91 dias** de abril a junho de 2024. O erro absoluto médio foi de **1.883,19 MWmed** ao repetir a semana anterior e **1.917,80 MWmed** com a média das quatro semanas. [Curva de carga do ONS](https://dados.ons.org.br/dataset/curva-carga)

A avaliação usa os registros horários do subsistema SE e calcula cada previsão somente com o histórico anterior ao dia avaliado. O relatório registra o período, as duas métricas e a hora de maior erro da média. A comparação descreve esse trimestre. [Resultado da execução](validacao/resultado.json) · [Verificação no GitHub Actions](https://github.com/danielgermano-data/carga-horaria-ons/actions/workflows/dados-publicos.yml)

<details>
<summary>Reproduzir com Python 3.12</summary>

Baixe o [arquivo de entrada](https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/curva-carga-ho/CURVA_CARGA_2024.csv) como `CURVA_CARGA_2024.csv`. Na raiz do repositório, execute `python validar_trimestre.py CURVA_CARGA_2024.csv`.

</details>

## Executar com Python 3.11+

~~~sh
python prever.py
python prever.py --dia 2024-04-01
python -m unittest -v
~~~

## Amostra e protocolo

O CSV incluído contém a série horária do subsistema identificado por SE, de janeiro a março de 2024. A avaliação avança um dia por vez depois de quatro semanas de histórico. Cada previsão é construída exclusivamente com observações anteriores ao dia previsto. O estudo usa a versão histórica publicada pelo operador, que pode incorporar revisões. Feriados, meteorologia e revisões em tempo real não entram como variáveis.

Para reproduzir o recorte, baixe o CSV anual e rode `python preparar.py CURVA_CARGA_2024.csv`. [Catálogo do ONS](https://dados.ons.org.br/dataset/curva-carga) · [Arquivo anual de 2024](https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/curva-carga-ho/CURVA_CARGA_2024.csv)

## Resultado reproduzido

Entre 29/01 e 31/03/2024, o erro absoluto médio foi de 2.976,11 MWmed com a semana anterior e de 2.566,92 MWmed com a média de quatro semanas. A maior média de erro deste segundo método ocorreu às 15h.

## Segundo trimestre de 2024

De abril a junho, repetir a semana anterior obteve erro absoluto médio de **1.883,19 MWmed**, e a média de quatro semanas obteve **1.917,80 MWmed**, em 91 dias. A ordenação dos métodos mudou em relação ao primeiro trimestre. O histórico começa em 4 de março para que cada hora de abril tenha quatro antecedentes semanais. Reproduza com `python validar_trimestre.py CURVA_CARGA_2024.csv`. O SHA-256 do CSV usado foi `0c7e02591887591ec0a1e758eeb744dcd24c69e91c09e032ce7772838676cc32`. Um CSV com carga NaN é rejeitado pelo comando de previsão com código 2.

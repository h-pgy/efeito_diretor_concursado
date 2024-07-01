### Notas gerais


#### sobre consistencia com o censo escolar

tem que filtrar para in_censo_escolar == 1. Essa variável indica se os dados do aluno estão consistentes com o censo escolar. Tanto no Leia-me de 2017 quanto de 2019 tem o seguinte parágrafo explicando:

O Inep consistiu os dados da aplicação dos testes e questionários tomando como referência os dados
consolidados do Censo Escolar da Educação Básica de 2017. Dados referentes aos estudantes avaliados em
desacordo com as informações prestadas ao Censo Escolar 2017 não foram considerados. Em todos os casos
em que foi possível detectar divergência, foram consideradas as informações constantes no Censo Escolar
2017. Por esta razão, para o cálculo dos resultados das escolas foram considerados os dados de estudantes que
estavam devidamente declarados ao Censo Escolar 2017 (ID_SITUACAO_CENSO = 1). Em decorrência
dessa consistência, há casos de estudantes que responderam aos testes, mas que não tiveram suas respostas
consideradas para o cálculo dos resultados porque seus dados não estavam em acordo com as informações do
Censo Escolar 2017 (ID_SITUACAO_CENSO = 0 e IN_PREENCHIMENTO_PROVA = 1).


#### sobre IDS:

O mascaramento aplicado em todas as bases permite o desenvolvimento de pesquisas educacionais,
inclusive de fatores associados ao desempenho por meio do cruzamento seguro das bases de alunos, diretores,
professores, escola e dirigentes municipais de educação. Os resultados oficiais publicados estão disponíveis
na pasta “Planilhas de resultados”.


#### escolas públicas

a Variável IN_PUBLICA, que indica se a escola é pública ou
não

#### Diretor concusado:

Em 2017:

TX_RESP_Q014 -> Você assumiu a direção desta escola por meio de: Concurso público apenas.


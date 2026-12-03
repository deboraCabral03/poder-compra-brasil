# 🇧🇷 Poder de Compra Brasil

### Salário mínimo, custo da alimentação e diferenças regionais no Brasil.

**Quanto do salário mínimo é necessário para colocar comida na mesa em cada capital brasileira?**

O **Poder de Compra Brasil** é um projeto de análise de dados que investiga a relação entre o salário mínimo nacional e o custo da cesta básica nas capitais brasileiras.

A partir de dados públicos, a pesquisa busca identificar diferenças regionais, acompanhar a evolução dos preços e entender como o poder de compra se comportou ao longo do tempo.

## 🔎 Perguntas de pesquisa

- **Custo da cesta básica:** em quais capitais a cesta está encarecendo mais rapidamente?
- **Diferenças regionais:** quais regiões apresentam os maiores custos e diferenças entre suas capitais?
- **Poder de compra:** o salário mínimo tem acompanhado a evolução do custo da cesta básica?
- **Evolução histórica:** como esse cenário mudou ao longo dos anos?

## 📊 Indicadores

| Indicador | Análise |
|---|---|
| Comprometimento da renda | Percentual do salário mínimo líquido destinado à cesta |
| Variação de preços | Evolução mensal, anual e acumulada |
| Diferenças regionais | Comparação entre capitais e regiões |
| Poder de compra | Evolução da relação entre salário e cesta básica |

## 📚 Fontes de dados

- **Departamento Intersindical de Estatística e Estudos Socioeconômicos (DIEESE):** [Pesquisa Nacional da Cesta Básica de Alimentos](https://www.dieese.org.br/) — custos mensais da cesta básica nas capitais brasileiras.
- **Ministério do Trabalho e Emprego (MTE):** [Portal oficial](https://www.gov.br/trabalho-e-emprego/pt-br) — informações sobre o salário mínimo nacional.
- **Instituto Brasileiro de Geografia e Estatística (IBGE):** [Portal oficial](https://www.ibge.gov.br/) — indicadores de preços para análises complementares.

**Referência metodológica:**

[DIEESE — Metodologia da Pesquisa Nacional da Cesta Básica de Alimentos (2025)](https://www.dieese.org.br/metodologia/metodologiaCestaBasica2025.pdf).

## 🧮 Metodologia

O indicador central será o percentual do salário mínimo líquido comprometido com a aquisição da cesta básica:

`(Custo da cesta básica / Salário mínimo líquido) × 100`

A comparação utilizará o salário mínimo nacional como referência uniforme para todas as capitais.

A análise também considerará as diferenças regionais na composição da cesta básica e a disponibilidade histórica dos dados.

## ⚙️ Abordagem técnica

O projeto será desenvolvido por meio de um pipeline de dados, contemplando as etapas de extração, armazenamento, transformação e análise.

**Engenharia e integração de dados**
- ETL (Extract, Transform, Load).
- Consumo de APIs e requisições HTTP.
- Web Scraping para extração de dados públicos, quando necessário.
- Ingestão e organização de dados de diferentes fontes.

**Banco de dados e qualidade**
- Modelagem relacional e estruturação de tabelas.
- SQL e Oracle Database.
- Limpeza, padronização e transformação de dados com Python e Pandas.
- Validação de dados, tratamento de inconsistências e integridade das informações.

**Análise de dados e Business Analytics**
- Análise Exploratória de Dados (EDA).
- Construção de indicadores e KPIs.
- Análise de tendências e séries históricas.
- Comparações regionais e identificação de padrões.
- Visualização de dados e comunicação de resultados.

**Tecnologias:** Python, Pandas, Requests, BeautifulSoup, Oracle Database, SQL, Jupyter Notebook, Git e GitHub.

## 📈 Entregáveis

- **Painel interativo:** exploração e comparação dos indicadores por capital, região e período.
- **Análise exploratória:** gráficos, tendências, rankings e principais descobertas.
- **Base de dados estruturada:** dados coletados, tratados e organizados.
- **Pipeline de dados:** scripts de extração e transformação.
- **Consultas SQL:** scripts de modelagem e análise.
- **Documentação técnica:** fontes, metodologia e critérios de tratamento.

## 📅 Escopo da pesquisa

- **Abrangência:** 27 capitais brasileiras.
- **Período previsto:** janeiro de 2020 a outubro de 2026, sujeito à disponibilidade e comparabilidade dos dados.
- **Referência salarial:** salário mínimo nacional.
- **Indicador principal:** percentual do salário mínimo líquido comprometido com a cesta básica.

## 🚧 Status

Em desenvolvimento.

Os resultados, gráficos e acesso ao painel serão adicionados conforme as etapas da pesquisa forem concluídas.

---

*Dados para compreender as diferenças regionais no custo da alimentação e o poder de compra do salário mínimo no Brasil.*

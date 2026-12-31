<h1 align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile/hero-dark.svg" />
  <img width="100%" alt="buenhyden" src="./profile/hero-light.svg" />
</picture>
</h1>

<p align="center"><b>AI Engineer · Backend Developer · Data Engineer · DevOps Engineer · FDE</b></p>

<div align="center">

[![기술 블로그](https://img.shields.io/badge/Blog-1C273B?style=flat-square&logo=github&logoColor=93B2D6)](https://buenhyden.github.io/)
[![이메일 보내기](https://img.shields.io/badge/chochyjj@gmail.com-1C273B?style=flat-square&logo=gmail&logoColor=93B2D6)](mailto:chochyjj@gmail.com)

</div>

## 소개

6년 5개월간 Python·NodeJS 백엔드 개발, STT 결과를 다루는 데이터 파이프라인, 음성 AI(STT) 연동, 멀티 클라우드 운영과 고객 현장 적용을 함께 맡아 왔습니다.

- **AI Engineer**: 음성 안내 알림 서비스에서 STT 엔진 변경과 발송 로직 개선에 참여해 오·미발송률 약 75% 감소, 서비스 제공 시설 5배 확대에 기여했습니다.
  개인 프로젝트에서는 로컬 LLM·임베딩·벡터 검색으로 지식 검색 서비스를 만들고 있습니다.
- **Backend Developer**: FastAPI·Django·Flask·ExpressJS로 API를 설계·운영했습니다.
  공공 SaaS를 NCP 기반 MSA로 설계·출시하면서 공공 클라우드 보안 인증 심사의 기술 대응을 총괄했습니다.
- **Data Engineer**: STT 결과와 오·미발송 데이터를 분석하는 ETL 파이프라인을 단독 구축해 분석 리드타임을 약 25% 줄였습니다.
  MySQL → MariaDB 마이그레이션을 수행했고, MySQL·MongoDB와 OpenSearch 동기화, 검색 고도화에도 참여했습니다.
- **DevOps Engineer**: Azure, Naver Cloud Platform(NCP), On-Premise가 섞인 환경을 운영하며 CI/CD를 NCP DevTools(Source Commit/Build/Deploy)와 GitHub Actions로 구축했습니다.
  Prometheus·Grafana로 모니터링을 표준화하고, 장애 대응 체계를 세워 MTTR을 약 30% 줄였습니다.
- **FDE(Forward Deployed Engineer)**: 공공기관·전시 시설 등 고객 환경에 맞춰 서비스를 적용하고 운영했습니다.
  기관별 테넌시·접속 정책과 외부 협력사 시스템 연동을 구현했습니다.

## 주요 성과

실무 프로젝트에서 낸 성과입니다. 팀 프로젝트의 수치는 팀 성과이고, 역할은 담당 인원 가운데 제가 맡은 비중입니다.

| 성과 | 수치 | 프로젝트 | 역할 (인원) |
|:---|---:|:---|:---|
| 오·미발송률 감소 (STT 엔진 변경, 발송 로직 개선) | 약 75% 감소 | 음성 안내 알림 서비스 | 35% (1~4명) |
| 서비스 제공 시설 확대 | 5배 | 음성 안내 알림 서비스 | 35% (1~4명) |
| 분석 리드타임 단축 | 약 25% 단축 | 음성/언어 데이터 분석 파이프라인 | 100% (1명) |
| 등록 시간 단축 | 약 50% 단축 | 제작 플랫폼 현대화 | 30% (1~3명) |
| 작업 공정 단축 | 약 30% 단축 | 제작 플랫폼 현대화 | 30% (1~3명) |
| 검색 오탐률 감소 (OpenSearch 도입, 매핑/분석기 튜닝) | 약 30% 감소 | 제작 플랫폼 현대화 | 30% (1~3명) |
| 제작 효율 향상 | 약 2배 | 제작 플랫폼 초기 개발 | 55% (1~3명) |
| 장애 복구 시간(MTTR) 단축 | 약 30% 단축 | 장애 대응 체계 구축 | 100% (1명) |
| 모니터링 범위 확대 (서버 기준) | 4배로 확대 | 멀티 클라우드 모니터링 구축 | 65% (1~2명) |

## 실무 프로젝트

- **공공 MSA SaaS 플랫폼 구축** (2023.04 ~ 2024.09, 18개월) — Backend/Platform, DevOps(쿠버네티스·CI/CD), FDE(기관별 적용·인증 대응)  
  NCP VPC, NKS(Kubernetes) 위에서 B2G/B2B SaaS를 MSA로 설계·구현했고, 공공 클라우드 보안 인증 취득 과정의 기술 대응을 총괄했습니다.  
  테넌시 분리, 서킷 브레이커, API Gateway(인증/Rate-limit/Quota)를 구현하고, HPA(CPU/메모리)·PDB(minAvailable 80%)·Anti-Affinity로 가용성을 확보했습니다. 캐시는 Redis를 사용했습니다.  
  NCP DevTools로 승인 단계를 둔 CI/CD를 구성해 카나리·블루그린 배포와 롤백 절차를 적용했고, 백업 체계 표준화와 k6 성능 검증도 맡았습니다.  
  On-Premise에는 Harbor, Minikube, Docker 기반 K8s 테스트 환경을 따로 만들었습니다.

- **음성 안내 알림 서비스** (2021.07 ~ 2024.09, 39개월) — Backend/Platform, AI 연동(STT), FDE(다중이용시설 적용)  
  음성 수집 시스템과 STT 엔진을 연동해 음성 안내를 문자와 접근성 콘텐츠로 전달하는 서비스를 운영했습니다.  
  STT 엔진 변경, 발송 로직 개선, 메신저 알림 연동에 참여해 오·미발송률 약 75% 감소, 서비스 제공 시설 5배 확대에 기여했습니다.  
  DB 인덱스 최적화와 런타임 마이그레이션으로 처리 효율과 안정성을 높였습니다.

- **음성/언어 데이터 분석 파이프라인** (2022.08 ~ 2024.09, 26개월) — Data/Backend, AI 품질 분석(STT)  
  음성 파일과 STT 결과를 분석하는 cron 기반 ETL 파이프라인을 단독으로 구축했습니다.  
  오류 유형 분류·리포팅으로 분석 리드타임을 약 25% 단축하고, 오·미발송 원인을 상시 추적하는 체계를 만들었습니다.

- **제작 플랫폼 현대화** (2022.01 ~ 2023.04, 16개월) — Backend/Platform, Data(검색 동기화)  
  레거시 Django API를 재설계하고 데이터베이스를 MySQL에서 MariaDB로 마이그레이션했습니다. OpenSearch를 도입해 MySQL·MongoDB와 동기화했습니다.  
  Celery 비동기 처리와 Redis 캐싱을 더해 등록 시간 약 50% 단축, 작업 공정 약 30% 단축, 검색 오탐률 약 30% 감소에 기여했습니다.

<details>
<summary><b>다른 실무 프로젝트 6건 펼치기</b></summary>

- **장애 대응 체계 구축** (2024.01 ~ 2024.03, 3개월) — Owner, DevOps(장애 대응)  
  On-Premise, Azure, NCP에 분산된 서비스의 장애 유형을 분류하고 SEV 등급을 정의했습니다.  
  분류, 전파, 복구, 보고 절차를 문서화해 전사 공통 프로세스로 정착시키고 장애 복구 시간(MTTR)을 약 30% 단축했습니다.

- **접근성 전시 안내 서비스** (2020.07 ~ 2024.01) — Backend/Platform, FDE(전시 시설 적용·협력사 연동)  
  전시 시설용 안내 서비스 백엔드를 구축했습니다.  
  Django API를 ExpressJS로 리팩토링하고, Prometheus/Alertmanager 알림 체계와 Nginx 로드 밸런싱을 구축했습니다.  
  전사 공통 성능 기준(5xx 0.5% 미만, 캐시 히트율 85% 이상)을 적용해 검증했습니다.

- **접근성 재난 알림 서비스** (2021.04 ~ 2022.12, 21개월) — Backend/Platform  
  스마트폰과 웨어러블 기기에 재난 알림을 보내는 백엔드를 개발했습니다.  
  재난 경보(CAP) 전처리 서버, Watchdog, FCM 알림 서버를 구현하고 Azure에서 운영했습니다.

- **멀티 클라우드 모니터링 구축** (2021.09 ~ 2022.02, 2022.09 ~ 2023.06, 총 16개월) — Backend/Platform, DevOps(모니터링)  
  Azure, NCP, On-Premise 혼합 환경의 모니터링을 Prometheus, Grafana, Alertmanager와 클라우드 자체 모니터링으로 표준화했습니다.  
  Exporter(Node, Blackbox) 설치부터 대시보드, 알림 룰까지 구성해 모니터링 범위를 서버 기준 4배로 확대했습니다.

- **제작 플랫폼 초기 개발** (2019.05 ~ 2021.01, 21개월) — Backend/Platform  
  멀티미디어 제작 플랫폼을 AWS PoC에서 시작해 Azure 기반으로 이전했습니다.  
  제작물 CRUD, 태그/검색, 업로드/상태 관리 기능을 개발해 제작 효율을 약 2배 높였습니다.

- **유전체 변이 데이터 분석** (2014.01 ~ 2017.03, 39개월, 개발 경력과 별도) — Data/Research Assistant  
  공공 보건 연구기관에서 Python 스크립트로 대규모 유전체 데이터 전처리, 변이 어노테이션, 결과 검증을 공동 수행했습니다.

</details>

## 개인 프로젝트

Claude Code·Codex 같은 AI 코딩 에이전트와 사람이 같은 규칙으로 일하도록, AGENTS.md 기반 거버넌스와 검증 자동화를 개인 저장소 전반에 적용하고 있습니다.

- **[vault-related-notes](https://github.com/buenhyden/vault-related-notes)** (2026.11 ~ 현재, v0.6.0): 열린 노트와 의미가 가까운 노트를 Qdrant 색인에서 찾아 보여 주는 TypeScript 기반 Obsidian 플러그인입니다. Ollama 임베딩과 로컬 의미 검색 CLI를 연동하고, GitHub Actions로 CI와 릴리스를 자동화했습니다.
- **hy-home.llm-wiki** (2026.12 ~ 현재, 개발 중, 비공개 저장소): Git 저장소 문서를 수집·임베딩해 찾아 주는 지식 위키입니다. FastAPI·PostgreSQL 기반 API에 Ollama 임베딩과 Qdrant 벡터 검색을 단어 검색과 결합하고, 로컬 LLM으로 질문을 다른 검색어로 바꿔 찾습니다. 평가 질문 세트로 검색 품질을 측정합니다.
- **[hy-home.k8s](https://github.com/buenhyden/hy-home.k8s)** (2025.11 ~ 현재): k3d(k3s) 멀티노드 클러스터를 ArgoCD App-of-Apps·ApplicationSet으로 선언형 관리합니다. Traefik·MetalLB, External Secrets Operator·OpenBao로 시크릿을 Git 밖에서 주입합니다. Istio 서비스 메시(mTLS)·Kiali, Argo Rollouts 카나리 배포와 AnalysisTemplate 자동 판정, cert-manager 인증서 관리를 적용했습니다.
- **[hy-home.docker](https://github.com/buenhyden/hy-home.docker)** (2025.11 ~ 현재): 게이트웨이·인증·데이터·관측성·AI 등 13개 계층으로 나눈 Docker Compose 홈 인프라입니다. 이미지 태그 고정, cosign 서명, CI 품질 게이트와 CodeQL·Grype·SBOM 공급망 검사를 적용했습니다. pgBackRest·restic으로 Cloudflare R2 오프사이트 백업을 하고 PITR(시점 복구) 리허설을 통과했습니다. SearXNG·Crawl4AI·Firecrawl 검색 게이트웨이에 에이전트별 요청 한도를 두었습니다.

<details>
<summary><b>다른 개인 프로젝트 4건 펼치기</b></summary>

- **[buenhyden.github.io](https://github.com/buenhyden/buenhyden.github.io)** (2025.01 ~ 현재): Next.js·TypeScript 정적 내보내기로 만든 한국어·영어 기술 블로그입니다. 검색 색인 생성, 콘텐츠 검사, GitHub Pages 배포와 릴리스를 GitHub Actions로 자동화했습니다.
- **디자인 시스템** (2026.12 ~ 현재, 비공개 저장소): 디자인 토큰과 웹·모바일·데스크톱 UI를 npm 패키지로 배포합니다. 기술 블로그의 화면에도 이 패키지를 사용합니다.
- **[hy-home.Learned](https://github.com/buenhyden/hy-home.Learned)** (2025.11 ~ 현재): Python·uv 기반으로 날짜별 학습 노트와 실험을 다시 실행할 수 있게 관리합니다.
- **AI 에이전트 협업 프로젝트 템플릿** (2026.02 ~ 현재, 비공개 저장소): AGENTS.md·CLAUDE.md 진입점, Claude·Codex 어댑터, 문서 계약과 검증 스크립트를 CI와 연결한 SDLC 템플릿입니다. hy-home.llm-wiki도 이 템플릿으로 시작했습니다.

</details>

## 기술 스택

실무에서 사용한 기술입니다.

**Backend & API**  
![Python](https://img.shields.io/badge/Python-1C273B?style=flat-square&logo=python&logoColor=93B2D6) ![FastAPI](https://img.shields.io/badge/FastAPI-1C273B?style=flat-square&logo=fastapi&logoColor=93B2D6) ![Django](https://img.shields.io/badge/Django-1C273B?style=flat-square&logo=django&logoColor=93B2D6) ![Flask](https://img.shields.io/badge/Flask-1C273B?style=flat-square&logo=flask&logoColor=93B2D6) ![Node.js](https://img.shields.io/badge/Node.js-1C273B?style=flat-square&logo=node.js&logoColor=93B2D6) ![Express](https://img.shields.io/badge/Express-1C273B?style=flat-square&logo=express&logoColor=93B2D6) ![Sequelize](https://img.shields.io/badge/Sequelize-1C273B?style=flat-square&logo=sequelize&logoColor=93B2D6) ![Celery](https://img.shields.io/badge/Celery-1C273B?style=flat-square&logo=celery&logoColor=93B2D6)

**Cloud & Infrastructure**  
![NCP](https://img.shields.io/badge/Naver_Cloud-1C273B?style=flat-square&logo=naver&logoColor=93B2D6) ![Azure](https://img.shields.io/badge/Microsoft_Azure-1C273B?style=flat-square) ![Docker](https://img.shields.io/badge/Docker-1C273B?style=flat-square&logo=docker&logoColor=93B2D6) ![Kubernetes](https://img.shields.io/badge/Kubernetes-1C273B?style=flat-square&logo=kubernetes&logoColor=93B2D6) ![Harbor](https://img.shields.io/badge/Harbor-1C273B?style=flat-square&logo=harbor&logoColor=93B2D6) ![Nginx](https://img.shields.io/badge/Nginx-1C273B?style=flat-square&logo=nginx&logoColor=93B2D6) ![GitHub_Actions](https://img.shields.io/badge/GitHub_Actions-1C273B?style=flat-square&logo=githubactions&logoColor=93B2D6)

**Databases & Observability**  
![MySQL](https://img.shields.io/badge/MySQL-1C273B?style=flat-square&logo=mysql&logoColor=93B2D6) ![MariaDB](https://img.shields.io/badge/MariaDB-1C273B?style=flat-square&logo=mariadb&logoColor=93B2D6) ![MongoDB](https://img.shields.io/badge/MongoDB-1C273B?style=flat-square&logo=mongodb&logoColor=93B2D6) ![Redis](https://img.shields.io/badge/Redis-1C273B?style=flat-square&logo=redis&logoColor=93B2D6) ![OpenSearch](https://img.shields.io/badge/OpenSearch-1C273B?style=flat-square&logo=opensearch&logoColor=93B2D6) ![Prometheus](https://img.shields.io/badge/Prometheus-1C273B?style=flat-square&logo=prometheus&logoColor=93B2D6) ![Grafana](https://img.shields.io/badge/Grafana-1C273B?style=flat-square&logo=grafana&logoColor=93B2D6)

**Data Engineering & Analysis**  
![NumPy](https://img.shields.io/badge/NumPy-1C273B?style=flat-square&logo=numpy&logoColor=93B2D6) ![Pandas](https://img.shields.io/badge/Pandas-1C273B?style=flat-square&logo=pandas&logoColor=93B2D6) ![Pytest](https://img.shields.io/badge/Pytest-1C273B?style=flat-square&logo=pytest&logoColor=93B2D6) ![Jupyter](https://img.shields.io/badge/Jupyter-1C273B?style=flat-square&logo=jupyter&logoColor=93B2D6)

## 최신 기술 블로그

<!-- BLOG-POST-LIST:START -->
- [최악은 O, 최선은 Ω라고 외우면 틀린다](https://buenhyden.github.io/ko/entries/big-o-is-not-worst-case/) (2026-12-30)
- [기호를 지키려다 읽을 수 없게 만든 노트](https://buenhyden.github.io/ko/entries/keeping-symbols-readable/) (2026-12-30)
- [Git에 적은 상태와 클러스터가 어긋났을 때](https://buenhyden.github.io/ko/entries/gitops-reconciliation/) (2026-12-29)
- [99.9%라는 목표 앞에 먼저 정할 것](https://buenhyden.github.io/ko/entries/sli-slo-and-error-budgets/) (2026-12-29)
- [필드 하나를 바꿔도 소비자는 동시에 바뀌지 않는다](https://buenhyden.github.io/ko/entries/schema-evolution-compatibility/) (2026-12-25)
<!-- BLOG-POST-LIST:END -->

## 학습 중인 기술

실무 경험을 다듬으면서, 새로운 기술 영역을 병행 학습하고 있습니다.

<details>
<summary><b>학습 중인 기술 목록 펼치기</b></summary>

**AI & ML (AI Agents & LLMOps)**  
![Ollama](https://img.shields.io/badge/Ollama-1C273B?style=flat-square&logo=ollama&logoColor=93B2D6) ![Qdrant](https://img.shields.io/badge/Qdrant-1C273B?style=flat-square&logo=qdrant&logoColor=93B2D6) ![LangChain](https://img.shields.io/badge/LangChain-1C273B?style=flat-square&logo=langchain&logoColor=93B2D6) ![LangGraph](https://img.shields.io/badge/LangGraph-1C273B?style=flat-square&logo=langchain&logoColor=93B2D6) ![CrewAI](https://img.shields.io/badge/CrewAI-1C273B?style=flat-square&logo=crewai&logoColor=93B2D6) ![MCP](https://img.shields.io/badge/MCP-1C273B?style=flat-square&logo=anthropic&logoColor=93B2D6)
![PyTorch](https://img.shields.io/badge/PyTorch-1C273B?style=flat-square&logo=pytorch&logoColor=93B2D6) ![TensorFlow](https://img.shields.io/badge/TensorFlow-1C273B?style=flat-square&logo=tensorflow&logoColor=93B2D6) ![Hugging_Face](https://img.shields.io/badge/Hugging_Face-1C273B?style=flat-square&logo=huggingface&logoColor=93B2D6)

**Data & Streaming**  
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-1C273B?style=flat-square&logo=postgresql&logoColor=93B2D6) ![Kafka](https://img.shields.io/badge/Apache_Kafka-1C273B?style=flat-square&logo=apachekafka&logoColor=93B2D6) ![InfluxDB](https://img.shields.io/badge/InfluxDB-1C273B?style=flat-square&logo=influxdb&logoColor=93B2D6) ![Airflow](https://img.shields.io/badge/Apache_Airflow-1C273B?style=flat-square&logo=apacheairflow&logoColor=93B2D6) ![n8n](https://img.shields.io/badge/n8n-1C273B?style=flat-square&logo=n8n&logoColor=93B2D6) ![Polars](https://img.shields.io/badge/Polars-1C273B?style=flat-square&logo=polars&logoColor=93B2D6)

**Languages & Backend**  
![Java](https://img.shields.io/badge/Java-1C273B?style=flat-square&logo=openjdk&logoColor=93B2D6) ![Spring_Boot](https://img.shields.io/badge/Spring_Boot-1C273B?style=flat-square&logo=springboot&logoColor=93B2D6) ![Go](https://img.shields.io/badge/Go-1C273B?style=flat-square&logo=go&logoColor=93B2D6) ![Rust](https://img.shields.io/badge/Rust-1C273B?style=flat-square&logo=rust&logoColor=93B2D6)

**Frontend (Full-stack Path)**  
![React](https://img.shields.io/badge/React-1C273B?style=flat-square&logo=react&logoColor=93B2D6) ![Next.js](https://img.shields.io/badge/Next.js-1C273B?style=flat-square&logo=next.js&logoColor=93B2D6) ![TypeScript](https://img.shields.io/badge/TypeScript-1C273B?style=flat-square&logo=typescript&logoColor=93B2D6) ![Tailwind_CSS](https://img.shields.io/badge/Tailwind_CSS-1C273B?style=flat-square&logo=tailwindcss&logoColor=93B2D6) ![Zustand](https://img.shields.io/badge/Zustand-1C273B?style=flat-square&logo=react&logoColor=93B2D6)

**Advanced OPS & GitOps**  
![AWS](https://img.shields.io/badge/Amazon_AWS-1C273B?style=flat-square) ![ArgoCD](https://img.shields.io/badge/ArgoCD-1C273B?style=flat-square&logo=argo&logoColor=93B2D6) ![Istio](https://img.shields.io/badge/Istio-1C273B?style=flat-square&logo=istio&logoColor=93B2D6) ![Helm](https://img.shields.io/badge/Helm-1C273B?style=flat-square&logo=helm&logoColor=93B2D6) ![Traefik](https://img.shields.io/badge/Traefik-1C273B?style=flat-square&logo=traefikproxy&logoColor=93B2D6) ![OpenTofu](https://img.shields.io/badge/OpenTofu-1C273B?style=flat-square&logo=opentofu&logoColor=93B2D6) ![Terraform](https://img.shields.io/badge/Terraform-1C273B?style=flat-square&logo=terraform&logoColor=93B2D6) ![OpenBao](https://img.shields.io/badge/OpenBao-1C273B?style=flat-square&logo=vault&logoColor=93B2D6) ![Loki](https://img.shields.io/badge/Loki-1C273B?style=flat-square&logo=grafana&logoColor=93B2D6) ![MinIO](https://img.shields.io/badge/MinIO-1C273B?style=flat-square&logo=minio&logoColor=93B2D6)

**Auth & Security**  
![Keycloak](https://img.shields.io/badge/Keycloak-1C273B?style=flat-square&logo=keycloak&logoColor=93B2D6) ![OAuth2_Proxy](https://img.shields.io/badge/OAuth2_Proxy-1C273B?style=flat-square&logo=auth0&logoColor=93B2D6)

</details>

<details>
<summary><b>학습 주제와 목표 펼치기</b></summary>

**AI / ML & LLMOps**

| 학습 주제 | 목표 |
|:---|:---|
| Ollama + Qdrant 의미 검색 | 질의 재작성과 평가 질문 세트로 검색 품질 개선 |
| LangChain + LangGraph | 로컬 AI 에이전트 구축 |
| MCP(Model Context Protocol) | 도구 통합 및 에이전트 오케스트레이션 |
| PyTorch / Hugging Face | 파인튜닝 실험 및 모델 서빙 기초 이해 |
| MLflow / Weights & Biases | 실험 추적 및 모델 관리(MLOps) |

**Data Engineering**

| 학습 주제 | 목표 |
|:---|:---|
| Apache Kafka + Schema Registry | 이벤트 중심 아키텍처(EDA) 직접 구현 |
| Apache Airflow ETL 파이프라인 | DAG 기반 스케줄링 및 데이터 워크플로우 설계 |
| Polars/Pandas 기반 데이터 변환 | 고성능 데이터 처리 및 분석 자동화 |
| dbt(Data Build Tool) | 데이터 변환 계층 코드화 및 테스트 |

**Backend 심화**

| 학습 주제 | 목표 |
|:---|:---|
| Go & Java/Spring Boot | 멀티 언어 백엔드 역량 확장 |
| gRPC + Protocol Buffers | 서비스 간 고성능 통신 패턴 실험 |
| 비동기 처리(Celery, Redis Queue) | 성능 한계치 테스트 및 최적화 |
| Clean Architecture / DDD | 도메인 중심 설계 원칙 적용 |

**DevOps & GitOps**

| 학습 주제 | 목표 |
|:---|:---|
| ArgoCD + Helm 기반 GitOps 워크플로우 | 개인 클러스터에 Argo Rollouts Blue-Green 적용 (Canary는 적용 완료) |
| OpenTofu(Terraform 대체)로 인프라 코드화 | 홈 인프라부터 IaC 패턴 정립, Terraform은 개인 학습 |
| GitHub Actions / NCP DevTools 고도화 | 테스트 → 빌드 → 배포 완전 자동화 |
| Kubernetes Operator 패턴 | CRD 기반 커스텀 리소스 운영 |

**Infrastructure & DB**

| 학습 주제 | 목표 |
|:---|:---|
| PostgreSQL HA(Patroni/pg_auto_failover) | 실전 운영 패턴 및 Failover 검증 |
| Redis Cluster 모드 | 장애 시나리오별 복구 전략 수립 |
| MinIO + Harbor | Private Registry/Object Storage 자체 구축 |
| InfluxDB / TimeSeries DB | 시계열 데이터 관리 및 쿼리 최적화 |

**Observability**

| 학습 주제 | 목표 |
|:---|:---|
| OpenTelemetry 기반 분산 추적 | Distributed Tracing 표준 도입 |
| Loki + Tempo + Alloy 스택 | 로그/트레이스 연계 분석 파이프라인 구축 |
| SLO/SLI 정의 & Error Budget | 장애 대응 체계 정량화 |
| eBPF 기반 관찰 | 커널 레벨 성능 가시성 확보 |

**Frontend (풀스택 확장)**

| 학습 주제 | 목표 |
|:---|:---|
| Next.js App Router + TypeScript | 실제 서비스 수준 UI 구현 |
| React Query + Zustand | 서버 상태 관리 패턴 학습 |
| API Contract 설계 | UX 관점에서 백엔드 API 설계 훈련 |

</details>

## GitHub 활동

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile/stats-dark.svg" />
  <img height="165" alt="buenhyden의 GitHub 통계: 커밋, PR, 이슈, 스타 수" src="./profile/stats-light.svg" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile/top-langs-dark.svg" />
  <img height="165" alt="buenhyden의 공개 저장소에서 많이 쓰는 언어" src="./profile/top-langs-light.svg" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-activity-graph-sigma-two.vercel.app/graph?username=buenhyden&hide_border=true&custom_title=Contribution%20Graph&bg_color=0B0F17&title_color=E2E8F0&color=A0AFC2&line=93B2D6&point=A0AFC2" />
  <img width="100%" alt="최근 31일 GitHub 활동 그래프" src="https://github-readme-activity-graph-sigma-two.vercel.app/graph?username=buenhyden&hide_border=true&custom_title=Contribution%20Graph&bg_color=FAF8F5&title_color=1C1917&color=57534E&line=8B6B4A&point=57534E" />
</picture>

</div>

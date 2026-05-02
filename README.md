# ⚡ NexusTask - Gerenciador de Tarefas com Design Patterns

Uma aplicação completa de gerenciamento de tarefas (To-Do List) desenvolvida com Flask e Bootstrap, utilizando **4 padrões de projeto GoF (Gang of Four)**.

---

## 📋 Funcionalidades Principais

- ✅ Criar tarefas com título, descrição, prioridade e categoria
- ✅ Marcar tarefas como concluídas/desfeitas
- ✅ Excluir tarefas
- ✅ Ordenar tarefas por:
  - Prioridade (alta → baixa)
  - Data (mais recente → mais antiga)
  - Categoria (A-Z)
- ✅ Interface futurista com tema escuro e efeitos neon

---

## 🏗️ Padrões de Projeto Utilizados

O projeto implementa **4 padrões de projeto GoF** de forma integrada:

### 1. **Factory Method** (Criacional)
**Arquivo**: `app/patterns/factory.py`

**Objetivo**: Centralizar a criação de objetos `Task`, garantindo consistência e validação.

**Implementação**:
- `TaskCreator`: Classe abstrata que define o método `create_task()`
- `ConcreteTaskCreator`: Implementação concreta que cria tarefas com:
  - IDs sequenciais automáticos
  - Validação de prioridade (low/medium/high)
  - Valores padrão para campos opcionais

**Benefícios**:
- Evita criação "bagunçada" de objetos nas rotas
- Facilita manutenção (mudanças em como tarefas são criadas são centralizadas)
- Garante que todas as tarefas sigam o mesmo padrão

---

### 2. **Strategy** (Comportamental)
**Arquivo**: `app/patterns/strategy.py`

**Objetivo**: Permitir diferentes algoritmos de ordenação para as tarefas, sem alterar o código principal.

**Implementação**:
- `SortStrategy`: Interface abstrata com método `sort()`
- `PrioritySortStrategy`: Ordena por prioridade (alta → média → baixa)
- `DateSortStrategy`: Ordena por data de criação (mais recente → mais antiga)
- `CategorySortStrategy`: Ordena por categoria (A-Z)
- `TaskSorter`: Classe que utiliza uma estratégia para ordenar tarefas

**Benefícios**:
- Fácil adição de novos métodos de ordenação
- Algoritmos podem ser trocados em tempo de execução
- Separação de responsabilidades (cada estratégia é independente)

---

### 3. **Observer** (Comportamental)
**Arquivo**: `app/patterns/observer.py`

**Objetivo**: Notificar interessados sobre eventos que ocorrem com as tarefas (criação, atualização, exclusão).

**Implementação**:
- `TaskObserver`: Interface abstrata com método `update()`
- `TaskSubject`: Classe que gerencia observadores e notifica-os sobre eventos
- `LoggingObserver`: Registra eventos no console
- `NotificationObserver`: Simula notificações para o usuário

**Eventos Monitorados**:
- Tarefa criada
- Tarefa marcada como concluída
- Tarefa marcada como incompleta
- Tarefa excluída

**Benefícios**:
- Desacoplamento entre produtores e consumidores de eventos
- Fácil adição de novos observadores (ex: enviar e-mails, integrações com APIs)
- Observers reagem automaticamente aos eventos

---

### 4. **Facade** (Estrutural)
**Arquivo**: `app/patterns/facade.py`

**Objetivo**: Fornecer uma interface simplificada para todo o sistema, escondendo sua complexidade.

**Implementação**:
- `TaskFacade`: Classe que unifica o acesso a:
  - Repositório de tarefas (`TaskRepository`)
  - Factory de tarefas (`ConcreteTaskCreator`)
  - Sorter de tarefas (`TaskSorter`)
  - Subject de observadores (`TaskSubject`)

**Métodos Disponíveis**:
- `create_task()`: Cria uma nova tarefa
- `get_all_tasks()`: Retorna todas as tarefas (já ordenadas)
- `get_task_by_id()`: Busca uma tarefa pelo ID
- `toggle_task_completion()`: Marca/desmarca tarefa como concluída
- `delete_task()`: Exclui uma tarefa

**Benefícios**:
- Rotas Flask ficam extremamente simples
- Complexidade do sistema é escondida
- Ponto único de entrada para operações com tarefas

---

## 📁 Estrutura do Projeto

```
appas/
├── app/
│   ├── __init__.py              # Factory do aplicativo Flask
│   ├── models/
│   │   └── task.py              # Modelo Task e repositório
│   ├── patterns/
│   │   ├── factory.py           # Factory Method
│   │   ├── strategy.py          # Strategy Pattern
│   │   ├── observer.py          # Observer Pattern
│   │   └── facade.py            # Facade Pattern
│   ├── routes/
│   │   └── api.py               # Rotas da API REST
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css        # Estilos futuristas dark theme
│   │   └── js/
│   │       └── app.js           # Lógica do frontend
│   └── templates/
│       └── index.html           # Interface do usuário (Bootstrap)
├── run.py                       # Arquivo de inicialização
├── requirements.txt             # Dependências do projeto
└── README.md                    # Este arquivo
```

---

## 🚀 Como Executar

### 1. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2. Iniciar o Servidor
```bash
python run.py
```

### 3. Acessar a Aplicação
Abrir no navegador: `http://127.0.0.1:5000`

---

## 🔌 API Endpoints

### Listar Tarefas
```
GET /api/tasks?sort_by=<prioridade|date|category>
```

### Criar Tarefa
```
POST /api/tasks
Content-Type: application/json

{
  "title": "Título da tarefa",
  "description": "Descrição (opcional)",
  "priority": "medium",
  "category": "Geral"
}
```

### Marcar/Desmarcar Tarefa como Concluída
```
PUT /api/tasks/<task_id>/toggle
```

### Excluir Tarefa
```
DELETE /api/tasks/<task_id>
```

---

## 🎨 Frontend: Tema Futurista Escuro

O frontend conta com:
- Gradientes animados
- Efeitos neon (ciano, roxo, rosa)
- Fontes futuristas (Orbitron e Rajdhani)
- Transições suaves
- Cards com glassmorphism (efeito de vidro)
- Indicadores de prioridade com barras luminosas
- Botões com efeitos de hover incríveis

---

## 🛠️ Tecnologias Utilizadas

- **Backend**: Flask 3.0.0
- **Frontend**: Bootstrap 5.3.2
- **Linguagem**: Python 3.x
- **Armazenamento**: Memória (in-memory storage)

---

## 📚 Aprendizados

Este projeto demonstra na prática:
1. Como aplicar padrões de projeto em um cenário real
2. Como integrar múltiplos padrões de forma coesa
3. Como organizar um projeto Flask com boas práticas
4. Como criar interfaces modernas e responsivas

---

## 👨‍💻 Autor: Luana Zenha

Desenvolvido para fins educacionais, demonstrando a aplicação de padrões de projeto em um sistema funcional.

dataset = [
    (["adicione", "um", "evento", "na", "sexta", "feira", "na", "faculdade"],
    ["acao", "O", "O", "O", "data", "data", "O", "esfera"]),

    (["remova", "a", "tarefa", "da", "faculdade", "de", "amanhã"],
    ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["procure", "evento", "no", "trabalho"],
    ["acao", "O", "O", "esfera"]),

    (["crie", "um", "nova", "reunião", "no", "dia", "10/8"],
    ["acao", "O", "O", "O", "O", "data", "data"]),

    (["preciso", "adicionar", "um", "evento", "amanhã", "de", "noite"],
    ["O", "acao", "O", "O", "data", "O", "data"]),

    (["agende", "uma", "tarefa", "pessoal", "no", "sabado"],
    ["acao", "O", "O", "esfera", "O", "data"]),

    (["marcar", "consulta", "de", "saúde", "para", "sexta-feira"],
    ["acao", "O", "O", "esfera", "O", "data"]),

    (["adicione", "um", "lembrete", "pessoal", "hoje"],
    ["acao", "O", "O", "esfera", "data"]),

    (["anote", "a", "entrega", "de", "trabalho", "na", "segunda"],
    ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["quero", "criar", "um", "evento", "recorrente", "toda", "quarta"],
    ["O", "acao", "O", "O", "O", "data", "data"]),

    (["insira", "um", "almoço", "de", "trabalho", "amanhã"],
    ["acao", "O", "O", "O", "esfera", "data"]),

    (["registre", "um", "compromisso", "para", "o", "dia", "25", "de", "dezembro"],
    ["acao", "O", "O", "O", "O", "O", "data", "O", "data"]),

    (["crie", "um", "alarme", "para", "as", "6h", "da", "manhã"],
    ["acao", "O", "O", "O", "O", "data", "data", "data"]),

    (["coloque", "uma", "reunião", "de", "trabalho", "para", "depois", "de", "amanhã"],
    ["acao", "O", "O", "O", "esfera", "O", "data", "data", "data"]),

    (["gostaria", "de", "agendar", "a", "entrega", "de", "trabalho", "para", "o", "fim", "de", "semana"],
    ["O", "O", "acao", "O", "O", "O", "esfera", "O", "O", "data", "data", "data"]),

    (["definir", "um", "evento", "pessoal", "no", "proximo", "sabado"],
    ["acao", "O", "O", "esfera", "O", "data", "data"]),

    (["adicione", "um", "lembrete", "pessoal", "para", "hoje"],
    ["acao", "O", "O", "esfera", "O", "data"]),

    (["adicione", "uma", "tarefa", "da", "faculdade", "na", "terça"],
    ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["crie", "uma", "reunião", "de", "trabalho", "para", "amanhã"],
    ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["marcar", "um", "horario", "de", "trabalho", "na", "proxima", "semana"],
    ["acao", "O", "O", "O", "esfera", "O", "data", "data"]),

    (["agendar", "pagamento", "pessoal", "para", "o", "dia", "5"],
    ["acao", "O", "esfera", "O", "O", "O", "data"]),

    (["insira", "um", "lembrete", "de", "saúde", "para", "hoje"],
    ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["anote", "um", "evento", "pessoal", "na", "sexta", "à", "noite"],
    ["acao", "O", "O", "esfera", "O", "data", "data", "data"]),

    (["crie", "uma", "tarefa", "de", "trabalho"],
    ["acao", "O", "O", "O", "esfera"]),

    (["adicionar", "uma", "call", "de", "trabalho", "às", "11h"],
    ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["marque", "um", "evento", "pessoal", "para", "o", "domingo", "de", "manhã"],
    ["acao", "O", "O", "esfera", "O", "O", "data", "data", "data"]),

    (["agende", "uma", "tarefa", "pessoal", "para", "amanhã"],
    ["acao", "O", "O", "esfera", "O", "data"]),

    (["novo", "lembrete", "pessoal", "para", "o", "dia", "12"],
    ["acao", "acao", "esfera", "O", "O", "O", "data"]),

    (["delete", "todos", "os", "lembretes", "de", "hoje"],
    ["acao", "O", "O", "O", "O", "data"]),

    (["quero", "remover", "a", "reunião", "recorrente", "das", "quartas"],
    ["O", "acao", "O", "O", "O", "O", "data"]),

    (["apague", "a", "tarefa", "pessoal"],
    ["acao", "O", "O", "esfera"]),

    (["exclua", "o", "evento", "de", "trabalho"],
    ["acao", "O", "O", "O", "esfera"]),

    (["remova", "o", "compromisso", "do", "dia", "15"],
    ["acao", "O", "O", "O", "O", "data"]),

    (["cancele", "tudo", "marcado", "para", "o", "proximo", "feriado"],
    ["acao", "O", "O", "O", "O", "data", "data"]),

    (["tire", "o", "lembrete", "pessoal"],
    ["acao", "O", "O", "esfera"]),

    (["delete", "o", "evento", "pessoal", "da", "agenda"],
    ["acao", "O", "O", "esfera", "O", "O"]),

    (["apague", "o", "compromisso", "de", "hoje"],
    ["acao", "O", "O", "O", "data"]),

    (["remova", "a", "tarefa", "pessoal"],
    ["acao", "O", "O", "esfera"]),

    (["excluir", "todos", "os", "eventos", "de", "trabalho"],
    ["acao", "O", "O", "O", "O", "esfera"]),

    (["cancele", "a", "reserva", "pessoal", "para", "sabadoo"],
    ["acao", "O", "O", "esfera", "O", "data"]),

    (["quero", "modificar", "o", "lembrete", "de", "trabalho"],
    ["O", "acao", "O", "O", "O", "esfera"]),

    (["edite", "a", "reunião", "de", "trabalho"],
    ["acao", "O", "O", "O", "esfera"]),

    (["corrija", "a", "data", "do", "pagamento", "pessoal", "para", "amanhã"],
    ["acao", "O", "O", "O", "O", "esfera", "O", "data"]),

    (["mude", "o", "evento", "de", "trabalho"],
    ["acao", "O", "O", "O", "esfera"]),

    (["remarque", "meu", "almoço", "de", "trabalho", "para", "hoje"],
    ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["altere", "o", "compromisso", "de", "trabalho"],
    ["acao", "O", "O", "O", "esfera"]),

    (["mude", "a", "reunião", "de", "trabalho", "de", "amanhã"],
    ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["atualize", "a", "tarefa", "de", "trabalho"],
    ["acao", "O", "O", "O", "esfera"]),

    (["preciso", "mudar", "o", "encontro", "de", "trabalho", "de", "amanhã"],
    ["O", "acao", "O", "O", "O", "esfera", "O", "data"]),

    (["buscar", "por", "evento", "pessoal"],
    ["acao", "O", "O", "esfera"]),

    (["quando", "é", "minha", "proxima", "consulta", "de", "saúde"],
    ["O", "O", "O", "O", "O", "O", "esfera"]),

    (["mostre-me", "os", "eventos", "de", "trabalho"],
    ["acao", "O", "O", "O", "esfera"]),

    (["tenho", "algo", "agendado", "para", "o", "proximo", "feriado"],
    ["O", "O", "O", "O", "O", "data", "data"]),

    (["qual", "minha", "primeira", "reunião", "de", "trabalho", "de", "amanhã"],
    ["O", "O", "O", "O", "O", "esfera", "O", "data"]),

    (["liste", "as", "tarefas", "não", "concluídas"],
    ["acao", "O", "O", "O", "O"]),

    (["procure", "por", "almoço", "de", "trabalho", "na", "agenda"],
    ["acao", "O", "O", "O", "esfera", "O", "O"]),

    (["ver", "meus", "compromissos", "dos", "proximos", "7", "dias"],
    ["acao", "O", "O", "O", "data", "data", "data"]),

    (["checar", "minha", "disponibilidade", "na", "quinta", "de", "manhã"],
    ["acao", "O", "O", "O", "data", "data", "data"]),

    (["quais", "eventos", "eu", "tenho", "no", "proximo", "fim", "de", "semana"],
    ["O", "O", "O", "O", "O", "data", "data", "data", "data"]),

    (["mostre", "a", "reunião", "de", "trabalho", "das", "15h"],
    ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["o", "que", "tenho", "agendado", "de", "trabalho"],
    ["O", "O", "O", "O", "O", "esfera"]),

    (["minha", "agenda", "esta", "livre", "amanhã", "depois", "do", "almoço"],
    ["O", "O", "O", "O", "data", "data", "data", "data"]),

    (["procure", "por", "tarefas", "de", "trabalho"],
    ["acao", "O", "O", "O", "esfera"]),

    (["quando", "foi", "o", "último", "evento", "que", "adicionei"],
    ["O", "O", "O", "O", "O", "O", "O"]),

    (["liste", "os", "eventos", "pessoais", "deste", "mês"],
    ["acao", "O", "O", "esfera", "data", "data"]),

    (["adicione", "uma", "reunião", "com", "cliente", "na", "quinta"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["remova", "o", "lembrete", "de", "hoje"],
     ["acao", "O", "O", "O", "data"]),

    (["procure", "eventos", "pessoais", "da", "semana"],
     ["acao", "O", "esfera", "O", "data"]),

    (["crie", "uma", "tarefa", "de", "faculdade", "para", "amanhã"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["agende", "um", "almoço", "de", "trabalho", "na", "sexta-feira"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["marque", "uma", "reunião", "com", "fornecedor", "na", "terça"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["adicione", "um", "compromisso", "pessoal", "para", "o", "fim", "de", "semana"],
     ["acao", "O", "O", "esfera", "O", "O", "data", "data", "data"]),

    (["delete", "o", "evento", "recorrente", "de", "toda", "quarta"],
     ["acao", "O", "O", "O", "O", "O", "data"]),

    (["edite", "o", "lembrete", "de", "hoje"],
     ["acao", "O", "O", "O", "data"]),

    (["corrija", "a", "data", "do", "evento", "para", "amanhã"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["mude", "a", "reunião", "de", "trabalho", "para", "terça-feira"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["insira", "uma", "tarefa", "pessoal", "para", "hoje"],
     ["acao", "O", "O", "esfera", "O", "data"]),

    (["registre", "uma", "consulta", "de", "saúde", "para", "amanhã"],
     ["acao", "O", "O", "esfera", "O", "data", "data"]),

    (["adicione", "um", "evento", "de", "trabalho", "para", "sexta-feira"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["cancele", "o", "compromisso", "pessoal", "de", "sabado"],
     ["acao", "O", "O", "esfera", "O", "data"]),

    (["marque", "uma", "reunião", "de", "projeto", "para", "amanhã"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["listar", "todos", "os", "lembretes", "de", "hoje"],
     ["acao", "O", "O", "O", "O", "data"]),

    (["busque", "por", "tarefas", "de", "trabalho", "da", "semana"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["adicione", "um", "alarme", "para", "as", "7h", "da", "manhã"],
     ["acao", "O", "O", "O", "O", "data", "O", "data"]),

    (["delete", "todos", "os", "eventos", "de", "trabalho", "do", "mês"],
     ["acao", "O", "O", "O", "O", "esfera", "O", "data"]),

    (["corrija", "o", "lembrete", "de", "hoje", "para", "14h"],
     ["acao", "O", "O", "O", "data", "O", "data"]),

    (["mude", "o", "evento", "pessoal", "para", "amanhã"],
     ["acao", "O", "O", "esfera", "O", "data"]),

    (["adicione", "uma", "reunião", "de", "trabalho", "na", "quarta-feira"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["agende", "uma", "consulta", "médica", "para", "terça-feira"],
     ["acao", "O", "O", "esfera", "O", "data"]),

    (["remova", "a", "tarefa", "de", "amanhã"],
     ["acao", "O", "O", "O", "data"]),

    (["listar", "eventos", "pessoais", "do", "mês"],
     ["acao", "O", "esfera", "O", "data"]),

    (["procure", "uma", "reunião", "de", "projeto"],
     ["acao", "O", "O", "O", "esfera"]),

    (["edite", "o", "compromisso", "de", "trabalho", "para", "sexta-feira"],
     ["acao", "O", "O", "O", "esfera", "O", "data"]),

    (["adicione", "uma", "tarefa", "pessoal", "para", "amanhã"],
     ["acao", "O", "O", "esfera", "O", "data"])
]


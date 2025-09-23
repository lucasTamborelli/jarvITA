from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

import joblib
import os



# Dados de treino de EXEMPLO que a gente vai ter que ter
# Lista de textos (comandos do usuário)
textos = [
    # --- Categoria: CRIAR ---
    "crie um nova reunião no dia 10/8",
    "preciso adicionar um evento amanhã de noite",
    "agende uma tarefa para limpar a casa no sábado",
    "marcar consulta no dentista para sexta-feira às 15h",
    "adicione um lembrete: ligar para minha mãe hoje",
    "anote aí: entregar o relatório de vendas na segunda",
    "quero criar um evento recorrente toda quarta às 10h",
    "insira na minha agenda: almoço com o cliente amanhã ao meio-dia",
    "registrar um novo compromisso para o dia 25 de dezembro",
    "por favor, crie um alarme para as 6h da manhã",
    "coloque na minha agenda uma reunião de equipe para depois de amanhã",
    "gostaria de agendar a entrega do projeto para o fim da semana",
    "definir um novo evento: 'Festa de Aniversário' no próximo sábado",
    "lembrete: comprar pão na volta pra casa",
    "adicione a tarefa 'estudar para a prova de cálculo' na terça",
    "crie um compromisso chamado 'Reunião de Alinhamento' para amanhã",
    "preciso marcar um horário com o gerente na próxima semana",
    "agendar pagamento da conta de luz para o dia 5",
    "insira um lembrete para eu tomar o remédio às 20h",
    "anote um evento: Jantar com amigos na sexta à noite",
    "crie uma tarefa com o título 'Revisar apresentação'",
    "adicionar na agenda: call com o time de produto às 11h",
    "marque um evento pessoal para o domingo de manhã",
    "agende aí: buscar o terno na lavanderia amanhã",
    "novo lembrete: aniversário do Carlos no dia 12",

    # --- Categoria: EXCLUIR ---
    "remova essa tarefa de amanha",
    "apague tudo sobre a faculdade",
    "exclua o evento das 14h de hoje",
    "cancele a reunião com o fornecedor",
    "preciso remover o lembrete de 'comprar leite'",
    "delete o compromisso de sexta-feira",
    "quero apagar a tarefa 'entregar relatório'",
    "limpe todos os eventos da minha agenda de amanhã",
    "pode tirar a consulta médica da minha agenda?",
    "excluir o último evento que eu criei",
    "remova o alarme das 7h",
    "não preciso mais do compromisso de hoje à tarde, pode apagar",
    "cancele minha aula de inglês de quinta-feira",
    "delete todos os lembretes de hoje",
    "quero remover a reunião recorrente das quartas",
    "apague a tarefa com o nome 'Lavar o carro'",
    "exclui o evento de almoço em equipe",
    "remova o compromisso agendado para o dia 15",
    "cancele tudo que estiver marcado para o próximo feriado",
    "tire o lembrete de pagamento da fatura",
    "delete o evento 'Happy Hour' da agenda",
    "apague o compromisso das 9h da manhã",
    "remova a tarefa de 'fazer compras'",
    "excluir todos os eventos relacionados ao projeto 'Alfa'",
    "cancele a reserva do restaurante para sábado",

    # --- Categoria: EDITAR ---
    "modifique la data da lista de física para domingo",
    "corrija o área do evento para faculdade",
    "altere o horário da reunião de amanhã para as 11h",
    "mude o título da tarefa para 'Revisar documento final'",
    "remarque a consulta do dia 20 para o dia 22",
    "atualize a localização do evento para a sala de conferências",
    "adiar o compromisso das 16h em uma hora",
    "antecipe a entrega da tarefa de sexta para quinta",
    "mude a descrição do evento de aniversário",
    "altere o alarme de 6h para 6h30",
    "quero modificar o lembrete de 'ligar para o cliente'",
    "edite a reunião de equipe, adicione o João como participante",
    "corrija a data do pagamento da conta para amanhã",
    "mude o evento de 'privado' para 'público'",
    "remarque meu almoço de negócios para as 13h",
    "altere o nome do compromisso para 'Discussão de Orçamento'",
    "a reunião de amanhã não será mais às 9h, mude para as 10h",
    "atualize o status da tarefa 'fazer relatório' para 'concluído'",
    "preciso mudar o local do encontro de amanhã",
    "edite a tarefa e aumente a prioridade para alta",
    "modifique o evento recorrente para terminar no próximo mês",
    "altere o horário da minha aula de piano para as 18h",
    "remarque o dentista da semana que vem para a próxima",
    "mude a tarefa 'planejar viagem' para a próxima segunda",
    "corrija o horário do meu voo no calendário",

    # --- Categoria: PROCURAR ---
    "O que eu tenho que fazer essa semana?",
    "Tenho compromisso na sexta?",
    "mostre minha agenda para amanhã",
    "quais são minhas tarefas para hoje?",
    "procure por reuniões com o time de marketing",
    "liste todos os meus compromissos de outubro",
    "o que está marcado para hoje à tarde?",
    "verifique se tenho algo às 17h amanhã",
    "me diga quais são os meus lembretes ativos",
    "buscar pelo evento 'Aniversário da Carla'",
    "quando é minha próxima consulta médica?",
    "mostre-me todos os eventos da categoria 'trabalho'",
    "tenho alguma coisa agendada para o próximo feriado?",
    "qual é a minha primeira reunião de amanhã?",
    "liste as tarefas que eu ainda não concluí",
    "procure na minha agenda por 'almoço'",
    "ver meus compromissos dos próximos 7 dias",
    "checar minha disponibilidade na quinta de manhã",
    "quais eventos eu tenho no próximo fim de semana?",
    "mostre a pauta da reunião das 15h",
    "o que eu tenho agendado com o 'Cliente X'?",
    "me diga se a minha agenda está livre amanhã depois do almoço",
    "procure por tarefas com alta prioridade",
    "quando foi o último evento que adicionei?",
    "liste os aniversários deste mês"
]

# Lista de rótulos (labels) correspondentes
labels = [
    # --- Categoria: CRIAR ---
    "criar", "criar", "criar", "criar", "criar", "criar", "criar", "criar",
    "criar", "criar", "criar", "criar", "criar", "criar", "criar", "criar",
    "criar", "criar", "criar", "criar", "criar", "criar", "criar", "criar",
    "criar",

    # --- Categoria: EXCLUIR ---
    "excluir", "excluir", "excluir", "excluir", "excluir", "excluir",
    "excluir", "excluir", "excluir", "excluir", "excluir", "excluir",
    "excluir", "excluir", "excluir", "excluir", "excluir", "excluir",
    "excluir", "excluir", "excluir", "excluir", "excluir", "excluir",
    "excluir",

    # --- Categoria: EDITAR ---
    "editar", "editar", "editar", "editar", "editar", "editar", "editar",
    "editar", "editar", "editar", "editar", "editar", "editar", "editar",
    "editar", "editar", "editar", "editar", "editar", "editar", "editar",
    "editar", "editar", "editar", "editar",

    # --- Categoria: PROCURAR ---
    "procurar", "procurar", "procurar", "procurar", "procurar", "procurar",
    "procurar", "procurar", "procurar", "procurar", "procurar", "procurar",
    "procurar", "procurar", "procurar", "procurar", "procurar", "procurar",
    "procurar", "procurar", "procurar", "procurar", "procurar", "procurar",
    "procurar"
]


modelo = Pipeline([
    ('tfidf', TfidfVectorizer(stop_words=None, ngram_range=(1,2))),
    ('clf', LogisticRegression(max_iter=500))
])

# Treinar
modelo.fit(textos, labels)
if os.path.exists("modelo_classificador.pkl"):
    modelo = joblib.load("modelo_classificador.pkl")
else:
    modelo.fit(textos, labels)
    joblib.dump(modelo, "modelo_classificador.pkl")

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
X_train, X_test, y_train, y_test = train_test_split(textos, labels, test_size=0.6, random_state=42)
y_pred = modelo.predict(X_test)
print(classification_report(y_test, y_pred))

while True:
    comando = input("\nModelo ta OK! Mande um comando\n")
    classf = modelo.predict([comando])
    print("Modelo classificou em:", classf)
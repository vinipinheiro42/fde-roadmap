# Delta

O Delta, em uma frase:

O atendente ainda abre tres telas para dizer o status da contestacao e se o legado classificou o caso como fraude.

O que o produto ja faz:

Consulta pontual em cada sistema, cada um com sua tela.

A menor ponte que fecha o Delta, sem migrar os sistemas do cliente:

Um adapter REST na frente do SOAP, uma consulta SQL com RLS, um retriever da politica e um orquestrador que junta as tres respostas e a classificacao gravada.

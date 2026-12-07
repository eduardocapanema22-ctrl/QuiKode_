# QuiKode_
Produzido por Eduardo Capanema, 7/12/2026
APC - Computação(Licenciatura) - UNB

Este é um protótipo de aplicativo, feito para expandir o espaço do estudo de APC em python. 
O QuiKode é um app para dispositivos móveis com interface simples e direta, feita para revisão de conteúdos de programação em python. O objetivo é trazer uma plataforma para celular que permita com que o usuário faça exercícios de forma mais descompromissada e em contextos diversos, como dentro de um ônibus, esperando em uma fila, ou simplesmente quando estiver longe de um computador.
Até o momento, existem 16 exercícios, sobre strings e iterações.

Como funciona?

Hospedado em um servidor ofertado pela plataforma Render, há um juiz. A função do juiz é ler o código do aluno e devolver a avaliação, que separei em três possibilidades: Erro de execução (quando o interpretador envia alguma mensagem de erro), Erro de interpretação (quando o programa não entrega o que foi pedido, mas foi executado pelo juiz) e o Acerto (Programa entrega o esperado).O juiz realiza 6 testes por questão. O usuário tem total liberdade de começar e sair de uma questão, independentemente do seu sucesso ou não na questão.  
Todo o backend está hospedado no servidor, mas o frontend foi realizado no Appinventor. Esta é uma plataforma para prototipagem de aplicativos e provas de conceito, o que veio de encontro direto com o objetivo deste projeto. Resumidamente, o appinventor acessa a url com o número da questão selecionada pelo usuário, e recebe o enunciado e o pré-código. Depois, ao enviar o código para a API, ele recebe desta vez, o feedback.  

Como utilizar?



# QuiKode_

# SO-Res • Método de preparação para residência
Versão 1.0

Esta pasta funciona de forma independente do aplicativo. Não requer instalação, servidor nem acesso a informações pessoais.

1. Inicie uma conversa com um assistente capaz de ler arquivos. Carregue [AGENTS.md](AGENTS.md), [TUTOR.md](TUTOR.md), [BANCO.md](BANCO.md) e [ESTUDO.md](ESTUDO.md) ou cole o texto relevante.
2. Diga **SO-Res** seguido do tema. Para corrigir um bloco, envie **SO-Res lista** e seu raciocínio. Para treinar sem pistas, use **SO-Res revisão**. **Fechar** encerra.
3. Se não houver relógio, use o temporizador do aparelho. O assistente aplica o teto de turnos. Sem acesso privado, a sessão funciona em modo local e a gravação fica pendente.

### Verificação antes de cada versão
Execute `python3 verificar.py` neste diretório com Python 3.10 ou posterior. O teste verifica os arquivos, limites e exemplos de transição da agenda. Não acessa contas, não altera dados e não mede a qualidade clínica do tutor.

### Versões
1.0 — tutoria limitada, correção por contraste, histórico de raciocínios e revisão espaçada. Para publicar uma nova versão, testar os exemplos, atualizar este histórico e copiar os mesmos textos para o documento do executor. Alterar a versão ativa apenas após conferir ambos os destinos. Não há sincronização de dados pessoais pelo Git.

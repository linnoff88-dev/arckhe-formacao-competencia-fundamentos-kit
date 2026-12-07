# Uma tarefa por sessão. Cole só as linhas SEM # no começo, uma por vez.
# As linhas com # explicam a de baixo; não cole essas.

# 1. No terminal, dentro de padaria/: abre a sessão já com nome
claude -n estoque

# 2. Dentro do Claude: veja o que ocupa a janela
/context

# 3. Dentro do Claude: a tarefa
Leia estoque.py e diga em uma frase o que a função acabando faz.

# 4. Dentro do Claude: muda o nome no meio da sessão
/rename estoque-acabando

# 5. Dentro do Claude: fecha a sessão
/exit

# 6. No terminal: volta exatamente de onde parou
claude --resume estoque-acabando

# 7. Dentro do Claude: tarefa nova? começa limpo
/clear

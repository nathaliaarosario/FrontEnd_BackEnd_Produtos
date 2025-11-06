from flask import Flask, request, render_template, redirect, url_for

# para iniciar nossa aplicação, iremos chamar o framework flask
app = Flask(__name__)

lista_produtos = [
    {"id":1, "nome":"Pão","tipo":"Padaria","preco":13.99},
    {"id":2, "nome":"Leite","tipo":"Alimento","preco":6.00},
    {"id":3, "nome":"Presunto","tipo":"Frio","preco":60.00}
] 

# criando uma variavel
id_produto = 3



# Isso aqui cria a página principal do site, que aparece quando você entra no endereço "/"
@app.route("/")
def pagina():
    # Aqui a gente mostra a página "index.html" e envia a lista de produtos para ela
    return render_template("index.html",produtos=lista_produtos)


# Isso cria uma página que só funciona quando alguém envia informações (POST)
@app.post("/adicionar")
# criar uma função 
def adicionar():

    # Dizemos que vamos usar a variável 'id_produto' que está fora da função
    # Isso permite que a gente leia e altere ela dentro da função
    global id_produto

    # Quando alguém apertar "Gravar", o que estiver escrito nos campos do formulário vai ser capturado nessas variáveis
    n = request.form['nome'] # Pega o que a pessoa escreveu no campo "nome"
    t = request.form['tipo'] # Pega o que a pessoa escreveu no campo "tipo"
    p = request.form['preco'] # Pega o que a pessoa escreveu no campo "preco"

    # Aumenta o número do ID em 1 para cada novo produto
    id_produto = id_produto + 1

    # Cria um novo produto como um dicionário com as informações que a pessoa digitou 
    novo_produto = {"id":id_produto,"nome":n,"tipo":t,"preco":p}

    # adicionar o novo produto a lista de produtos
    lista_produtos.append(novo_produto)


    # Após adicionar o produto a lista iremos redirecionar
    # a página para index.html, que irá exibir o novo produto
    # na tabela de produtos
    return redirect(url_for("pagina"))



@app.get("/editar/<int:id>")
def editar(id):

    prod = None
    for p in lista_produtos:
        if p['id']==id:
            prod = p
            break

    return render_template("editar.html", produto = prod)


@app.post("/atualizar/<int:id>")
def atualizar(id):

    i = id
    n = request.form['nome'] 
    t = request.form['tipo'] 
    p = request.form['preco'] 

    # Faz um laço para procurar o produto dentro da lista de produtos 
    prod = None
    # A variável começa vazia porque ainda não achamos o produto com esse id
    for pr in lista_produtos:
        # Verifica se o id do produto é igual ao id que veio pela URL
        if(pr['id']==id):
            # Se for igual, guarda o produto dentro da variável 'prod'
            prod = pr
            # Para o laço porque já encontrou o produto certo
            break
    

    prod["nome"] = n
    prod["tipo"] = t
    prod["preco"] = p


    return redirect(url_for("pagina"))


# Quando alguém entra no link /apagar/algum número (ex: /apagar/3)
@app.get("/apagar/<int:id>")
# Esse "id" é o número do produto que a gente quer apagar
def apagar(id):

    # Diz pro Python que vamos mexer na lista que está fora da função
    global lista_produtos

    # Cria uma nova lista com todos os produtos, menos o que tem o mesmo id
    # É como dizer: "deixa todos, menos o que tem o id igual ao que quero apagar"
    lista_produtos = [prod for prod in lista_produtos if prod['id'] != id]

    # Depois que apagar, volta pra página principal pra mostrar a lista atualizada
    return redirect(url_for("pagina"))




  
# Liga o servidor Flask pra rodar o site e mostrar as mudanças no navegador 
app.run(debug=True)
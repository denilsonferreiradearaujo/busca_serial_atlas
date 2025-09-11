# from flask import Flask, render_template, request
# from playwright.sync_api import sync_playwright
# import re

# app = Flask(__name__)

# @app.route("/", methods=["GET", "POST"])
# def index():
#     resultado = None

#     if request.method == "POST":
#         numero_serie = request.form.get("serial")

#         try:
#             with sync_playwright() as p:
#                 # 🔹 Abre Chromium manualmente no caminho indicado
#                 browser = p.chromium.launch(
#                     headless=False,
#                     executable_path=r"C:\chromium\chrome-win\chrome.exe"
#                 )
#                 page = browser.new_page()

#                 # 1️⃣ Acessa página de login
#                 page.goto("http://atlas.netservicos.com.br/nethome/")
#                 # page.pause()  # 🔹 abre o inspector do Playwright

#                 # 2️⃣ Preenche usuário e senha
#                 try:
#                     page.wait_for_selector("#usuario")
#                     page.fill("#usuario", "Z586266")
#                 except:
#                     # Se estiver dentro de iframe
#                     # page.wait_for_selector("#usuario")
#                     # page.frame(0).fill("#usuario", "Z586266")

#                     # Mostra todos os frames carregados
#                     for frame in page.frames:
#                         print("Frame URL:", frame.url)

#                     # Pega o frame correto (exemplo: pelo URL que contém "nethome")
#                     frame = page.frame(url=re.compile("nethome"))

#                     # Agora preenche dentro do frame
#                     frame.fill("#usuario", "Z586266")
#                     frame.fill("#senha", "tN@V8DbVPZLV")

#                 page.wait_for_selector("#senha")
#                 page.fill("#senha", "tN@V8DbVPZLV")

#                 # 3️⃣ Clica no botão de login
#                 page.click("a[href*='processLogin']")

#                 # 4️⃣ Vai para a página de relatório
#                 page.goto("http://atlas.netservicos.com.br/nethome/equipamento/relatorioEquipamentos.do?acao=prepareSearch")

#                 # 5️⃣ Clica no último "Equipamentos"
#                 page.click("#ui-id-1")

#                 # 6️⃣ Preenche o campo "itens" com o serial
                
#                 page.wait_for_selector("[name='itens']")
#                 page.fill("[name='itens']", numero_serie)

#                 # 7️⃣ Clica no botão "Consultar"
#                 page.click("#btnConsultar")

#                 # 8️⃣ Captura a tabela de resultados
#                 resultado = page.inner_html(".tblResultado")

#                 # Fecha o navegador
#                 browser.close()

#         except Exception as e:
#             resultado = f"Erro durante a automação: {str(e)}"

#     return render_template("index.html", resultado=resultado)


# if __name__ == "__main__":
#     app.run(debug=True)




# #  _____________________ versao rodando ______________________________

# import os
# import re
# from flask import Flask, render_template, request
# from playwright.sync_api import sync_playwright

# app = Flask(__name__)

# # Configurações
# URL_LOGIN = "http://atlas.netservicos.com.br/nethome/"
# USUARIO = "Z586266"
# SENHA = "tN@V8DbVPZLV"
# SESSAO_ARQUIVO = "estado_login.json"


# def obter_pagina(p, numero_serie):
#     """
#     Abre o navegador e retorna a página já logada.
#     """
#     browser = p.chromium.launch(
#         headless=False,
#         executable_path=r"C:\chromium\chrome-win\chrome.exe"   
#     )

#     # 🔹 Se existir sessão salva, reutiliza
#     if os.path.exists(SESSAO_ARQUIVO):
#         context = browser.new_context(storage_state=SESSAO_ARQUIVO)
#         page = context.new_page()
#         page.goto(URL_LOGIN)
#         page.wait_for_load_state("networkidle")
#     else:
#         # 🔹 Faz login do zero
#         context = browser.new_context()
#         page = context.new_page()
#         page.goto(URL_LOGIN)

#         # Seleciona o iframe de login
#         frame = page.frame(url=re.compile("logon.do"))

#         frame.wait_for_selector("#usuario")
#         frame.fill("#usuario", USUARIO)

#         frame.wait_for_selector("#senha")
#         frame.fill("#senha", SENHA)

#         # Clica no botão de login
#         frame.click("a[href*='processLogin']")

#         page.wait_for_load_state("networkidle")

#         # 🔹 Salva sessão para reaproveitar depois
#         context.storage_state(path=SESSAO_ARQUIVO)

#     return page, browser


# @app.route("/", methods=["GET", "POST"])
# def index():
#     resultado = None

#     if request.method == "POST":
#         numero_serie = request.form.get("serial")

#         try:
#             with sync_playwright() as p:
#                 page, browser = obter_pagina(p, numero_serie)

#                 # Agora já está logado, segue fluxo
#                 page.goto(
#                     "http://atlas.netservicos.com.br/nethome/equipamento/relatorioEquipamentos.do?acao=prepareSearch"
#                 )

#                 page.click("#ui-id-1")
#                 page.fill("[name='itens']", numero_serie)
#                 page.click("#btnConsultar")

#                 resultado = page.locator(".tblResultado").first.evaluate("el => el.outerHTML")


#                 # 🔹 Não fecha navegador automaticamente, só se quiser
#                 browser.close()

#         except Exception as e:
#             resultado = f"Erro durante a automação: {str(e)}"

#     return render_template("index.html", resultado=resultado)


# if __name__ == "__main__":
#     app.run(debug=True)


# #  _____________________ ultima versão rodando ______________________________
import os
import re
from flask import Flask, render_template, request
from playwright.sync_api import sync_playwright

app = Flask(__name__)

# Configurações
URL_LOGIN = "http://atlas.netservicos.com.br/nethome/"
USUARIO = "Z586266"
SENHA = "tN@V8DbVPZLV"
SESSAO_ARQUIVO = "estado_login.json"


def obter_pagina(p, numero_serie):
    browser = p.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto(URL_LOGIN)

    # Seleciona o iframe de login
    frame = page.frame(url=re.compile("logon.do"))

    frame.wait_for_selector("#usuario")
    frame.fill("#usuario", USUARIO)

    frame.wait_for_selector("#senha")
    frame.fill("#senha", SENHA)

    # Clica no botão de login
    frame.click("a[href*='processLogin']")

    page.wait_for_load_state("networkidle")
    return page, browser



@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None

    if request.method == "POST":
        numero_serie = request.form.get("serial")

        try:
            with sync_playwright() as p:
                page, browser = obter_pagina(p, numero_serie)

                # Agora já está logado, segue fluxo
                page.goto(
                    "http://atlas.netservicos.com.br/nethome/equipamento/relatorioEquipamentos.do?acao=prepareSearch"
                )

                page.click("#ui-id-1")
                page.fill("[name='itens']", numero_serie)
                page.click("#btnConsultar")

                resultado = page.locator(".tblResultado").first.evaluate(
                    "el => el.outerHTML"
                )

                # browser.close()

        except Exception as e:
            resultado = f"Erro durante a automação: {str(e)}"

    return render_template("index.html", resultado=resultado)

# if __name__ == "__main__":
#     app.run(debug=True)

# alterado para delpy com a porta
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

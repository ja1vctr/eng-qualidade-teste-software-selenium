import os
import logging
import time
import selenium.webdriver as webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

# Configuração do logger
logging.basicConfig(filename='registros.log', 
                    level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger()


# AQUI O DRIVER É INICIALIZADO E GARANTIDO QUE ESTÁ ATUALIZADO
service = Service(ChromeDriverManager().install())
# options = webdriver.ChromeOptions()
# options.add_argument("--headless=new")
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver, 20)

logger.info("Iniciando o navegador Chrome.")

# Navigate to a webpage
driver.get("https://www.unitins.br/PortalAluno/Account/Login?ReturnUrl=%2fPortalAluno")

logger.info("Navegador iniciado com sucesso.")

def tirar_print(driver, nome_arquivo, nome_pasta):
    time.sleep(2)  # Aguarda 2 segundos para garantir que a página esteja carregada
    full_path = os.path.join(nome_pasta, nome_arquivo)
    
    # Cria a pasta recursivamente se ela não existir
    os.makedirs(nome_pasta, exist_ok=True)
    
    try:
        driver.save_screenshot(full_path)
        logger.info(f"✅ Screenshot salvo em: {full_path}")
        return True
    except Exception as e:
        logger.error(f"\n❌ Erro ao salvar o screenshot: {e}")
        return False


def pegar_codigo_erro(driver, wait):    
    try:
        # Espera até que o elemento de erro esteja presente
        elemento_erro = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#page > div > div.card-body.p-3.p-md-5 > div.alert.alert-danger.alert-dismissible")))
        codigo_erro = elemento_erro.text
        logger.info(f"Código de erro capturado: {codigo_erro}")
        return codigo_erro
    except Exception as e:
        logger.error(f"Erro ao capturar o código de erro: {e}")
        return None

def login_errado(driver, wait, login, senha, nome_foto, erro_no_html):
    try:
      # Wait until the search box is present
      input_login = wait.until(EC.presence_of_element_located((By.NAME, "LoginAd")))
      input_login.send_keys(login)
      logger.info("Texto inserido com sucesso no campo de login.")

      input_senha = wait.until(EC.presence_of_element_located((By.NAME, "Senha")))
      input_senha.send_keys(senha)
      logger.info("Texto inserido com sucesso no campo de senha.")
    
      button_login = wait.until(EC.element_to_be_clickable((By.ID, "botao-entrar")))
      button_login.click()
      logger.info("Botão de login clicado com sucesso.")

      if erro_no_html:
        # chama a função de tirar print
        tirar_print(driver, nome_foto + ".png", "prints")
      else:
        # chama a função de pegar o código de erro
        tirar_print(driver, nome_foto + ".png", "prints")
        pegar_codigo_erro(driver, wait)


      time.sleep(3)  # Apenas para visualização, pode ser removido
    
    except Exception as e:
        logger.error(f"Ocorreu um erro: {e}")
    finally:
        # Close the browser
        driver.quit()
        logger.info("Navegador fechado com sucesso.")


def main():
    # login_errado(driver, wait, "usuario_invalido", "senha_invalida", "erro-usuario-invalido", True)
    # login_errado(driver, wait, "victoroliveira@unitins.br", "senha_invalida", "erro-senha-invalida",False)
    login_errado(driver, wait, "joaozin123epai@unitins.br", "senha_invalida", "erro-login-errado",False)

if __name__ == "__main__":
    main()
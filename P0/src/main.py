import os
import requests
OLLAMA_HOST = os.getenv("OLLAMA_HOST")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3.5:9b-q4_K_M")

def consultar_llm(mensagem):
   # identifica quando o endereço do servidor não foi configurado.
   if not OLLAMA_HOST:
        raise ValueError("A variável OLLAMA_HOST não foi configurada.")
   url = f"{OLLAMA_HOST}/api/generate"

   dados = {
   "model": OLLAMA_MODEL,
   "prompt": f"Classifique a mensagem em Elogio, Reclamação, Dúvida ou Solicitação. Responda apenas com a categoria. Mensagem: {mensagem}",
   "stream": False
}

   resposta = requests.post(
        url,
        json=dados,
        timeout=120
    )

   resposta.raise_for_status()


   resultado = resposta.json()
   return resultado["response"]
   

def saudacao():
    print ("\nBem-vindo !")

def classificar_mensagem(texto):
    texto = texto.lower()

    if "obrigado" in texto:
        return "Elogio"
    elif "problema" in texto or "quebrado" in texto or "insatisfeito" in texto:
        return "Reclamação"
    elif "gostaria de saber" in texto:
        return "Dúvida"
    elif "solicito" in texto:
        return "Solicitação"
    else:
        return "Ainda não identificada"  
if __name__ == "__main__":
    saudacao()

    print ("\n===CLASSIFICADOR DE MENSAGENS ===")

    while True:
     mensagem = input("\nDigite sua mensagem (ou 'sair' para encerrar): ")
     if mensagem.lower() == "sair":
      print("Programa encerrado!")
      break
     if not mensagem.strip():
      print("\nAtenção! Por favor, digite uma mensagem.")
      continue
     
     # mensagem de erro e permite que o usuário tente novamente ao invés de encerrar o programa inesperadamente.
     try:
      resultado = consultar_llm(mensagem)
      print("Mensagem Recebida:", mensagem)
      print("Classificação:", resultado)

     except requests.exceptions.RequestException as erro:
      print("Erro na comunicação com a LLM:", erro)

     except ValueError as erro:
      print ("Erro:", erro)    
 
# -*- coding: utf-8 -*-

def chatbot_response(user_message):
    user_message = user_message.lower()

    responses = {
        "oi": "Olá! Como posso ajudar?",
        "olá": "Olá! Como posso ajudar?",
        "bom dia": "Bom dia! Como posso ajudar?",
        "boa tarde": "Boa tarde! Como posso ajudar?",
        "boa noite": "Boa noite! Como posso ajudar?",
        "gostaria de saber os valores": "Claro! Nossos valores são R$50 para o serviço X e R$100 para o serviço Y. Gostaria de mais alguma informação?",
        "quais são as formas de pagamento": "Aceitamos PIX, boleto e cartão de crédito.",
        "qual o seu endereço": "Ficamos na Rua Exemplo, 123.",
        "qual o horário de funcionamento": "Nosso horário de funcionamento é de segunda a sexta, das 9h às 18h.",
        "gostaria de agendar um horário": "Para agendamentos, por favor, entre em contato pelo telefone (99) 99999-9999.",
        "obrigado": "De nada! Se precisar de mais alguma coisa, é só chamar.",
        "obrigada": "De nada! Se precisar de mais alguma coisa, é só chamar."
    }

    for key in responses.keys():
        if key in user_message:
            return responses[key]

    return "Desculpe, não entendi. Poderia repetir?"

# Exemplo de uso
if __name__ == "__main__":
    print(chatbot_response("oi"))
    print(chatbot_response("gostaria de saber os valores"))
    print(chatbot_response("qual o seu endereço"))
    print(chatbot_response("qual o horário de funcionamento"))
    print(chatbot_response("obrigado"))
    print(chatbot_response("bom dia"))
    print(chatbot_response("boa tarde"))
    print(chatbot_response("boa noite"))
    print(chatbot_response("quais são as formas de pagamento"))
    print(chatbot_response("gostaria de agendar um horário"))
    print(chatbot_response("obrigada"))

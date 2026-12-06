from abc import ABC, abstractmethod


# ==========================================================
# 1. ENTIDADE: NOTIFICACAO
# ==========================================================

class Notificacao:
    """Armazena os dados básicos de uma notificação."""

    def __init__(self, destinatario: str, mensagem: str):
        self.destinatario = destinatario.strip()
        self.mensagem = mensagem.strip()

    def validar(self) -> bool:
        """Retorna True quando destinatário e mensagem não estão vazios."""
        return bool(self.destinatario and self.mensagem)


# ==========================================================
# 2. PRODUTO: CONTRATO DOS NOTIFICADORES
# ==========================================================

class Notificador(ABC):
    """Interface comum para todos os canais de comunicação."""

    @abstractmethod
    def enviar(self, notificacao: Notificacao) -> bool:
        pass


# ==========================================================
# 3. PRODUTOS CONCRETOS: CANAIS DE ENVIO
# ==========================================================

class EmailNotificador(Notificador):
    def enviar(self, notificacao: Notificacao) -> bool:
        print("\n--- SIMULAÇÃO DE ENVIO POR E-MAIL ---")
        print(f"Destinatário: {notificacao.destinatario}")
        print(f"Mensagem: {notificacao.mensagem}")
        print("Resultado: e-mail simulado com sucesso.")
        return True


class SMSNotificador(Notificador):
    def enviar(self, notificacao: Notificacao) -> bool:
        print("\n--- SIMULAÇÃO DE ENVIO POR SMS ---")
        print(f"Destinatário: {notificacao.destinatario}")
        print(f"Mensagem: {notificacao.mensagem}")
        print("Resultado: SMS simulado com sucesso.")
        return True


class PushNotificador(Notificador):
    def enviar(self, notificacao: Notificacao) -> bool:
        print("\n--- SIMULAÇÃO DE NOTIFICAÇÃO PUSH ---")
        print(f"Destinatário: {notificacao.destinatario}")
        print(f"Mensagem: {notificacao.mensagem}")
        print("Resultado: notificação Push simulada com sucesso.")
        return True


# ==========================================================
# 4. FACTORY METHOD: CRIADORES
# ==========================================================

class FabricaNotificador(ABC):
    """Define o método-fábrica que será implementado pelas subclasses."""

    @abstractmethod
    def criar_notificador(self) -> Notificador:
        pass


class FabricaEmail(FabricaNotificador):
    def criar_notificador(self) -> Notificador:
        return EmailNotificador()


class FabricaSMS(FabricaNotificador):
    def criar_notificador(self) -> Notificador:
        return SMSNotificador()


class FabricaPush(FabricaNotificador):
    def criar_notificador(self) -> Notificador:
        return PushNotificador()


# ==========================================================
# 5. STRATEGY: CONTRATO E ESTRATÉGIAS DE PROCESSAMENTO
# ==========================================================

class EstrategiaEnvio(ABC):
    """Contrato para diferentes formas de processar o envio."""

    @abstractmethod
    def executar(
        self,
        notificador: Notificador,
        notificacao: Notificacao
    ) -> bool:
        pass


class EnvioImediato(EstrategiaEnvio):
    def executar(self, notificador, notificacao) -> bool:
        print("\nEstratégia selecionada: envio imediato.")
        return notificador.enviar(notificacao)


class EnvioComRegistro(EstrategiaEnvio):
    def executar(self, notificador, notificacao) -> bool:
        print("\nEstratégia selecionada: envio com registro.")
        resultado = notificador.enviar(notificacao)

        if resultado:
            print("REGISTRO: operação simulada concluída com sucesso.")
        else:
            print("REGISTRO: a operação apresentou falha.")

        return resultado


# ==========================================================
# 6. SERVIÇO: COORDENA FÁBRICA E ESTRATÉGIA
# ==========================================================

class ServicoNotificacao:
    def __init__(self, estrategia: EstrategiaEnvio):
        self.estrategia = estrategia

    def definir_estrategia(self, estrategia: EstrategiaEnvio) -> None:
        self.estrategia = estrategia

    def processar(
        self,
        fabrica: FabricaNotificador,
        notificacao: Notificacao
    ) -> bool:
        if not notificacao.validar():
            print("Erro: destinatário e mensagem são obrigatórios.")
            return False

        # Factory Method: a fábrica cria o canal concreto.
        notificador = fabrica.criar_notificador()

        # Strategy: a estratégia escolhida executa o processamento.
        return self.estrategia.executar(notificador, notificacao)


# ==========================================================
# 7. INTERFACE DE TERMINAL
# ==========================================================

def executar_sistema() -> None:
    print("=" * 42)
    print("       SISTEMA DE NOTIFICAÇÃO")
    print("=" * 42)

    fabricas = {
        "1": FabricaEmail,
        "2": FabricaSMS,
        "3": FabricaPush,
    }

    estrategias = {
        "1": EnvioImediato,
        "2": EnvioComRegistro,
    }

    print("\nEscolha o canal:")
    print("1 - E-mail")
    print("2 - SMS")
    print("3 - Push")
    opcao_canal = input("Opção: ").strip()

    if opcao_canal not in fabricas:
        print("Canal inválido. Encerrando.")
        return

    print("\nEscolha a estratégia:")
    print("1 - Envio imediato")
    print("2 - Envio com registro")
    opcao_estrategia = input("Opção: ").strip()

    if opcao_estrategia not in estrategias:
        print("Estratégia inválida. Encerrando.")
        return

    destinatario = input("\nDestinatário: ")
    mensagem = input("Mensagem: ")

    notificacao = Notificacao(destinatario, mensagem)
    fabrica = fabricas[opcao_canal]()
    estrategia = estrategias[opcao_estrategia]()

    servico = ServicoNotificacao(estrategia)
    sucesso = servico.processar(fabrica, notificacao)

    if sucesso:
        print("\nProcessamento finalizado.")
    else:
        print("\nNão foi possível processar a notificação.")


if __name__ == "__main__":
    executar_sistema()

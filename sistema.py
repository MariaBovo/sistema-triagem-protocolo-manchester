from arvore import Arvore
from fila import Fila

class SistemaTriagem:
    CORES = ["Vermelho", "Laranja", "Amarelo", "Verde", "Azul"]

    EMOJIS = {
        "Vermelho": "🔴",
        "1Laranja": "🟠",
        "Amarelo": "🟡",
        "Verde": "🟢",
        "Azul": "🔵"
    }

    URGENCIAS = {
        "Vermelho": "Emergência",
        "Laranja": "Muito urgente",
        "Amarelo": "Urgente",
        "Verde": "Pouco urgente",
        "Azul": "Não urgente"
    }

    def __init__(self):
        self.arvore = Arvore()
        self.filas = {cor: Fila() for cor in self.CORES}

    def cadastrar_paciente(self):
        print("\n--- CADASTRO DE PACIENTE ---")
        nome = input("Nome do paciente: ").strip()

        if not nome:
            print("Nome inválido. Cadastro cancelado.")
            return

        cor = self.arvore.fazer_triagem()
        self.filas[cor].enqueue(nome)

        emoji = self.EMOJIS[cor]
        urgencia = self.URGENCIAS[cor]
        print(f"\nCor atribuída: {cor} - {urgencia} {emoji}")
        print(f"Paciente {nome} adicionado à fila {cor.lower()}.")

    def chamar_paciente(self):
        for cor in self.CORES:
            if not self.filas[cor].esta_vazia():
                paciente = self.filas[cor].dequeue()
                emoji = self.EMOJIS[cor]
                print(f"\nChamando paciente da fila {cor}: {paciente} {emoji}")
                return
        print("\nNenhum paciente nas filas.")

    def mostrar_status(self):
        print("\n--- STATUS DAS FILAS ---")
        for cor in self.CORES:
            emoji = self.EMOJIS[cor]
            urgencia = self.URGENCIAS[cor]
            tamanho = self.filas[cor].tamanho()
            print(f"{emoji} {cor} ({urgencia}): {tamanho} paciente(s)")

    def exibir_menu(self):
        print("\n" + "=" * 40)
        print("=== SISTEMA DE TRIAGEM MANCHESTER ===")
        print("=" * 40)
        print("1 - Cadastrar paciente")
        print("2 - Chamar paciente")
        print("3 - Mostrar status das filas")
        print("0 - Sair")
        print("=" * 40)

    def executar(self):
        while True:
            self.exibir_menu()
            opcao = input("Escolha: ").strip()

            if opcao == "1":
                self.cadastrar_paciente()
            elif opcao == "2":
                self.chamar_paciente()
            elif opcao == "3":
                self.mostrar_status()
            elif opcao == "0":
                print("\nEncerrando o sistema. Até logo!")
                break
            else:
                print("\nOpção inválida. Tente novamente.")


def main():
    sistema = SistemaTriagem()
    sistema.executar()


if __name__ == "__main__":
    main()
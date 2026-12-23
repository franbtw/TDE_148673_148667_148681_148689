from gestor import Gestor


class Main:
    def __init__(self):
        
        self.gestor = Gestor()

    # menu 
    def mostrar_menu(self):
        print("\nACOMPANHAMENTO DA APRENDIZAGEM DIGITAL\n")
        print("1 Carregar datasets")
        print("2 Listar alunos")
        print("3 Consultar indicadores de um aluno")
        print("4 Comparar indicadores entre dois alunos")
        print("5 Criar meta de aprendizagem")
        print("6 Listar metas")
        print("7 Editar meta")
        print("8 Apagar meta")
        print("9 Visualizar alunos que cumprem uma meta")
        print("0 Sair")

    # Mantém o programa em ciclo até o utilizador escolher sair
    def executar(self):
        while True:
            self.mostrar_menu()
            opcao = input("\nEscolha uma opção: ").strip()

            if opcao == "1":
                self.gestor.carregar_datasets()
            elif opcao == "2":
                self.gestor.listar_alunos()
            elif opcao == "3":
                self.gestor.consultar_aluno()
            elif opcao == "4":
                self.gestor.comparar_alunos()
            elif opcao == "5":
                self.gestor.criar_meta()
            elif opcao == "6":
                self.gestor.listar_metas()
            elif opcao == "7":
                self.gestor.editar_meta()
            elif opcao == "8":
                self.gestor.apagar_meta()
            elif opcao == "9":
                self.gestor.visualizar_alunos_cumprem_meta()
            elif opcao == "0":
                print("\nA sair do programa. Até breve!")
                break
            else:
                print("\nOpção inválida. Escolha um número entre 0 e 9.")


# exec 
def main():
    programa = Main()
    programa.executar()


main()